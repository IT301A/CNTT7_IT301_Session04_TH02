
"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    text = input(prompt).strip()

    if not text.isdigit():
        raise ValueError(message)

    number = int(text)

    if number < low or number > high:
        raise ValueError(message)

    return number


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bp = None

    while True:
        show_menu()

        try:
            choice = read_count(
                "Chọn chức năng (1-5): ",
                1,
                5,
                "Vui lòng chọn số từ 1 đến 5"
            )

            if choice == 1:
                principal = parse_money(input("Tiền gửi (đồng): "))
                rate_bp = parse_rate(input("Lãi suất (%/năm): "))

                print(
                    f"Đã lưu: gửi {money(principal)}, "
                    f"lãi {rate_bp / 100:.2f}%/năm."
                )

            elif choice == 2:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                months = read_count(
                    "Số tháng: ",
                    1,
                    600,
                    "Số tháng phải từ 1 đến 600"
                )

                result = balance_after(principal, rate_bp, months)
                print(f"Sau {months} tháng: {money(result)}.")

            elif choice == 3:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                target = parse_money(input("Số tiền mục tiêu (đồng): "))
                months = months_to_reach(principal, rate_bp, target)

                print(f"Cần {months} tháng để đạt {money(target)}.")

            elif choice == 4:
                if principal is None or rate_bp is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                years = read_count(
                    "Số năm: ",
                    1,
                    50,
                    "Số năm phải từ 1 đến 50"
                )

                results = yearly_table(principal, rate_bp, years)

                for index, amount in enumerate(results, 1):
                    print(f"Năm {index}: {money(amount)}")

            elif choice == 5:
                print("Đã thoát chương trình.")
                break

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
