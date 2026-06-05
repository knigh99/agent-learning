import json
import re
from typing import Any, Dict


def extract_json_text(text: str) -> str:
    """
    从模型输出中提取 JSON 字符串。

    有时模型可能会输出：
    ```json
    {...}
    ```

    这个函数会尽量把外层无关内容去掉。
    """
    text = text.strip()

    # 去掉 markdown json 代码块
    if text.startswith("```json"):
        text = text.removeprefix("```json").strip()

    if text.startswith("```"):
        text = text.removeprefix("```").strip()

    if text.endswith("```"):
        text = text.removesuffix("```").strip()

    # 尝试提取第一个 {...} 区间
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)

    return text


def parse_json_response(text: str) -> Dict[str, Any]:
    """
    解析模型返回的 JSON 文本。
    """
    json_text = extract_json_text(text)

    try:
        return json.loads(json_text)
    except json.JSONDecodeError as e:
        raise ValueError(f"模型输出不是合法 JSON: {text}") from e
