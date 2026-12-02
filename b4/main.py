"""Giao diện menu CLI cho bảng doanh số TGDĐ Quận 7."""

from doanh_so import (
    add_sales, average_sales, best_and_worst, count_kpi,
    format_staff, make_staff, ranking, remove_staff,
)


def read_input(prompt):
    """Đọc dữ liệu; trả None khi luồng nhập kết thúc."""
    try:
        return input(prompt)
    except EOFError:
        return None


def show_staff(rows):
    """In danh sách nhân viên theo thứ tự hiện tại của rows."""
    for index, person in enumerate(rows, start=1):
        print(f"{index}. {format_staff(person)}")


def view_menu(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = read_input("Chọn cách xem: ")
    if choice is None:
        return
    if choice == "1":
        show_staff(staff)
    elif choice == "2":
        show_staff(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def update_menu(staff):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    choice = read_input("Chọn cập nhật: ")
    if choice is None:
        return

    if choice == "1":
        code = read_input("Mã nhân viên: ")
        if code is None:
            return
        amount = read_input("Doanh số đơn mới (triệu): ")
        if amount is None:
            return
        try:
            person = add_sales(staff, code, amount)
            print(f"Đã cập nhật: {format_staff(person)}")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        code = read_input("Mã nhân viên: ")
        if code is None:
            return
        try:
            person = remove_staff(staff, code)
            print(f"Đã xóa {person[0]} - {person[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    else:
        print("Lựa chọn không hợp lệ.")


def stats_menu(staff):
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = read_input("Chọn thống kê: ")
    if choice is None:
        return

    if choice == "1":
        threshold = read_input("Ngưỡng KPI (triệu): ")
        if threshold is None:
            return
        try:
            count = count_kpi(staff, threshold)
            print(f"Đạt KPI {int(threshold.strip())} triệu: {count}/{len(staff)} nhân viên.")
        except ValueError as error:
            print(f"Lỗi: {error}")
    elif choice == "2":
        average = average_sales(staff)
        print(f"Doanh số trung bình: {average:.1f}".replace(".", ",") + " triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    staff = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        choice = read_input("Chọn chức năng (1-5): ")
        if choice is None:
            break

        if choice == "1":
            view_menu(staff)
        elif choice == "2":
            update_menu(staff)
        elif choice == "3":
            best, worst = best_and_worst(staff)
            if best is None:
                print("Chưa có nhân viên nào.")
            else:
                print(f"Cao nhất: {format_staff(best)}")
                print(f"Thấp nhất: {format_staff(worst)}")
        elif choice == "4":
            stats_menu(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
