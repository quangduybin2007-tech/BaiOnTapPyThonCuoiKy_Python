class Product():
    def __init__(self, id, name, import_price, quantity, storage_fee):
        self.id = id
        self.name = name
        self.import_price = import_price
        self.quantity = quantity
        self.storage_fee = storage_fee
        self._total_value = 0
        self._stock_status = ""

        self.calculate_total_value()
        self.classify_stock_status()
    
    @property
    def get_total_value(self):
        total_value = self._total_value
        return total_value

    

    def calculate_total_value(self):
        self._total_value = (self.import_price * self.quantity) + self.storage_fee

    @property
    def get_stock_status(self):
        stock_status = self._stock_status
        return stock_status
    def classify_stock_status(self):
        if self._total_value >= 30000000:
            self._stock_status = "Rất cao"
        elif self._total_value >= 15000000 and self._total_value < 30000000:
            self._stock_status = "Cao"
        elif self._total_value >= 9000000 and self._total_value < 15000000:
            self._stock_status = "Trung bình"
        else:
            self._stock_status ="Thấp(An Toàn)"

class ProductManager():
    def __init__(self):
        self.product =[]

    def show_product(self):
        if not self.product:
            print("Chưa có sản phẩm nào để hiển thị!!")
            return
        print("Danh sách sản phẩm")
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<25} | {'Giá nhập':<10} | {'Số lượng':<10} | {'CHi phí kho':<10} | {'Tổng giá trị':<10} | {'Trạng thái tồn':<12}")
        for pro in self.product:
            print(f"{pro.id:<10} | {pro.name:<25} | {pro.import_price:<10} | {pro.quantity:<10} | {pro.storage_fee:<10} | {pro.get_total_value:<10} | {pro.get_stock_status:<12}")
            
        return
    def add_product(self):
        product_id = input("Nhập vào mã sản phẩm:")
        if not product_id :
            print("Mã sản phẩm không được để trống")
            return
        for pro in self.product:
            if product_id == pro.id:
                print("Mã sản phẩm đã tồn tại")
                return
        product_name = input("Nhập vào tên của sản phẩm:")
        if not product_name :
            print("Tên sản phẩm không được để trống!!")
            return
        product_import_price = int(input("Nhập vào giá nhập kho của sản phẩm:"))
        if not product_import_price:
            print("Giá nhập không được để trống!!")
            return
        try:
            if product_import_price <= 0 :
                raise ValueError
        except ValueError:
            print("Giá phải lớn hơn 0!!")
            return
        product_quantity = int(input("Nhập vào số lượng tồn kho:"))
        if not product_quantity:
            print("Số lượng tồn kho không được để trống!!")
            return
        try:
            if product_quantity <=0 or product_quantity > 1000:
                raise ValueError
        except ValueError:
            print("Số lượng tồn kho không được bé hơn 0 và vượt quá 1000!")
            return
        product_storage_fee = int(input("Nhập vào chi phí kho:"))
        if not product_storage_fee:
            print("Chi phí kho không được để trống!!")
            return
        try:
            if product_storage_fee <= 0:
                raise ValueError
        except ValueError:
            print("Chi phí kho phải lớn hơn 0!")
            return
        product = Product(product_id, product_name, product_import_price, product_quantity, product_storage_fee)
        product.calculate_total_value()
        product.classify_stock_status()
        self.product.append(product)
        print("Thêm sản phẩm thành công!")
        return
    
    def update_product(self):
        found = False
        product_id = input("Nhập vào mã sản phẩm bạn muốn cập nhật:")
        if not product_id:
            print("Mã sản phẩm không được để trống!")
            return
        for pro in self.product:
            if product_id == pro.id:
                found = True
                product_import_price = int(input("Nhập vào giá nhập kho của sản phẩm:"))
                if not product_import_price:
                    print("Không được để trống!")
                    return
                try:
                    if product_import_price <= 0:
                        raise ValueError
                except ValueError:
                    print("Phải lớn hơn 0!")
                    return
                product_quantity = int(input("Nhập vào số lượng tồn kho:"))
                if not product_quantity:
                    print("Không được để trống!")
                    return
                try:
                    if product_quantity <= 0 or product_quantity > 1000:
                        raise ValueError
                except ValueError:
                    print("Phải nằm trong 0 đến 1000!")
                    return
                product_storage_fee = int(input("Nhập vào chi phí kho:"))
                if not product_storage_fee:
                    print("Không được để trống!")
                    return
                try:
                    if product_storage_fee <= 0:
                        raise ValueError
                except ValueError:
                    print("Phải lớn hơn 0!")
                    return
                pro.import_price = product_import_price
                pro.quantity = product_quantity
                pro.storage_fee = product_storage_fee
                pro.calculate_total_value()
                pro.classify_stock_status()
                print("Cập nhật thành công")
        if not found:
            print("Không tìm thấy mã sản phẩm!")
            return

    def delete_product(self):
        found = False
        product_id = input("Nhập vào tên của sản phẩm muốn tìm:")
        if not product_id:
            print("Không được để trống!")

        for pro in self.product:
            if product_id == pro.id:
                found = True
                conform = input("Bạn có chắc muốn xóa sản phẩm này không(Y/N):")
                if conform.upper() == "Y":
                    self.product.remove(pro)
                    print("Xóa sản phẩm thành công!")
                    return
                else:
                    print("Giữ lại sản phẩm")
                    return
        if not found:
            print("Không tìm thấy tên sản phẩm!")
            return 

    def search_product(self):
        found = False
        product_name = input("Nhập tên của sản phẩm cần tìm kiếm:")
        if not product_name:
            print("Tên sản phẩm không được để trống!")
            return
        for pro in self.product:
            if product_name.lower() in pro.name.lower():
                print(f"{pro.id:<10} | {pro.name:<25} | {pro.import_price:<10} | {pro.quantity:<10} | {pro.storage_fee:<10} | {pro._total_value:<10} | {pro._stock_status:<12}")
                found = True
                return
        if not found:
            print("Không tìm thấy tên sản phẩm!")
            return
        


def menu():
    
    print("*" * 80)
    print("===============Menu==============")
    print("*"*80)
    print("1.Hiển thị danh sách sản phẩm trong kho")
    print("2.Nhập sản phẩm mới vào kho")
    print("3.Cập nhật thông tin sản phẩm")
    print("4.Xóa sản phẩm khỏi kho")
    print("5.Tìm kiếm sản phẩm theo tên")
    print("6.Thoát")

def main():
    manager = ProductManager()
    while True:
        menu()
        choice = input("Nhập vào lựa chọn của bạn:")
        match choice:
            case "1":
                manager.show_product()
            case "2":
                manager.add_product()
            case "3":
                manager.update_product()
            case "4":
                manager.delete_product()
            case "5":
                manager.search_product()
            case "6":
                print("Thoát chương trình!!")
                return
            case _:
                print("Lựa chọn không hợp lệ")

        


main()
            

        
