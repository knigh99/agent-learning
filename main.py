import os
import requests
from dotenv import load_dotenv


def call_deepseek(user_message: str) -> str:
    load_dotenv()

    api_key = os.getenv("DEEPSEEK_API_KEY")
    base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
    model = os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

    if not api_key:
        raise ValueError("没有找到 DEEPSEEK_API_KEY，请检查 .env 文件")

    url = f"{base_url}/chat/completions"

    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": "你是一个严谨、清晰的 AI 学习助手。"
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        "temperature": 0.7,
        "max_tokens": 1000,
    }

    response = requests.post(url, headers=headers, json=payload, timeout=60)

    if response.status_code != 200:
        raise RuntimeError(f"请求失败，状态码: {response.status_code}, 内容: {response.text}")

    data = response.json()

    return data["choices"][0]["message"]["content"]


if __name__ == "__main__":
    question = input("请输入你的问题：")

    answer = call_deepseek(question)

    print("\n模型回答：")
    print(answer)