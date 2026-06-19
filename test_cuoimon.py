class Product:
    def __init__(self, id="", name="", price=0, quantity_sold=0, discount=0):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount

        self.total_revenue = 0
        self.revenue_type = ""

    def calculate_revenue(self):
        total_revenue = self.price * self.quantity_sold - self.discount

        if total_revenue < 0:
            total_revenue = 0

        self.total_revenue = total_revenue

    def classify_revenue(self):
        if self.total_revenue < 5_000_000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20_000_000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50_000_000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return

        print(
            f"{'Mã SP':<10}"
            f"{'Tên sản phẩm':<25}"
            f"{'Giá bán':<15}"
            f"{'SL bán':<10}"
            f"{'Giảm giá':<15}"
            f"{'Doanh thu':<15}"
            f"{'Loại DT':<15}"
        )

        for product in self.products:
            print(
                f"{product.id:<10}"
                f"{product.name:<25}"
                f"{product.price:<15}"
                f"{product.quantity_sold:<10}"
                f"{product.discount:<15}"
                f"{product.total_revenue:<15}"
                f"{product.revenue_type:<15}"
            )

    def check_id(self, to):
        while True:
            id = input(f"Hãy nhập ID bạn muốn {to}: ").strip().upper()

            if not id:
                print("Mã sản phẩm không được để trống")
                continue

            for product in self.products:
                if product.id == id:
                    return product, id

            return None, id

    def check_text(self, to):
        while True:
            name = input(f"Hãy nhập tên sản phẩm bạn muốn {to}: ").strip()

            if not name:
                print("Tên sản phẩm không được để trống")
                continue

            return name

    def check_price(self, text):
        while True:
            try:
                value = int(input(text))

                if value < 0:
                    print("Dữ liệu phải >= 0")
                    continue

                return value

            except ValueError:
                print("Dữ liệu không hợp lệ!")

    def check_quantity(self):
        while True:
            try:
                quantity = int(input("Hãy nhập số lượng đã bán: "))

                if quantity < 0 or quantity > 10000:
                    print("Số lượng phải từ 0 đến 10000")
                    continue

                return quantity

            except ValueError:
                print("Dữ liệu không hợp lệ!")

    def add_product(self):
        product, product_id = self.check_id("thêm")

        if product is not None:
            print("Mã sản phẩm đã tồn tại")
            return

        name = self.check_text("thêm")
        price = self.check_price("Hãy nhập giá bán: ")
        quantity_sold = self.check_quantity()
        discount = self.check_price("Hãy nhập giảm giá: ")

        new_product = Product(
            product_id,
            name,
            price,
            quantity_sold,
            discount
        )

        new_product.calculate_revenue()
        new_product.classify_revenue()

        self.products.append(new_product)

        print("Thêm sản phẩm thành công!")

    def update_product(self):
        product = self.check_id("cập nhật")[0]

        if product is None:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return

        product.price = self.check_price("Hãy nhập giá bán mới: ")
        product.quantity_sold = self.check_quantity()
        product.discount = self.check_price("Hãy nhập giảm giá mới: ")

        product.calculate_revenue()
        product.classify_revenue()

        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        product = self.check_id("xóa")[0]

        if product is None:
            print("Không tìm thấy sản phẩm cần xóa!")
            return

        while True:
            choice = input(
                "Bạn có chắc muốn xóa sản phẩm này không? (Y/N): "
            ).strip().lower()

            if choice == "y":
                self.products.remove(product)
                print("Xóa sản phẩm thành công!")
                return

            elif choice == "n":
                print("Đã hủy thao tác xóa!")
                return

            else:
                print("Lựa chọn không hợp lệ!")

    def search_product(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return

        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()

        found = False

        for product in self.products:
            if keyword in product.name.lower():
                print(
                    f"{product.id} | "
                    f"{product.name} | "
                    f"{product.price} | "
                    f"{product.total_revenue} | "
                    f"{product.revenue_type}"
                )
                found = True

        if not found:
            print("Không tìm thấy sản phẩm phù hợp!")

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return

        low = 0
        medium = 0
        good = 0
        high = 0

        for product in self.products:
            if product.revenue_type == "Thấp":
                low += 1

            elif product.revenue_type == "Trung bình":
                medium += 1

            elif product.revenue_type == "Khá":
                good += 1

            elif product.revenue_type == "Cao":
                high += 1

        print("\n===== THỐNG KÊ DOANH THU =====")
        print(f"{'Phân loại':<15}{'Số lượng'}")
        print(f"{'Thấp':<15}{low}")
        print(f"{'Trung bình':<15}{medium}")
        print(f"{'Khá':<15}{good}")
        print(f"{'Cao':<15}{high}")


def main():
    manager = ProductManager()

    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================
Nhập lựa chọn của bạn:
""").strip()

        match choice:
            case "1":
                manager.show_all()

            case "2":
                manager.add_product()

            case "3":
                manager.update_product()

            case "4":
                manager.delete_product()

            case "5":
                manager.search_product()

            case "6":
                manager.statistics()

            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


main()
