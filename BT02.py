class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) < 6:
            raise ValueError("Password is too short")
        self.__password = new_password

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print(f"Đã thêm Profile: {profile_name}")

    def upgrade_plan(self, new_plan):
        valid_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in valid_plans:
            print("Gói cước không hợp lệ")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")

        if self.profiles:
            print("Danh sách Profile:")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")
        else:
            print("Danh sách Profile: Chưa có")


def main():
    current_account = None

    while True:
        print("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
""")

        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                print("\n--- ĐĂNG KÝ TÀI KHOẢN ---")

                while True:
                    email = input("Nhập Email: ").strip()

                    if not NetflixAccount.validate_email(email):
                        print(
                            "Email không hợp lệ, vui lòng chứa ký tự '@' và '.'"
                        )
                        continue

                    while True:
                        password = input("Nhập mật khẩu: ").strip()

                        try:
                            account = NetflixAccount(email)
                            account.password = password

                            current_account = account

                            print("Đăng ký tài khoản thành công!")
                            print(f"Email: {email}")
                            print(f"Gói cước: {current_account.plan}")
                            break

                        except ValueError as e:
                            print(e)

                    break

            case "2":
                if not current_account:
                    print(
                        "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                    )
                    continue

                current_account.display_info()

            case "3":
                if not current_account:
                    print(
                        "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                    )
                    continue

                print("\n--- THÊM PROFILE ---")

                profile_name = input(
                    "Nhập tên Profile: "
                ).strip()

                if not profile_name:
                    print("Tên Profile không được để trống")
                    continue

                current_account.add_profile(profile_name)

            case "4":
                if not current_account:
                    print(
                        "Vui lòng đăng ký tài khoản trước (Chức năng 1)"
                    )
                    continue

                print("""
--- NÂNG CẤP GÓI CƯỚC ---
1. Basic
2. Standard
3. Premium
""")

                plan_choice = input(
                    "Chọn gói cước: "
                ).strip()

                match plan_choice:
                    case "1":
                        current_account.upgrade_plan(
                            "Basic"
                        )
                    case "2":
                        current_account.upgrade_plan(
                            "Standard"
                        )
                    case "3":
                        current_account.upgrade_plan(
                            "Premium"
                        )
                    case _:
                        print("Lựa chọn không hợp lệ")

            case "5":
                print(
                    "\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---"
                )

                print(
                    f"Giới hạn hiện tại: "
                    f"{NetflixAccount.max_profiles}"
                )

                try:
                    new_limit = int(
                        input(
                            "Nhập giới hạn Profile mới: "
                        )
                    )

                    if new_limit <= 0:
                        print(
                            "Giới hạn phải lớn hơn 0"
                        )
                        continue

                    NetflixAccount.update_max_profiles(
                        new_limit
                    )

                    print(
                        f"Đã cập nhật giới hạn Profile "
                        f"toàn hệ thống thành "
                        f"{NetflixAccount.max_profiles}"
                    )

                except ValueError:
                    print(
                        "Vui lòng nhập một số nguyên hợp lệ"
                    )

            case "6":
                print(
                    "Cảm ơn bạn đã sử dụng Netflix Account Manager!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()