
from mau_in import make_templates, clean, check_template, is_balanced, add_template


def show_menu():
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def main():
    templates = make_templates()

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-4): ").strip()

            if choice not in ("1", "2", "3", "4"):
                raise ValueError("Vui lòng chọn chức năng từ 1 đến 4")

            if choice == "1":
                for index, template in enumerate(templates, start=1):
                    print(f"{index}. {template}")

            elif choice == "2":
                text = input("Mẫu in: ")
                result = add_template(templates, text)
                print(f"Đã thêm mẫu in: {result}")

            elif choice == "3":
                print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")

                sub_choice = input("Chọn cách kiểm tra: ").strip()

                if sub_choice not in ("1", "2"):
                    raise ValueError("Vui lòng chọn cách kiểm tra 1 hoặc 2")

                text = clean(input("Mẫu in: "))

                if sub_choice == "1":
                    if is_balanced(text):
                        print("Hợp lệ")
                    else:
                        print("Không hợp lệ")

                else:
                    error = check_template(text)

                    if error is None:
                        print("Hợp lệ")
                    else:
                        print(error)

            elif choice == "4":
                print("Đã thoát chương trình.")
                break

        except ValueError as error:
            print(f"Lỗi: {error}")

        except EOFError:
            print("\nĐã thoát chương trình.")
            break


if __name__ == "__main__":
    main()
