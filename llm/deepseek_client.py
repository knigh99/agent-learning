import os
from typing import Optional
import time
import requests
from requests.exceptions import RequestException
from dotenv import load_dotenv

from llm.base_client import BaseLLMClient
from utils.logger import save_llm_log

class DeepSeekClient(BaseLLMClient):
    """
    DeepSeek 大模型客户端。
    """

    def __init__(self):
        load_dotenv()

        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
        self.model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

        if not self.api_key:
            raise ValueError("没有找到 DEEPSEEK_API_KEY，请检查 .env 文件")

    def chat(
        self,
        user_message: str,
        system_message: Optional[str] = None,
        temperature: float = 0.7,
        max_tokens: int = 1000,
    ) -> str:
        if system_message is None:
            system_message = "你是一个严谨、清晰的 AI 学习助手。"

        url = f"{self.base_url}/chat/completions"

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
        }

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_message,
                },
                {
                    "role": "user",
                    "content": user_message,
                },
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        }
        start_time = time.time()
        try:
            with requests.Session() as session:
                session.trust_env = False
                response = session.post(
                    url,
                    headers=headers,
                    json=payload,
                    timeout=60,
                )
        except RequestException as exc:
            latency = time.time() - start_time
            error_message = (
                f"请求 DeepSeek API 时发生网络错误: {exc}. "
                "请检查 DEEPSEEK_BASE_URL、网络连接、SSL 证书，或者是否需要代理。"
            )
            save_llm_log(
                model=self.model,
                user_message=user_message,
                system_message=system_message,
                response_text=None,
                latency=latency,
                success=False,
                error=error_message,
            )
            raise RuntimeError(error_message) from exc

        if response.status_code != 200:
            error_message = f"请求失败，状态码: {response.status_code}, 内容: {response.text}"
            # 保存失败日志
            save_llm_log(
                model=self.model,
                user_message=user_message,
                system_message=system_message,
                response_text=None,
                latency=time.time() - start_time,
                success=False,
                error=error_message,
            )
            raise RuntimeError(error_message)

        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        end_time = time.time()
        latency = end_time - start_time

        # 保存日志
        save_llm_log(
            model=self.model,
            user_message=user_message,
            system_message=system_message,
            response_text=data["choices"][0]["message"]["content"],
            latency=latency,
            success=True
        )

        return answer