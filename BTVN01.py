class BankAccount:
    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self.__account_name = account_name.strip().upper()
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self.__account_name

    @account_name.setter
    def account_name(self, new_name):
        trimmed_name = new_name.strip()
        if trimmed_name == "":
            print("Tên tài khoản không được để trống")
        else:
            self.__account_name = trimmed_name.upper()
            print(f"Cập nhật thành công. Tên mới: {self.__account_name}")

    @staticmethod
    def validate_account_number(account_number):
        if len(account_number) == 10 and account_number.isdigit():
            return True
        return False

    @classmethod
    def update_transaction_fee(cls, new_fee):
        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(f"Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,.0f} VND")
        else:
            cls.transaction_fee = new_fee
            print(f"Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,.0f} VND")

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
        else:
            self.__balance += amount
            print(f"Nạp tiền thành công: +{amount:,.0f} VND")
            print(f"Số dư mới: {self.__balance:,.0f} VND")

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
        else:
            total_deduction = amount + self.transaction_fee
            if self.__balance < total_deduction:
                print("Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch")
                print(f"Số dư mới: {self.__balance:,.0f} VND")
            else:
                self.__balance -= total_deduction
                print(f"Rút tiền thành công: -{amount:,.0f} VND")
                print(f"Phí giao dịch: {self.transaction_fee:,.0f} VND")
                print(f"Số dư mới: {self.__balance:,.0f} VND")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {self.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.__balance:,.0f} VND")
        print(f"Phí giao dịch: {self.transaction_fee:,.0f} VND")


def main():
    current_account = None

    while True:
        choice = input("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
Chọn chức năng (1-6): """).strip()

        match choice:
            case "1":
                print("\n--- MỞ TÀI KHOẢN MỚI ---")
                account_number_input = input("Nhập số tài khoản 10 chữ số: ").strip()
                
                if not BankAccount.validate_account_number(account_number_input):
                    print("Số tài khoản không hợp lệ!")
                    print("Số tài khoản phải gồm đúng 10 chữ số.")
                else:
                    account_name_input = input("Nhập tên chủ tài khoản: ").strip()
                    current_account = BankAccount(account_number_input, account_name_input)
                    print("Mở tài khoản thành công!")
                    print(f"Số tài khoản: {current_account.account_number}")
                    print(f"Tên chủ tài khoản: {current_account.account_name}")

            case "2":
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    current_account.display_info()

            case "3":
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
                    print("1. Nạp tiền")
                    print("2. Rút tiền")
                    transaction_choice = input("Chọn loại giao dịch (1-2): ").strip()
                    
                    match transaction_choice:
                        case "1":
                            amount_str = input("Nhập số tiền giao dịch: ").strip()
                            if amount_str.isdigit():
                                amount_input = float(amount_str)
                                current_account.deposit(amount_input)
                            else:
                                print("Số tiền giao dịch không hợp lệ")
                        case "2":
                            amount_str = input("Nhập số tiền giao dịch: ").strip()
                            if amount_str.isdigit():
                                amount_input = float(amount_str)
                                current_account.withdraw(amount_input)
                            else:
                                print("Số tiền giao dịch không hợp lệ")
                        case _:
                            print("Loại giao dịch không hợp lệ!")

            case "4":
                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print("Vui lòng mở tài khoản ở Chức năng 1 trước.")
                else:
                    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")
                    new_name_input = input("Nhập tên mới: ").strip()
                    current_account.account_name = new_name_input

            case "5":
                print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")
                print(f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,.0f} VND")
                fee_str = input("Nhập phí giao dịch mới: ").strip()
                
                is_negative = fee_str.startswith("-") and fee_str[1:].isdigit()
                is_positive = fee_str.isdigit()
                
                if is_negative or is_positive:
                    new_fee_input = float(fee_str)
                    BankAccount.update_transaction_fee(new_fee_input)
                else:
                    print("Phí giao dịch không hợp lệ")

            case "6":
                print("Cảm ơn bạn đã sử dụng Vietcombank Digibank!")
                break
                
            case _:
                print("Vui lòng chọn chức năng hợp lệ từ 1 đến 6.")


main()