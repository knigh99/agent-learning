import json
import time
import uuid
from pathlib import Path
from typing import Any, Dict, Optional


def now_timestamp() -> str:
    """
    返回当前时间戳，用于日志文件名。
    """
    return time.strftime("%Y%m%d_%H%M%S", time.localtime())



def save_llm_log(
    model: str,
    user_message: str,
    system_message: Optional[str],
    response_text: Optional[str],
    latency: float,
    success: bool,
    error: Optional[str] = None,
    log_dir: str = "logs",
) -> str:
    """
    保存一次 LLM 调用日志。

    注意：
    - 不保存 API Key
    - logs/ 已经被 .gitignore 忽略，不会上传 GitHub
    """
    Path(log_dir).mkdir(parents=True, exist_ok=True)

    request_id = str(uuid.uuid4())
    file_name = f"{now_timestamp()}_{request_id}.json"
    log_path = Path(log_dir) / file_name

    log_data: Dict[str, Any] = {
        "request_id": request_id,
        "model": model,
        "user_message": user_message,
        "system_message": system_message,
        "response_text": response_text,
        "latency": latency,
        "success": success,
        "error": error,
    }

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(log_data, f, ensure_ascii=False, indent=2)

    return str(log_path)