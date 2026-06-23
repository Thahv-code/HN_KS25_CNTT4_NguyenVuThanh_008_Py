class Vehicle:
    def __init__(self, id, vehicle_name,license_plate,base_maintenance_fee,kilometers,cost_per_km):
        self.id = id
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenance_fee = base_maintenance_fee  # Phi bao tri co dinh
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km  # Chi phi bao tri theo moi km

        self.total_maintenance_cost = 0  # Tong chi phi bao tri
        self.maintenance_type = ""  # Phan loai chi phi bao tri

    def calculate_maintenance_cost(self):
        self.total_maintenance_cost = (
            self.base_maintenance_fee + self.kilometers * self.cost_per_km
        )

    def classify_maintenance(self):
        maintenance = self.total_maintenance_cost
        if maintenance < 1000000:
            self.maintenance_type = "Thấp"
        elif maintenance <= 5000000:
            self.maintenance_type = "Trung bình"
        elif maintenance < 15000000:
            self.maintenance_type = "Cao"
        else:
            self.maintenance_type = "Rất cao"


class VehicleManager:
    def __init__(self):
        self.vehicles = []

    def find_vehicle(self, id):
        for vehicle in self.vehicles:
            if vehicle.id == id:
                return vehicle
        return None

    def add_vehicle(self):
        id = input("Nhập mã phương tiện: ").strip().upper()
        if id == "":
            print("Mã phương tiện không được rỗng")
            return
        if self.find_vehicle(id):
            print("Mã phuơng tiện không được trùng")
            return
        vehicle_name = input("Nhập tên phương tiện: ").strip()
        if vehicle_name == "":
            print("Ten phuong tien khong duoc rong!")
            return
        license_plate = input("Nhap bien so xe: ").strip()
        base_maintenance_fee = input_int("Nhap phi bao tri co dinh: ", 0)
        kilometers = input_float("Nhap so km da di: ", 0)
        cost_per_km = input_float("Nhap chi phi bao tri moi km: ", 0)

        vehicle = Vehicle(id,vehicle_name,license_plate,base_maintenance_fee,kilometers,cost_per_km,)
        vehicle.calculate_maintenance_cost()
        vehicle.classify_maintenance()

        self.vehicles.append(vehicle)
        print("Them phuong tien thanh cong")

    def show_all(self):
        if len(self.vehicles) == 0:
            print("Danh sach phuong tien dang rong")
            return

        print("-" * 120)
        print(
            f"{'Ma PT':<10}"
            f"{'Ten phuong tien':<25}"
            f"{'Bien so xe':<15}"
            f"{'Phi bao tri co dinh':<22}"
            f"{'So km da di':<15}"
            f"{'Chi phi/km':<15}"
            f"{'Tong chi phi':<15}"
            f"{'Phan loai':<15}"
        )
        print("-" * 120)

        for vehicle in self.vehicles:
            print(
                f"{vehicle.id:<10}"
                f"{vehicle.vehicle_name:<25}"
                f"{vehicle.license_plate:<15}"
                f"{vehicle.base_maintenance_fee:<22}"
                f"{vehicle.kilometers:<15}"
                f"{vehicle.cost_per_km:<15}"
                f"{vehicle.total_maintenance_cost:<15}"
                f"{vehicle.maintenance_type:<15}"
            )

    def update_vehicle(self):
        id = input("Nhap ma phuong tien can cap nhat: ").strip()

        vehicle = self.find_vehicle(id)

        if vehicle is None:
            print("Khong tim thay phuong tien can cap nhat!")
            return

        vehicle.license_plate = input("Nhap bien so moi: ").strip()
        vehicle.base_maintenance_fee = input_int("Nhap phi bao tri co dinh moi: ", 0)
        vehicle.kilometers = input_float("Nhap so km moi: ", 0)
        vehicle.cost_per_km = input_float("Nhap chi phi/km moi: ", 0)

        vehicle.calculate_maintenance_cost()
        vehicle.classify_maintenance()

        print("Cap nhat phuong tien thanh cong!")

    def delete_vehicle(self):
        id = input("Nhap ma phuong tien can xoa: ").strip()

        vehicle = self.find_vehicle(id)

        if vehicle is None:
            print("Khong tim thay phuong tien can xoa!")
            return

        choice = input("Ban co chac muon xoa phuong tien nay khong? (Y/N): ")

        if choice in ["Y", "y"]:
            self.vehicles.remove(vehicle)
            print("Xoa phuong tien thanh cong!")
        elif choice in ["N", "n"]:
            print("Da huy thao tac xoa!")
        else:
            print("Lua chon khong hop le!")

    def search_vehicle(self):
        keyword = input("Nhap tu khoa tim kiem: ").strip().lower()

        found = False

        print("-" * 120)

        for vehicle in self.vehicles:
            if keyword in vehicle.vehicle_name.lower():
                found = True
                print(
                    f"{vehicle.id:<10}"
                    f"{vehicle.vehicle_name:<25}"
                    f"{vehicle.license_plate:<15}"
                    f"{vehicle.base_maintenance_fee:<22}"
                    f"{vehicle.kilometers:<15}"
                    f"{vehicle.cost_per_km:<15}"
                    f"{vehicle.total_maintenance_cost:<15}"
                    f"{vehicle.maintenance_type:<15}"
                )

        if not found:
            print("Khong tim thay phuong tien phu hop!")


def input_float(message, min_value):
    while True:
        try:
            value = float(input(message))
            if value < min_value:
                print("Gia tri khong hop le!")
                continue
            return value
        except ValueError:
            print("Vui long nhap so hop le!")


def input_int(message, min_value, max_value=None):
    while True:
        try:
            value = int(input(message))
            if value < min_value:
                print(f"Gia tri phai lon hon hoac bang {min_value}!")
                continue
            if max_value is not None and value > max_value:
                print(f"Gia tri phai nho hon hoac bang {max_value}!")
                continue
            return value
        except ValueError:
            print("Vui long nhap so nguyen hop le!")


def main():
    manager = VehicleManager()  
    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoat
=====================================
Nhập lựa chọn của bạn: """)

        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_vehicle()
            case "3":
                manager.update_vehicle()
            case "4":
                manager.delete_vehicle()
            case "5":
                manager.search_vehicle()
            case "6":
                print("Cam on ban da su dung he thong quan ly phuong tien!")
                break 
            case _:
                print("Lựa chọn không hợp lệ, vui lòng thử lại!")


main()
