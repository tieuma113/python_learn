import json
from pathlib import Path
from typing import Any, Callable

def load_config(path: str) -> dict:
    """
    - Mở file config
    - Parse JSON
    - Trả về dict
    - Nếu file không tồn tại → raise FileNotFoundError
    - Nếu JSON sai → raise ValueError
    """
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)

def make_config_accessor(config: dict) -> Callable[[str, Any], Any]:
    """
    Trả về function:
        get(key: str, default=None)

    key có dạng:
        "a.b.c"

    get("a.b.c") → trả value nếu tồn tại
    get("a.b.c", default=x) → trả x nếu không tồn tại
    """
    def get(key: str, default: Any = None) -> Any:
        if not isinstance(key, str):
            return default

        cleaned_key = key.strip()
        if not cleaned_key:
            return default

        parts = cleaned_key.split(".")
        if "" in parts:
            return default

        current: Any = config
        for part in parts:
            if not isinstance(current, dict):
                return default
            if part not in current:
                return default
            current = current[part]
        return current

    return get

def main() -> None:
    config_path = Path(__file__).with_name("test.json")
    cfg = load_config(str(config_path))
    get = make_config_accessor(cfg)

    print("db.host =", get("db.host"))
    print("timeout =", get("service.timeout"))
    print("missing =", get("service.missing", 100))


if __name__ == "__main__":
    main()
