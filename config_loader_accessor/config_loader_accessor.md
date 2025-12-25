# 🧩 BÀI 2 – Config Loader + Accessor (Task thực tế)

## 🎯 Bối cảnh
Bạn đang viết một service/tool Python cần đọc file config (JSON/YAML-like đơn giản) và truy cập config ở nhiều nơi trong code. Mục tiêu: API gọn, an toàn, không crash nếu thiếu key và tránh bug mutable default / alias / global state.

## 📥 Input
- File config hợp lệ JSON, có thể thiếu key, nested nhiều tầng.
- Ví dụ `config.json`:
```json
{
  "db": {
    "host": "localhost",
    "port": 5432
  },
  "service": {
    "timeout": 30,
    "retries": 3
  }
}
```

## 📤 Output mong muốn
```python
cfg = load_config("config.json")
get = make_config_accessor(cfg)

host = get("db.host")                # "localhost"
timeout = get("service.timeout")     # 30
missing = get("service.unknown", 10) # 10 (không crash)
```

## 🧱 API bắt buộc
### load_config
```python
def load_config(path: str) -> dict:
    """
    - Mở file config
    - Parse JSON
    - Trả về dict
    - Nếu file không tồn tại → raise FileNotFoundError
    - Nếu JSON sai → raise ValueError
    """
```
- Dùng `with open(...)`.
- Dùng `json.load`.
- Không catch exception ở đây (để caller xử lý).

### make_config_accessor (quan trọng nhất)
```python
def make_config_accessor(config: dict):
    """
    Trả về function:
        get(key: str, default=None)

    key có dạng:
        "a.b.c"

    get("a.b.c") → trả value nếu tồn tại
    get("a.b.c", default=x) → trả x nếu không tồn tại
    """
```
- Phải dùng closure.
- `get` không mutate `config`.
- `get` không dùng default mutable argument.
- Không dùng global variable.

## ⚠️ Edge cases cần xử lý
- Key rỗng `""` → return default.
- Key không tồn tại → return default.
- Gặp value không phải dict ở giữa → return default.
- Config rỗng `{}` → luôn return default.
- Default không truyền → `default = None`.

## 🧪 Ví dụ sử dụng đầy đủ
```python
def main():
    try:
        cfg = load_config("config.json")
        get = make_config_accessor(cfg)

        print("db.host =", get("db.host"))
        print("timeout =", get("service.timeout"))
        print("missing =", get("service.missing", 100))
    except FileNotFoundError:
        print("config file not found")
    except ValueError as e:
        print("config parse error:", e)
```

## ✅ Checklist review
- `load_config` chỉ làm I/O + parse.
- `make_config_accessor` trả về function closure.
- `get` dùng `split('.')`.
- Không có mutable default argument.
- Không mutate config.
- Exception đúng tầng.
- Code đọc được, Pythonic.
