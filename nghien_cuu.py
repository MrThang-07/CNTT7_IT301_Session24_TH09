"""Nghiên cứu mở rộng: chạy hai bản xếp hạng dưới cProfile. Chạy: python nghien_cuu.py"""
import cProfile
import pstats
import random

from xep_hang_tai_xe import slow_ranks, fast_ranks


def profile(func, counts):
    """Chạy func(counts) dưới cProfile; trả (tổng số lời gọi, tên hàm tốn nhiều tottime nhất, tottime giây)."""
    profiler = cProfile.Profile()
    profiler.runcall(func, counts)
    stats = pstats.Stats(profiler)
    # mỗi giá trị: (lời gọi gốc, tổng lời gọi, tottime, cumtime, nơi gọi)
    key, value = max(stats.stats.items(), key=lambda item: item[1][2])
    return stats.total_calls, key[2], value[2]


def main():
    """In số lời gọi và hàm tốn thời gian nhất của từng bản với 3.000 tài xế."""
    rng = random.Random(24)
    counts = [rng.randint(0, 2000) for _ in range(3000)]
    for func in (slow_ranks, fast_ranks):
        calls, name, seconds = profile(func, counts)
        print("%s: %d lời gọi hàm; tốn nhất: %s (%.2f ms)" % (func.__name__, calls, name, seconds * 1000))


if __name__ == "__main__":
    main()
