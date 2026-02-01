class SanPham:
    def __init__(self, ma_sp, ten_sp, gia_ban):
        self.ma_sp = ma_sp
        self.ten_sp = ten_sp
        self.gia_ban = gia_ban

    def __str__(self):
        return f"{self.ma_sp:<5} {self.ten_sp:<25} {self.gia_ban:>10,.0f}"

class DonHang:
    def __init__(self, ma_don, ngay_lap):
        self.ma_don = ma_don
        self.ngay_lap = ngay_lap
        self.ds_san_pham = []

    def them_san_pham(self, sp: SanPham):
        self.ds_san_pham.append(sp)

    def tinh_tong_tien(self):
        return sum(sp.gia_ban for sp in self.ds_san_pham)

    def __str__(self):
        return (
            f"ĐƠN HÀNG: {self.ma_don}\n"
            f"NGÀY LẬP: {self.ngay_lap}\n\n"
            f"{'Mã':<5} {'Tên sản phẩm':<25} {'Giá':>10}\n"
            f"{'-'*45}\n"
            + "\n".join(
                f"{sp.ma_sp:<5} {sp.ten_sp:<25} {sp.gia_ban:>10,.0f}"
                for sp in self.ds_san_pham
            )
            + f"\n{'-'*45}\n"
            f"{'Tổng tiền':<30} {self.tinh_tong_tien():>10,.0f}\n"
        )

    # NẠP CHỒNG TOÁN TỬ +
    def __add__(self, other):
        don_moi = DonHang(
            self.ma_don + "_" + other.ma_don,
            self.ngay_lap
        )
        don_moi.ds_san_pham = self.ds_san_pham + other.ds_san_pham
        return don_moi

class DonHangOnline(DonHang):# kế thừa
    def __init__(self, ma_don, ngay_lap, dia_chi, phi_van_chuyen):
        super().__init__(ma_don, ngay_lap)
        self.dia_chi = dia_chi
        self.phi_van_chuyen = phi_van_chuyen

    # ĐA HÌNH (ghi đè)
    def tinh_tong_tien(self):
        return super().tinh_tong_tien() + self.phi_van_chuyen

    def __str__(self):
        kq = super().__str__()
        kq += f"Địa chỉ giao: {self.dia_chi}\n"
        kq += f"Phí vận chuyển: {self.phi_van_chuyen:,.0f}\n"
        kq += f"Tổng thanh toán: {self.tinh_tong_tien():,.0f}\n"
        return kq

def main():
    # Đơn hàng online 1
    dh1 = DonHangOnline("DH01", "28/05/2025", "Hà Nội", 30000)
    dh1.them_san_pham(SanPham("SP01", "Chuột máy tính", 150000))
    dh1.them_san_pham(SanPham("SP02", "Bàn phím", 250000))

    # Đơn hàng online 2
    dh2 = DonHangOnline("DH02", "28/05/2025", "TP.HCM", 40000)
    dh2.them_san_pham(SanPham("SP03", "Tai nghe", 200000))
    dh2.them_san_pham(SanPham("SP04", "Webcam", 500000))

    print("=== ĐƠN HÀNG ONLINE 1 ===")
    print(dh1)

    print("=== ĐƠN HÀNG ONLINE 2 ===")
    print(dh2)
    # Gộp 2 đơn hàng
    dh_gop = dh1 + dh2
    print("=== ĐƠN HÀNG GỘP ===")
    print(dh_gop)

if __name__ == "__main__":
    main()