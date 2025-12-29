import json
from pathlib import Path

USER_MEMORY_FILE = Path("memory/user_memory.json")

def load_user_memory(user_id: str):
    if not USER_MEMORY_FILE.exists():
        return {}
    with open(USER_MEMORY_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get(user_id, {})

def save_user_memory(user_id: str, data: dict):
    if USER_MEMORY_FILE.exists():
        content = json.loads(USER_MEMORY_FILE.read_text(encoding="utf-8"))
    else:
        content = {}

    content[user_id] = data

    USER_MEMORY_FILE.write_text(
        json.dumps(content, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )