from abc import ABC, abstractmethod
from datetime import datetime

class TacGia:
    def __init__(self, ten, quoc_tich):
        self.ten = ten
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"{self.ten} ({self.quoc_tich})"

class Sach(ABC):
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia: TacGia):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.nam_xuat_ban = nam_xuat_ban
        self.tac_gia = tac_gia   # 👉 HỢP THÀNH

    def get_tuoi_sach(self):
        return datetime.now().year - self.nam_xuat_ban

    @abstractmethod
    def loai_sach(self):
        pass

    def __str__(self):
        return (f"Mã: {self.ma_sach} | Tên: {self.ten_sach} | "
                f"Năm XB: {self.nam_xuat_ban} | Tuổi sách: {self.get_tuoi_sach()} | "
                f"Tác giả: {self.tac_gia} | Loại: {self.loai_sach()}")

    def __add__(self, other):
        return f"Tổng hợp: {self.ten_sach} & {other.ten_sach}"

class GiaoTrinh(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia, mon_hoc):
        super().__init__(ma_sach, ten_sach, nam_xuat_ban, tac_gia)
        self.mon_hoc = mon_hoc

    def loai_sach(self):
        return f"Giáo trình ({self.mon_hoc})"

class ThamKhao(Sach):
    def __init__(self, ma_sach, ten_sach, nam_xuat_ban, tac_gia, linh_vuc):
        super().__init__(ma_sach, ten_sach, nam_xuat_ban, tac_gia)
        self.linh_vuc = linh_vuc

    def loai_sach(self):
        return f"Tham khảo ({self.linh_vuc})"

def nhap_sach():
    loai = input("Nhập loại sách (1-Giáo trình, 2-Tham khảo): ")

    ma = input("Mã sách: ")
    ten = input("Tên sách: ")
    nam = int(input("Năm xuất bản: "))

    ten_tg = input("Tên tác giả: ")
    qt = input("Quốc tịch tác giả: ")
    tac_gia = TacGia(ten_tg, qt)

    if loai == "1":
        mon = input("Môn học: ")
        return GiaoTrinh(ma, ten, nam, tac_gia, mon)
    else:
        lv = input("Lĩnh vực: ")
        return ThamKhao(ma, ten, nam, tac_gia, lv)

def main():
    #  TẠO TÁC GIẢ
    tg1 = TacGia("Nguyễn Văn A", "Việt Nam")
    tg2 = TacGia("Trần Văn B", "Mỹ")

    #  TẠO SÁCH
    s1 = GiaoTrinh("GT01", "Lập trình Python", 2022, tg1, "CNTT")
    s2 = ThamKhao("TK01", "Trí tuệ nhân tạo", 2020, tg2, "AI")

    danh_sach = [s1, s2]

    print("DANH SÁCH SÁCH:")
    for s in danh_sach:
        print(s)

    print("\nKẾT QUẢ PHÉP CỘNG:")
    print(s1 + s2)
# nhập tay dl
    ds_sach = []
    n = int(input("Nhập số lượng sách: "))
    for i in range(n):
        print(f"\nNhập sách thứ {i+1}")
        ds_sach.append(nhap_sach())

    print("\n=== DANH SÁCH SÁCH ===")
    for s in ds_sach:
        print(s)

    if len(ds_sach) >= 2:
        print("\n=== KẾT QUẢ PHÉP CỘNG ===")
        print(ds_sach[0] + ds_sach[1])

if __name__ == "__main__":
    main()