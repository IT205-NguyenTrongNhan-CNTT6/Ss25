class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.__account_number = account_number
        self.__account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name: str):
        new_name = new_name.strip()

        if not new_name:
            print("Tên tài khoản không được để trống")
            return

        if len(new_name) < 3:
            print("Tên tài khoản phải từ 3 ký tự trở lên")
            return

        self.__account_name = new_name.upper()

    @staticmethod
    def validate_account_number(account_number: str):
        return account_number.isdigit() and len(account_number) == 10

    @staticmethod
    def validate_amount(amount):
        return isinstance(amount, (int, float)) and amount > 0

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if not isinstance(new_fee, int) or new_fee < 0:
            print("Phí giao dịch không hợp lệ")
            return

        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if not self.validate_amount(amount):
            print("Số tiền nạp không hợp lệ")
            return

        self.__balance += amount
        print("Đã nạp tiền thành công")

    def withdraw(self, amount):
        if not self.validate_amount(amount):
            print("Số tiền rút không hợp lệ")
            return

        total = amount + self.transaction_fee

        if self.__balance < total:
            print("Số dư tài khoản không đủ")
            return

        self.__balance -= total
        print("Đã rút tiền thành công")

    def display_info(self):
        print(f"Tên ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.__account_number}")
        print(f"Tên chủ tài khoản: {self.__account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VNĐ")
        print(f"Phí giao dịch hiện tại: {self.transaction_fee:,} VNĐ")


def main():
    current_account = None

    while True:
        print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
""")

        choice = input("Nhập lựa chọn của bạn: ").strip()

        match choice:
            case "1":
                while True:
                    acc_number_input = input("Nhập số TK: ").strip()
                    acc_name_input = input("Nhập tên TK: ").strip()

                    if BankAccount.validate_account_number(acc_number_input):
                        current_account = BankAccount(
                            acc_number_input,
                            acc_name_input
                        )
                        print("Đã mở tài khoản thành công")
                        break
                    else:
                        print("Số tài khoản phải gồm đúng 10 chữ số")

            case "2":
                if not current_account:
                    print("Chưa có tài khoản, vui lòng mở tài khoản trước")
                    continue

                current_account.display_info()

            case "3":
                if not current_account:
                    print("Chưa có tài khoản")
                    continue

                while True:
                    turn = input(
                        "Nhập lựa chọn (Nạp/Rút): "
                    ).strip().lower()

                    if turn == "nạp":
                        try:
                            amount = int(
                                input("Nhập số tiền muốn nạp: ")
                            )
                            current_account.deposit(amount)
                            break
                        except ValueError:
                            print("Vui lòng nhập số hợp lệ")

                    elif turn == "rút":
                        try:
                            amount = int(
                                input("Nhập số tiền muốn rút: ")
                            )
                            current_account.withdraw(amount)
                            break
                        except ValueError:
                            print("Vui lòng nhập số hợp lệ")

                    else:
                        print("Lựa chọn không hợp lệ")

            case "4":
                if not current_account:
                    print("Chưa có tài khoản")
                    continue

                new_name = input(
                    "Nhập tên mới của tài khoản: "
                )
                current_account.account_name = new_name
                print("Đã cập nhật thành công")

            case "5":
                try:
                    transaction_fee = int(
                        input("Nhập phí giao dịch mới: ")
                    )

                    BankAccount.update_transaction_fee(
                        transaction_fee
                    )

                    print("Đã cập nhật thành công")

                except ValueError:
                    print("Phí giao dịch phải là số nguyên")

            case "6":
                print("Đã thoát chương trình")
                break

            case _:
                print("Lựa chọn không hợp lệ")


if __name__ == "__main__":
    main()