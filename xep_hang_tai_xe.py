"""Xếp hạng tài xế Lalamove theo số chuyến trong tuần: bản cũ đúng nhưng chậm, bản mới cùng kết quả; đối chiếu theo hạt giống và đo."""
import random
import re
import timeit


def make_drivers():
    """Có sẵn. Danh sách (mã tài xế, số chuyến trong tuần) theo thứ tự đăng ký."""
    return [("LA104", 58), ("LA101", 73), ("LA107", 58), ("LA102", 91), ("LA108", 12), ("LA103", 73), ("LA106", 73), ("LA105", 0)]


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def slow_ranks(counts):
    """Có sẵn. Bản cũ (đúng, chậm): hạng của từng tài xế theo thứ tự đầu vào; hạng = 1 + số tài xế có số chuyến LỚN HƠN (đồng hạng thì hạng kế tiếp bị nhảy: 1, 2, 2, 4)."""
    ranks = []
    for mine in counts:
        higher = 0
        for other in counts:
            if other > mine:
                higher += 1
        ranks.append(higher + 1)
    return ranks


def fast_ranks(counts):
    """Bản mới: cùng kết quả với slow_ranks (cùng thứ tự đầu vào, cùng quy tắc đồng hạng), không dùng hai vòng lặp lồng nhau, không sửa counts."""
    if not counts:
        return []
    frequency = [0] * (max(counts) + 1)  # frequency[c] = số tài xế chạy c chuyến
    for count in counts:
        frequency[count] += 1
    rank_of = [0] * len(frequency)
    higher = 0  # số tài xế có số chuyến lớn hơn mức đang xét
    for count in range(len(frequency) - 1, -1, -1):
        rank_of[count] = higher + 1
        higher += frequency[count]
    return [rank_of[count] for count in counts]


def ranking(drivers):
    """Bảng xếp hạng: list (hạng, mã, số chuyến) xếp theo hạng tăng dần, cùng hạng thì theo mã tăng dần; dùng fast_ranks."""
    ranks = fast_ranks([count for _, count in drivers])
    rows = [(rank, code, count) for rank, (code, count) in zip(ranks, drivers)]
    return sorted(rows)  # so theo hạng trước, rồi theo mã (mã không trùng)


def add_driver(drivers, codes, code, count_text):
    """Thêm tài xế vào cuối drivers; mã dạng LA và 3 chữ số (nhận chữ thường, khoảng trắng hai đầu), không trùng mã trong tập codes (cập nhật luôn); số chuyến từ 0 đến 2000. Trả (mã, số chuyến)."""
    code = code.strip().upper()
    if not re.fullmatch(r"LA[0-9]{3}", code):
        raise ValueError("Mã tài xế phải có dạng LA và 3 chữ số")
    if code in codes:
        raise ValueError("Mã tài xế đã có: %s" % code)
    count = parse_number(count_text, 0, 2000, "Số chuyến")
    drivers.append((code, count))  # chỉ thêm khi mọi dữ liệu đều hợp lệ
    codes.add(code)
    return (code, count)


def random_case(rng, max_size, max_value):
    """Sinh một bộ số chuyến: gọi rng.randint(0, max_size) lấy số tài xế, rồi với mỗi tài xế gọi rng.randint(0, max_value)."""
    size = rng.randint(0, max_size)
    return [rng.randint(0, max_value) for _ in range(size)]


def compare(old, new, seed, rounds, max_size=8, max_value=4):
    """Tạo random.Random(seed), sinh rounds bộ, so old với new trên bản sao của từng bộ. Trả (số bộ lệch, bộ lệch đầu tiên hoặc None)."""
    rng = random.Random(seed)
    wrong = 0
    first_case = None
    for _ in range(rounds):
        case = random_case(rng, max_size, max_value)
        if old(list(case)) != new(list(case)):
            wrong += 1
            if first_case is None:
                first_case = case
    return (wrong, first_case)


def benchmark(sizes=(500, 1000, 2000)):
    """Có sẵn. Mỗi n một dòng (n, ms bản cũ, ms bản mới) với n tài xế, số chuyến ngẫu nhiên theo hạt giống 24."""
    rows = []
    for size in sizes:
        rng = random.Random(24)
        counts = [rng.randint(0, 2000) for _ in range(size)]
        rows.append((size, min(timeit.repeat(lambda: slow_ranks(counts), number=1, repeat=3)) * 1000,
                     min(timeit.repeat(lambda: fast_ranks(counts), number=1, repeat=3)) * 1000))
    return rows
