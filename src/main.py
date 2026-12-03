import csv
from pathlib import Path


# Xac dinh duong dan thu muc du an
THU_MUC_DU_AN = Path(__file__).resolve().parent.parent
FILE_DU_LIEU = THU_MUC_DU_AN / "data" / "sinhvien.csv"
FILE_BAO_CAO = THU_MUC_DU_AN / "result" / "baocao.txt"


# Ham doc va kiem tra du lieu sinh vien
def doc_du_lieu(duong_dan):
    danh_sach = []

    if not Path(duong_dan).is_file():
        raise FileNotFoundError("Khong tim thay file du lieu sinhvien.csv!")

    with open(duong_dan, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        cot_bat_buoc = {
            "ma_sv", "ho_ten", "diem_python", "diem_cSDL"
        }

        if not cot_bat_buoc.issubset(set(reader.fieldnames or [])):
            raise ValueError("File CSV khong dung cau truc cot!")

        for so_dong, dong in enumerate(reader, start=2):
            try:
                ma_sv = dong["ma_sv"].strip()
                ho_ten = dong["ho_ten"].strip()
                diem_python = float(dong["diem_python"])
                diem_cSDL = float(dong["diem_cSDL"])

                if not ma_sv or not ho_ten:
                    raise ValueError("Ma sinh vien hoac ho ten bi trong")

                if not (0 <= diem_python <= 10):
                    raise ValueError("Diem Python phai tu 0 den 10")

                if not (0 <= diem_cSDL <= 10):
                    raise ValueError("Diem CSDL phai tu 0 den 10")

                sinh_vien = {
                    "ma_sv": ma_sv,
                    "ho_ten": ho_ten,
                    "diem_python": diem_python,
                    "diem_cSDL": diem_cSDL
                }

                sinh_vien["diem_trung_binh"] = tinh_diem_trung_binh(
                    diem_python, diem_cSDL
                )

                sinh_vien["xep_loai"] = xep_loai(
                    sinh_vien["diem_trung_binh"]
                )

                danh_sach.append(sinh_vien)

            except (ValueError, TypeError) as loi:
                raise ValueError(
                    f"Du lieu khong hop le tai dong {so_dong}: {loi}"
                )

    if not danh_sach:
        raise ValueError("File CSV khong co du lieu sinh vien!")

    return danh_sach


# Ham tinh diem trung binh
def tinh_diem_trung_binh(diem_python, diem_cSDL):
    return (diem_python + diem_cSDL) / 2


# Ham xep loai sinh vien
def xep_loai(diem_trung_binh):
    if diem_trung_binh >= 8.0:
        return "Gioi"
    elif diem_trung_binh >= 6.5:
        return "Kha"
    elif diem_trung_binh >= 5.0:
        return "Trung binh"
    else:
        return "Yeu"


# Ham tao noi dung bao cao
def tao_bao_cao(danh_sach):
    sinh_vien_cao_nhat = max(
        danh_sach,
        key=lambda sv: sv["diem_trung_binh"]
    )

    noi_dung = [
        "===== BAO CAO KET QUA HOC TAP =====",
        f"Tong so sinh vien: {len(danh_sach)}",
        f"Diem trung binh cao nhat: {sinh_vien_cao_nhat['diem_trung_binh']:.2f}",
        (
            "Sinh vien dat ket qua cao nhat: "
            f"{sinh_vien_cao_nhat['ma_sv']} - "
            f"{sinh_vien_cao_nhat['ho_ten']}"
        )
    ]

    return "\n".join(noi_dung)


# Ham chinh cua chuong trinh
def main():
    try:
        danh_sach = doc_du_lieu(FILE_DU_LIEU)

        print("\n========== QUAN LY DIEM SINH VIEN ==========")
        print(
            f"{'Ma SV':<10}"
            f"{'Ho ten':<18}"
            f"{'Python':<10}"
            f"{'CSDL':<10}"
            f"{'Diem TB':<10}"
            f"{'Xep loai':<15}"
        )

        for sv in danh_sach:
            print(
                f"{sv['ma_sv']:<10}"
                f"{sv['ho_ten']:<18}"
                f"{sv['diem_python']:<10.1f}"
                f"{sv['diem_cSDL']:<10.1f}"
                f"{sv['diem_trung_binh']:<10.2f}"
                f"{sv['xep_loai']:<15}"
            )

        sinh_vien_cao_nhat = max(
            danh_sach,
            key=lambda sv: sv["diem_trung_binh"]
        )

        print("\n===== SINH VIEN CO DIEM CAO NHAT =====")
        print(
            f"{sinh_vien_cao_nhat['ma_sv']} - "
            f"{sinh_vien_cao_nhat['ho_ten']} - "
            f"Diem TB: {sinh_vien_cao_nhat['diem_trung_binh']:.2f}"
        )

        # Luu bao cao vao thu muc result
        FILE_BAO_CAO.parent.mkdir(parents=True, exist_ok=True)

        with open(FILE_BAO_CAO, "w", encoding="utf-8") as file:
            file.write(tao_bao_cao(danh_sach))

        print(f"\nDa luu bao cao tai: {FILE_BAO_CAO}")

    except (FileNotFoundError, ValueError) as loi:
        print(f"Loi: {loi}")


if __name__ == "__main__":
    main()
