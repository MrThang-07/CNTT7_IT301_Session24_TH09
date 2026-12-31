"""Chương trình menu dòng lệnh xếp hạng tài xế Lalamove. Chạy: python main.py"""
from xep_hang_tai_xe import make_drivers, parse_number, slow_ranks, fast_ranks, ranking, add_driver, compare, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LALAMOVE - XẾP HẠNG TÀI XẾ THEO SỐ CHUYẾN =====")
    print("1. Xem bảng xếp hạng")
    print("2. Thêm tài xế")
    print("3. Đối chiếu bản cũ và bản mới")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu dùng bản mới; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    drivers = make_drivers()
    codes = {code for code, _ in drivers}  # tập mã để kiểm tra trùng
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                for rank, code, count in ranking(drivers):
                    print("Hạng %d | %s | %d chuyến" % (rank, code, count))
                print("Có %d tài xế" % len(drivers))
            elif choice == "2":
                code = input("Mã tài xế: ")
                count_text = input("Số chuyến: ")
                print("Đã thêm %s: %d chuyến" % add_driver(drivers, codes, code, count_text))
            elif choice == "3":
                seed = parse_number(input("Hạt giống: "), 0, 9999, "Hạt giống")
                rounds = parse_number(input("Số bộ: "), 1, 5000, "Số bộ")
                wrong, case = compare(slow_ranks, fast_ranks, seed, rounds)
                if wrong == 0:
                    print("Hạt giống %d: bản mới khớp bản cũ ở cả %d bộ" % (seed, rounds))
                else:
                    print("Hạt giống %d: lệch %d/%d bộ, bộ lệch đầu tiên %s" % (seed, wrong, rounds, case))
            elif choice == "4":
                print("n | bản cũ (ms) | bản mới (ms)")
                for size, old_ms, new_ms in benchmark():
                    print("n=%d | %.1f | %.2f" % (size, old_ms, new_ms))
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi: %s" % error)
        except (EOFError, KeyboardInterrupt):
            print()
            print("Tạm biệt!")
            break


if __name__ == "__main__":
    main()
