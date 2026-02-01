class Nguoi:
    def __init__(self, ho_ten, tuoi, quoc_tich):
        self.ho_ten = ho_ten
        self.tuoi = tuoi
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"Họ tên: {self.ho_ten}, Tuổi: {self.tuoi}, Quốc tịch: {self.quoc_tich}"

class CauLacBo:
    def __init__(self, ma_clb, ten_clb, hlv, nam_thanh_lap):
        self.ma_clb = ma_clb
        self.ten_clb = ten_clb
        self.hlv = hlv
        self.nam_thanh_lap = nam_thanh_lap
        self.ds_cau_thu = []

    def them_cau_thu(self, cau_thu):
        self.ds_cau_thu.append(cau_thu)

    def hien_thi_ds_cau_thu(self):
        print(f"\nDanh sách cầu thủ CLB {self.ten_clb}:")
        for ct in self.ds_cau_thu:
            print(ct)

    def sua_so_ao_ronaldo(self):
        for ct in self.ds_cau_thu:
            if ct.ho_ten == "Cristiano Ronaldo":
                ct.so_ao = 7

    def dem_cau_thu_tuoi_duoi_20(self):
        dem = 0
        for ct in self.ds_cau_thu:
            if ct.tuoi < 20:
                dem += 1
        return dem

    def sap_xep_theo_so_ao(self):
        self.ds_cau_thu.sort(key=lambda ct: ct.so_ao)

class CauThu(Nguoi):
    def __init__(self, ho_ten, tuoi, quoc_tich, ma_ct, vi_tri, so_ao, cau_lac_bo):
        super().__init__(ho_ten, tuoi, quoc_tich)
        self.ma_ct = ma_ct
        self.vi_tri = vi_tri
        self.so_ao = so_ao
        self.cau_lac_bo = cau_lac_bo

    def __str__(self):
        return (f"{self.ma_ct} | {self.ho_ten} | Tuổi: {self.tuoi} | "
                f"QT: {self.quoc_tich} | Vị trí: {self.vi_tri} | "
                f"Số áo: {self.so_ao} | CLB: {self.cau_lac_bo.ten_clb}")

def main():
    # Tạo câu lạc bộ
    clb = CauLacBo("CLB01", "Real Madrid", "Ancelotti", 1902)

    # Tạo danh sách cầu thủ (n > 3)
    ct1 = CauThu("Cristiano Ronaldo", 39, "Bồ Đào Nha", "CT01", "Tiền đạo", 9, clb)
    ct2 = CauThu("Luka Modric", 38, "Croatia", "CT02", "Tiền vệ", 10, clb)
    ct3 = CauThu("Vinicius Junior", 19, "Brazil", "CT03", "Tiền đạo", 20, clb)
    ct4 = CauThu("Camavinga", 18, "Pháp", "CT04", "Tiền vệ", 25, clb)

    # Thêm cầu thủ vào CLB
    clb.them_cau_thu(ct1)
    clb.them_cau_thu(ct2)
    clb.them_cau_thu(ct3)
    clb.them_cau_thu(ct4)

    # In danh sách cầu thủ
    clb.hien_thi_ds_cau_thu()

    # Sửa số áo Ronaldo thành 7
    clb.sua_so_ao_ronaldo()

    # Đếm cầu thủ tuổi < 20
    print("\nSố cầu thủ có tuổi < 20:", clb.dem_cau_thu_tuoi_duoi_20())

    # Sắp xếp theo số áo tăng dần
    clb.sap_xep_theo_so_ao()
    print("\nDanh sách sau khi sắp xếp theo số áo:")
    clb.hien_thi_ds_cau_thu()

    # nhập tay 
    print("=== NHẬP THÔNG TIN CÂU LẠC BỘ ===")
    ma_clb = input("Mã CLB: ")
    ten_clb = input("Tên CLB: ")
    hlv = input("Huấn luyện viên: ")
    nam = int(input("Năm thành lập: "))

    clb = CauLacBo(ma_clb, ten_clb, hlv, nam)

    n = int(input("\nNhập số cầu thủ (n > 3): "))
    while n <= 3:
        n = int(input("Nhập lại n > 3: "))

    for i in range(n):
        print(f"\n--- Nhập cầu thủ {i+1} ---")
        ma_ct = input("Mã cầu thủ: ")
        ho_ten = input("Họ tên: ")
        tuoi = int(input("Tuổi: "))
        quoc_tich = input("Quốc tịch: ")
        vi_tri = input("Vị trí: ")
        so_ao = int(input("Số áo: "))

        ct = CauThu(ho_ten, tuoi, quoc_tich, ma_ct, vi_tri, so_ao, clb)
        clb.them_cau_thu(ct)

if __name__ == "__main__":
    main()