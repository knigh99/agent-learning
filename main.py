from llm.deepseek_client import DeepSeekClient

def main():
    client = DeepSeekClient()
    question = input("请输入你的问题：")
    answer = client.chat(user_message=question, system_message="你是一个严谨、清晰的 AI 学习助手。", temperature=0.7, max_tokens=1000)
    print("AI 回复：")
    print(answer)

if __name__ == "__main__":
    main()