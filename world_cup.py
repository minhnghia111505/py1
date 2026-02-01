from abc import ABC, abstractmethod

class DoiBong(ABC):
    def __init__(self, ma, quoc_gia, lien_doan, so_lan_tham_du):
        self.ma = ma
        self.quoc_gia = quoc_gia
        self.lien_doan = lien_doan
        self.so_lan_tham_du = so_lan_tham_du

    @abstractmethod
    def thanh_tich_tot_nhat(self):
        pass

    def hien_thi(self):
        print(f"{self.ma:<5} {self.quoc_gia:<10} {self.lien_doan:<10} "
              f"{self.so_lan_tham_du:<10} {self.thanh_tich_tot_nhat():<15}")

class DoiVoDich(DoiBong):
    def thanh_tich_tot_nhat(self):
        return "Vô địch"

class DoiThuong(DoiBong):
    def __init__(self, ma, quoc_gia, lien_doan, so_lan_tham_du, thanh_tich):
        super().__init__(ma, quoc_gia, lien_doan, so_lan_tham_du)
        self.thanh_tich = thanh_tich

    def thanh_tich_tot_nhat(self):
        return self.thanh_tich

class BangDau:
    def __init__(self, ten_giai, bang, ngay_khai_mac, chu_nha):
        self.ten_giai = ten_giai
        self.bang = bang
        self.ngay_khai_mac = ngay_khai_mac
        self.chu_nha = chu_nha
        self.ds_doi = []

    def them_doi(self, doi: DoiBong):
        self.ds_doi.append(doi)

    def sua_chu_nha(self, chu_nha_moi):
        self.chu_nha = chu_nha_moi

    def doi_tung_vo_dich(self):
        return [d for d in self.ds_doi if d.thanh_tich_tot_nhat() == "Vô địch"]

    def sap_xep_giam_theo_tham_du(self):
        self.ds_doi.sort(key=lambda d: d.so_lan_tham_du, reverse=True)

    def hien_thi(self):
        print("VÒNG CHUNG KẾT WORLD CUP 2022")
        print(f"BẢNG {self.bang}")
        print(f"Giải đấu     : {self.ten_giai}")
        print(f"Ngày khai mạc: {self.ngay_khai_mac}")
        print(f"Chủ nhà      : {self.chu_nha}\n")

        print(f"{'Mã':<5} {'Quốc gia':<10} {'Liên đoàn':<10} "
              f"{'Số lần':<10} {'Thành tích':<15}")
        for d in self.ds_doi:
            d.hien_thi()

    def ghi_file(self, ten_file):
        with open(ten_file, "w", encoding="utf-8") as f:
            f.write("VÒNG CHUNG KẾT WORLD CUP 2022\n")
            f.write(f"Bảng         : {self.bang}\n")
            f.write(f"Giải đấu     : {self.ten_giai}\n")
            f.write(f"Ngày khai mạc: {self.ngay_khai_mac}\n")
            f.write(f"Chủ nhà      : {self.chu_nha}\n\n")

            f.write(f"{'Mã':<5} {'Quốc gia':<10} {'Liên đoàn':<10} "
                    f"{'Số lần':<10} {'Thành tích':<15}\n")

            for d in self.ds_doi:
                f.write(
                    f"{d.ma:<5} {d.quoc_gia:<10} {d.lien_doan:<10} "
                    f"{d.so_lan_tham_du:<10} {d.thanh_tich_tot_nhat():<15}\n"
                )

def nhap_doi_bong():
    print("\nNhập thông tin đội bóng:")
    ma = input("Mã đội: ")
    quoc_gia = input("Quốc gia: ")
    lien_doan = input("Liên đoàn: ")
    so_lan = int(input("Số lần tham dự World Cup: "))

    da_vo_dich = input("Đội đã từng vô địch? (y/n): ").lower()

    if da_vo_dich == 'y':
        return DoiVoDich(ma, quoc_gia, lien_doan, so_lan)
    else:
        thanh_tich = input("Thành tích tốt nhất: ")
        return DoiThuong(ma, quoc_gia, lien_doan, so_lan, thanh_tich)
    
def main():
    bangB = BangDau("FIFA World Cup 2022", "B", "20/11/2022", "Pháp")

    bangB.them_doi(DoiVoDich("ENG", "Anh", "UEFA", 16))
    bangB.them_doi(DoiThuong("IRN", "Iran", "AFC", 6, "Vòng bảng"))
    bangB.them_doi(DoiThuong("USA", "Mỹ", "CONCACAF", 11, "Hạng ba"))
    bangB.them_doi(DoiThuong("WAL", "Wales", "UEFA", 2, "Tứ kết"))

    bangB.sua_chu_nha("Qatar")

    print("\n=== DANH SÁCH BẢNG B ===")
    bangB.hien_thi()

    print("\nĐội từng vô địch:")
    for d in bangB.doi_tung_vo_dich():
        d.hien_thi()

    bangB.sap_xep_giam_theo_tham_du()
    bangB.ghi_file("BANGB.TXT")
# nhap tay
    print("NHẬP THÔNG TIN BẢNG ĐẤU")
    ten_giai = input("Tên giải đấu: ")
    bang = input("Bảng đấu: ")
    ngay_khai_mac = input("Ngày khai mạc: ")
    chu_nha = input("Chủ nhà: ")

    bangDau = BangDau(ten_giai, bang, ngay_khai_mac, chu_nha)

    n = int(input("\nNhập số đội bóng: "))
    for i in range(n):
        print(f"\n--- Đội bóng thứ {i+1} ---")
        doi = nhap_doi_bong()
        bangDau.them_doi(doi)

    print("\n=== DANH SÁCH BAN ĐẦU ===")
    bangDau.hien_thi()
    # Sắp xếp giảm dần theo số lần tham dự
    bangDau.sap_xep_giam_theo_tham_du()

    print("\n=== SAU KHI SẮP XẾP THEO SỐ LẦN THAM DỰ (GIẢM DẦN) ===")
    bangDau.hien_thi()

    # Ghi file
    bangDau.ghi_file("BANG.TXT")
    print("\n✔ Đã ghi dữ liệu vào file BANG.TXT")
if __name__ == "__main__":
    main()