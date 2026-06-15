import re #Thư viện Regular Expression (biểu thức chính quy)

class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price <= 0:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")
        else:
            self.__base_price = new_price

    @property
    def is_available(self):
        return self.__is_available

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return self.__base_price * (1 + MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    @staticmethod
    def is_valid_item_id(item_code):
        return re.match(r"^[A-Z]{2}[0-9]{2}$", item_code) != None


menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000)
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
    print("4. Điều chỉnh giá gốc của món")
    print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        print("\n--- THỰC ĐƠN ---")

        for item in menu_db:
            if item.is_available:
                status = "Đang bán"
            else:
                status = "Hết hàng"

            print(f"Mã: {item.item_id} | Tên: {item.item_name} | Trạng thái: {status} | Giá niêm yết: {item.calculate_selling_price():,.0f} VNĐ")

    elif choice == "2":
        print("\n--- THÊM MÓN MỚI ---")

        item_id = input("Nhập mã món: ")

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            continue

        check_duplicate = False

        for item in menu_db:
            if item.item_id == item_id:
                check_duplicate = True
                break

        if check_duplicate:
            print("Mã món đã tồn tại!")
            continue

        item_name = input("Nhập tên món: ")
        base_price = float(input("Nhập giá gốc: "))

        new_item = MenuItem(item_id, item_name, base_price)
        menu_db.append(new_item)

        print("Thêm món mới thành công!")

    elif choice == "3":
        print("\n--- CẬP NHẬT TRẠNG THÁI ---")
        item_id = input("Nhập mã món: ")
        found = False

        for item in menu_db:
            if item.item_id == item_id:
                item.toggle_availability()

                if item.is_available:
                    print(f"Đã cập nhật {item.item_name} thành ĐANG BÁN!")
                else:
                    print(f"Đã cập nhật {item.item_name} thành HẾT HÀNG!")

                found = True
                break

        if not found:
            print("Không tìm thấy món.")

    elif choice == "4":
        print("\n--- ĐIỀU CHỈNH GIÁ ---")

        item_id = input("Nhập mã món: ")
        found = False

        for item in menu_db:
            if item.item_id == item_id:
                new_price = float(input("Nhập giá mới: "))
                item.base_price = new_price
                found = True
                break

        if not found:
            print("Không tìm thấy món.")

    elif choice == "5":
        print("\n--- CẬP NHẬT PHỤ PHÍ ---")
        print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100}%")

        new_rate = float(input("Nhập phụ phí mới: "))
        MenuItem.update_service_charge(new_rate)

        print("Cập nhật phụ phí thành công!")

    elif choice == "6":
        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:
        print("Lựa chọn không hợp lệ!")