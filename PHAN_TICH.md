# Phân tích và thiết kế: xếp hạng tài xế Lalamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng xếp hạng | không | `Hạng <h> \| <mã> \| <c> chuyến`, rồi `Có <n> tài xế` | Đồng hạng xếp theo mã, hạng kế tiếp nhảy cóc |
| 2. Thêm tài xế | mã (chuỗi), số chuyến (số nguyên 0–2000) | `Đã thêm <mã>: <c> chuyến` | Sai dạng mã, mã đã có, số chuyến sai: in `Lỗi: ...`, không thêm |
| 3. Đối chiếu | hạt giống 0–9999, số bộ 1–5000 | khớp cả r bộ, hoặc lệch k/r bộ | `Lỗi: Hạt giống phải là ...`, `Lỗi: Số bộ phải là ...` |
| 4. Đo | không | bảng n, ms bản cũ, ms bản mới | |
| 5. Thoát | không | `Tạm biệt!` | Lựa chọn khác 1–5: báo lựa chọn không hợp lệ |

Trường hợp biên của `fast_ranks`: `[]` cho `[]`; một tài xế cho `[1]`; tất cả bằng nhau thì mọi người hạng 1. Kết quả giữ đúng thứ tự đầu vào và `counts` không đổi.

## 2. Luồng chương trình

```
drivers = make_drivers(); codes = tập mã
lặp:
    in menu, đọc lựa chọn
    1: in ranking(drivers) và số tài xế
    2: đọc mã, số chuyến; add_driver(...)
    3: đọc hạt giống, số bộ; compare(slow_ranks, fast_ranks, ...)
    4: in benchmark()
    5: in "Tạm biệt!", thoát
    lỗi ValueError: in "Lỗi: ...", về menu
```

## 3. Số phép so sánh của bản cũ

Với mỗi tài xế, `slow_ranks` so `other > mine` với cả n tài xế, nên tổng là đúng **n²** phép so sánh, tức O(n²).

- n = 2.000: 4.000.000 phép so sánh.
- n = 200.000: 4·10¹⁰ phép so sánh.

## 4. Thiết kế bản mới và Big-O

Số chuyến là số nguyên nhỏ, không âm, nên dùng mảng đếm:

1. `frequency[c]` = số tài xế chạy c chuyến (một lượt qua `counts`).
2. Duyệt c từ lớn đến nhỏ: `rank_of[c] = higher + 1`, rồi `higher += frequency[c]`.
3. Trả `rank_of[count]` theo thứ tự đầu vào.

Ví dụ: tần số 91:1, 73:3, 58:2 cho hạng 91 là 1, hạng 73 là 2, hạng 58 là 5.

Gọi M là số chuyến lớn nhất (M ≤ 2000): thời gian O(n + M), bộ nhớ phụ O(M) không kể list kết quả. `ranking` còn sắp xếp bảng nên tốn O(n log n).

## 5. Bằng chứng cùng kết quả

| Hạt giống | Số bộ | Kết quả |
|---|---|---|
| 7 | 300 | bản mới khớp bản cũ ở cả 300 bộ |
| 24 | 300 | bản mới khớp bản cũ ở cả 300 bộ |
| 2026 | 300 | bản mới khớp bản cũ ở cả 300 bộ |

Số chuyến trong mỗi bộ chỉ từ 0 đến 4 nên đồng hạng xảy ra rất thường xuyên.

## 6. Số đo bản cũ và bản mới

Phiên bản Python, máy đo: Python 3.12.3, máy ảo Linux.

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 3.5 | 0.09 |
| 1000 | 15.5 | 0.12 |
| 2000 | 67.6 | 0.16 |

| Khi n gấp đôi | Bản cũ | Bản mới |
|---|---|---|
| 500 → 1000 | khoảng 4.4 lần | khoảng 1.3 lần |
| 1000 → 2000 | khoảng 4.4 lần | khoảng 1.3 lần |

Bản cũ tăng khoảng 4 lần, đúng với O(n²). Bản mới tăng ít hơn 2 lần vì phần duyệt M ≈ 2000 mức số chuyến không phụ thuộc n và đang chiếm phần lớn thời gian ở n nhỏ.

## 7. Nghiên cứu mở rộng: cProfile (nguồn đã đọc)

`cProfile` ghi lại mỗi lời gọi hàm trong lúc chạy; `pstats` đọc và sắp xếp kết quả. `ncalls` là số lần gọi, `tottime` là thời gian trong chính hàm đó (không kể hàm con), `cumtime` là thời gian kể cả hàm con.

Kết quả `python nghien_cuu.py` với 3.000 tài xế:

| Hàm | Số lời gọi | Tốn thời gian nhất |
|---|---|---|
| `slow_ranks` | 3002 | `slow_ranks` (161.75 ms) |
| `fast_ranks` | 5 | `fast_ranks` (0.24 ms) |

- `timeit` trả lời: đoạn mã chạy mất bao lâu.
- `cProfile` trả lời: thời gian nằm ở **hàm nào**, mỗi hàm được gọi **bao nhiêu lần**.
- Giới hạn: `cProfile` không đếm phép so sánh hay từng dòng lệnh, và việc theo dõi làm chương trình chậm thêm. Muốn so tốc độ thì dùng `timeit`.

Nguồn: tài liệu Python, "The Python Profilers", https://docs.python.org/3/library/profile.html
