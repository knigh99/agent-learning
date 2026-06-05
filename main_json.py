from llm.deepseek_client import DeepSeekClient
from prompts.json_prompt import ANSWER_JSON_SYSTEM_PROMPT
from utils.json_parser import parse_json_response


def main():
    client = DeepSeekClient()

    print("请输入你的问题：", flush=True)
    question = input()

    raw_answer = client.chat(
        user_message=question,
        system_message=ANSWER_JSON_SYSTEM_PROMPT,
        temperature=0.2,
        max_tokens=1000,
    )

    print("\n模型原始输出：")
    print(raw_answer)

    print("\n解析后的 JSON：")
    parsed = parse_json_response(raw_answer)
    print(parsed)

    print("\nanswer 字段：")
    print(parsed["answer"])

    print("\nreason 字段：")
    print(parsed["reason"])

    print("\nconfidence 字段：")
    print(parsed["confidence"])


if __name__ == "__main__":
    main()