🧩 BÀI 1 – System Log Analyzer (Task thực chiến)
🎯 Bối cảnh thực tế

Bạn đang viết một tool Python nhỏ để phân tích log tài nguyên hệ thống (CPU/MEM) sinh ra từ agent chạy trên edge/server.

Tool này dùng để:

chạy offline

chạy trong cron

hoặc làm bước tiền xử lý cho monitoring

📥 Input
1. File log dạng text (ví dụ: system.log)

Mỗi dòng có format cố định:

[LEVEL] cpu=<int> mem=<int>


Ví dụ đầy đủ:

[INFO] cpu=12 mem=40
[INFO] cpu=20 mem=50
[WARN] cpu=80 mem=90
[ERROR] cpu=95 mem=95

Quy ước:

LEVEL ∈ {INFO, WARN, ERROR}

cpu, mem là số nguyên từ 0–100

Có thể có dòng trống (blank line)

File có thể lớn → không được load toàn bộ bằng read() nếu không cần

📤 Output mong muốn

In ra stdout (console):

avg_cpu=51.75
avg_mem=68.75
warn=1
error=1

Định nghĩa chính xác:

avg_cpu: trung bình cộng tất cả giá trị cpu

avg_mem: trung bình cộng tất cả giá trị mem

warn: số dòng có level WARN

error: số dòng có level ERROR

Không yêu cầu format số đẹp, chỉ cần đúng giá trị (float/int).

🧱 Kiến trúc code BẮT BUỘC

Bạn phải tách code thành các function sau:

1️⃣ parse_line
def parse_line(line: str) -> dict:
    """
    Input:
        "[WARN] cpu=80 mem=90"

    Output:
        {
            "level": "WARN",
            "cpu": 80,
            "mem": 90
        }

    Nếu line rỗng hoặc không đúng format → raise ValueError
    """


Yêu cầu kỹ thuật:

Không mutate input string

Không return None khi lỗi → raise ValueError

Không dùng regex (chỉ split/strip)

2️⃣ load_records
def load_records(path: str) -> list[dict]:
    """
    - Mở file bằng context manager
    - Đọc từng dòng (streaming)
    - Bỏ qua dòng trống
    - Gọi parse_line
    - Trả về list record dict
    """


BẮT BUỘC:

Dùng with open(path, encoding="utf-8")

Dùng list comprehension (không for-loop thô)

Không bắt exception trong hàm này (để caller xử lý)

Gợi ý đúng chuẩn:

records = [
    parse_line(line)
    for line in f
    if line.strip()
]

3️⃣ summarize
def summarize(records: list[dict]) -> dict:
    """
    Input:
        [
            {"level": "INFO", "cpu": 12, "mem": 40},
            ...
        ]

    Output:
        {
            "avg_cpu": float,
            "avg_mem": float,
            "warn": int,
            "error": int
        }
    """


Yêu cầu kỹ thuật:

Không mutate records

Không dùng global state

Dùng comprehension / generator nếu có thể

Xử lý được list rỗng (avg = 0 hoặc raise ValueError — bạn chọn, nhưng phải nhất quán)

4️⃣ main (entry point)
def main():
    path = "system.log"
    records = load_records(path)
    stats = summarize(records)
    print(...)


Yêu cầu:

Nếu file không tồn tại → in message rõ ràng

Không để stacktrace raw ra màn hình

Không logic business trong main (chỉ orchestration)

⚠️ Edge cases BẮT BUỘC phải xử lý
Case	Cách xử lý
File không tồn tại	Bắt FileNotFoundError trong main
Dòng trống	Bỏ qua
Dòng sai format	Raise ValueError từ parse_line
List record rỗng	Không crash
❌ Những điều BỊ CẤM (để test tư duy L1)

❌ Không dùng global mutable list/dict
❌ Không dùng open() mà không with
❌ Không try/except Exception bừa bãi
❌ Không records = [] rồi append trong for-loop (phải dùng comprehension)
❌ Không sửa dict trong records khi summarize

✅ Checklist review (tôi sẽ dùng checklist này để chấm)

 Có parse_line, load_records, summarize, main

 Dùng context manager đúng

 Dùng list comprehension đúng

 Không alias bug (no rows = [...] * n)

 Exception đúng tầng (parse → raise, main → catch)

 Code đọc được, không “dịch C++ sang Python”

🧠 Mục tiêu kiến thức mà bài này test
Kiến thức	Bị test ở đâu
Object model	list/dict không bị mutate ngoài ý muốn
Mutable vs immutable	dict record không bị alias
Comprehension	load_records, summarize
Function design	parse → load → summarize
Exception	parse_line / main
Context manager	file I/O