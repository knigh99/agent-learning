import os
from typing import Optional

import requests
from dotenv import load_dotenv

from llm.base_client import BaseLLMClient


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

        response = requests.post(
            url,
            headers=headers,
            json=payload,
            timeout=60,
        )

        if response.status_code != 200:
            raise RuntimeError(
                f"请求失败，状态码: {response.status_code}, 内容: {response.text}"
            )

        data = response.json()

        return data["choices"][0]["message"]["content"]
