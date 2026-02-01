from abc import ABC, abstractmethod

class SanPham(ABC):
    def __init__(self, ma, ten, don_gia, so_luong):
        self.ma = ma
        self.ten = ten
        self.don_gia = don_gia
        self.so_luong = so_luong

    @abstractmethod
    def thue(self):
        pass

    def thanh_tien(self):
        return self.don_gia * self.so_luong * (1 + self.thue() / 100)

    def hien_thi(self):
        print(f"{self.ma:<5} {self.ten:<30} {self.don_gia:<10} "
              f"{self.so_luong:<6} {self.thue():<6} {self.thanh_tien():.2f}")

class SonTrongNha(SanPham):
    def thue(self):
        return 10

class SonNgoaiTroi(SanPham):
    def thue(self):
        return 8

class SonGiaDa(SanPham):
    def thue(self):
        return 11

class PhieuDonHang:
    def __init__(self, ma_don, ngay_dat, ma_khach, ten_khach):
        self.ma_don = ma_don
        self.ngay_dat = ngay_dat
        self.ma_khach = ma_khach
        self.ten_khach = ten_khach
        self.ds_san_pham = []

    def them_san_pham(self, sp: SanPham):
        self.ds_san_pham.append(sp)

    def tong_tien(self):
        return sum(sp.thanh_tien() for sp in self.ds_san_pham)

    def sua_ten_khach(self, ten_moi):
        self.ten_khach = ten_moi

    def san_pham_so_luong_lon_hon_20(self):
        return [sp for sp in self.ds_san_pham if sp.so_luong > 20]

    def sap_xep_theo_don_gia(self, tang=True):
        self.ds_san_pham.sort(key=lambda sp: sp.don_gia, reverse=not tang)

    def hien_thi(self):
        print("PHIẾU ĐƠN HÀNG")
        print(f"{'Mã đơn hàng':<12}: {self.ma_don}")
        print(f"{'Ngày đặt':<12}: {self.ngay_dat}")
        print(f"{'Mã khách':<12}: {self.ma_khach}")
        print(f"{'Tên khách':<12}: {self.ten_khach}")

        print("\nDanh sách sản phẩm:")
        print(f"{'Mã':<5} {'Tên hàng':<30} {'Đơn giá':<10} {'SL':<6} {'Thuế':<6} {'Thành tiền':<12}")
        for sp in self.ds_san_pham:
            sp.hien_thi()

        print(f"\n{'Tổng tiền':<12}: {self.tong_tien():.2f}")

def nhap_san_pham():
    print("\nChọn loại sản phẩm:")
    print("1. Sơn trong nhà")
    print("2. Sơn ngoài trời")
    print("3. Sơn giả đá")

    loai = input("Nhập lựa chọn (1-3): ")

    ma = input("Mã sản phẩm: ")
    ten = input("Tên sản phẩm: ")
    don_gia = float(input("Đơn giá: "))
    so_luong = int(input("Số lượng: "))

    if loai == "1":
        return SonTrongNha(ma, ten, don_gia, so_luong)
    elif loai == "2":
        return SonNgoaiTroi(ma, ten, don_gia, so_luong)
    elif loai == "3":
        return SonGiaDa(ma, ten, don_gia, so_luong)
    else:
        print("❌ Loại không hợp lệ, nhập lại!")
        return nhap_san_pham()

def ghi_file(phieu, ten_file):
    with open(ten_file, "w", encoding="utf-8") as f:
        f.write("PHIẾU ĐƠN HÀNG\n")
        f.write(f"Mã đơn hàng : {phieu.ma_don}\n")
        f.write(f"Ngày đặt    : {phieu.ngay_dat}\n")
        f.write(f"Mã khách    : {phieu.ma_khach}\n")
        f.write(f"Tên khách   : {phieu.ten_khach}\n\n")

        f.write("Danh sách sản phẩm:\n")
        f.write(f"{'Mã':<5} {'Tên hàng':<30} {'Đơn giá':<10} {'SL':<6} {'Thuế':<6} {'Thành tiền':<12}\n")

        for sp in phieu.ds_san_pham:
            dong = f"{sp.ma:<5} {sp.ten:<30} {sp.don_gia:<10} {sp.so_luong:<6} {sp.thue():<6} {sp.thanh_tien():.2f}\n"
            f.write(dong)

        f.write(f"\n{'Tổng tiền':<12}: {phieu.tong_tien():.2f}\n")

def main():
    phieu = PhieuDonHang("HD01", "12/01/2026", "KH01", "Nguyễn Việt Nam")

    n = int(input("Nhập số lượng sản phẩm: "))
    for i in range(n):
        print(f"\n--- Nhập sản phẩm thứ {i + 1} ---")
        sp = nhap_san_pham()
        phieu.them_san_pham(sp)

    print("\n=== DANH SÁCH BAN ĐẦU ===")
    phieu.hien_thi()

    phieu.sua_ten_khach("Nguyễn Thành Nam")
    print("\n=== DANH SÁCH SAU KHI SỬA TÊN ===")
    phieu.hien_thi()

    print("\nCó Sản phẩm có số lượng > 20:")
    ds = phieu.san_pham_so_luong_lon_hon_20()
    if ds:
        print(f"{'Mã':<5} {'Tên hàng':<30} {'Đơn giá':<10} {'SL':<6} {'Thuế':<6} {'Thành tiền':<12}")
        for sp in ds:
            sp.hien_thi()
    else:
        print("Không có sản phẩm nào")

    phieu.sap_xep_theo_don_gia(tang=True)
    print("\n=== DANH SÁCH SAU KHI SẮP XẾP THEO ĐƠN GIÁ ===")
    phieu.hien_thi()

    ten_file = "PhieuHang.txt"   
    ghi_file(phieu, ten_file)

    print("Đã ghi kết quả cuối vào file PhieuHang.txt")
if __name__ == "__main__":
    main()