class CauThu:
    def __init__(self, ho_ten, vi_tri, quoc_tich):
        self.ho_ten = ho_ten
        self.vi_tri = vi_tri
        self.quoc_tich = quoc_tich

    def __str__(self):
        return f"Họ tên: {self.ho_ten}, Vị trí: {self.vi_tri}, Quốc tịch: {self.quoc_tich}"

class DoiBong:
    def __init__(self, ten_doi, huan_luyen_vien):
        self.ten_doi = ten_doi
        self.huan_luyen_vien = huan_luyen_vien
        self.danh_sach_cau_thu = []

    def them_cau_thu(self, cau_thu):
        self.danh_sach_cau_thu.append(cau_thu)

    def __str__(self):
        return (
            f"Đội bóng: {self.ten_doi}\n"
            f"Huấn luyện viên: {self.huan_luyen_vien}\n"
            "Danh sách cầu thủ:\n"
            + "".join("  - " + str(ct) + "\n" for ct in self.danh_sach_cau_thu)
        )

class DoiTuyenQuocGia(DoiBong):
    def __init__(self, ten_doi, huan_luyen_vien, quoc_gia):
        super().__init__(ten_doi, huan_luyen_vien)
        self.quoc_gia = quoc_gia

    def __str__(self):
        return f"ĐỘI TUYỂN QUỐC GIA: {self.quoc_gia}\n" + super().__str__()

    # NẠP CHỒNG TOÁN TỬ +
    def __add__(self, doi_khac):
        doi_moi = DoiTuyenQuocGia(
            self.ten_doi + " + " + doi_khac.ten_doi,
            self.huan_luyen_vien,   # giữ HLV đội 1
            self.quoc_gia           # giữ quốc gia đội 1
        )
        doi_moi.danh_sach_cau_thu = (
            self.danh_sach_cau_thu + doi_khac.danh_sach_cau_thu
        )
        return doi_moi

def nhap_doi_tuyen():
    ten_doi = input("Nhập tên đội: ")
    hlv = input("Nhập huấn luyện viên: ")
    quoc_gia = input("Nhập quốc gia: ")

    doi = DoiTuyenQuocGia(ten_doi, hlv, quoc_gia)

    n = int(input("Nhập số lượng cầu thủ: "))
    for i in range(n):
        print(f"--- Cầu thủ {i+1} ---")
        ho_ten = input("Họ tên: ")
        vi_tri = input("Vị trí: ")
        quoc_tich = input("Quốc tịch: ")
        doi.them_cau_thu(CauThu(ho_ten, vi_tri, quoc_tich))

    return doi

def main():
    # ===== DỮ LIỆU CỐ ĐỊNH =====
    doi1 = DoiTuyenQuocGia("Đội A", "HLV A", "Việt Nam")
    doi1.them_cau_thu(CauThu("Nguyễn Văn A", "Tiền đạo", "Việt Nam"))
    doi1.them_cau_thu(CauThu("Trần Văn B", "Hậu vệ", "Việt Nam"))

    doi2 = DoiTuyenQuocGia("Đội B", "HLV B", "Việt Nam")
    doi2.them_cau_thu(CauThu("Lê Văn C", "Tiền vệ", "Việt Nam"))
    doi2.them_cau_thu(CauThu("Phạm Văn D", "Thủ môn", "Việt Nam"))

    print("=== ĐỘI 1 ===")
    print(doi1)

    print("=== ĐỘI 2 ===")
    print(doi2)

    doi_gop_1 = doi1 + doi2
    print("=== ĐỘI SAU KHI GHÉP ===")
    print(doi_gop_1)

    # ===== NHẬP BÀN PHÍM =====
    print("=== NHẬP ĐỘI TUYỂN THỨ NHẤT ===")
    doi3 = nhap_doi_tuyen()

    print("\n=== NHẬP ĐỘI TUYỂN THỨ HAI ===")
    doi4 = nhap_doi_tuyen()

    doi_gop_2 = doi3 + doi4
    print("=== ĐỘI SAU KHI GHÉP ===")
    print(doi_gop_2)

if __name__ == "__main__":
    main()