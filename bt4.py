"""
HỆ THỐNG QUẢN LÝ HỒ SƠ BỆNH ÁN - RIKKEI HOSPITAL
"""

import datetime

# Dữ liệu ban đầu
patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


# ====================== HELPER FUNCTIONS ======================

def find_patient_index(records: list, patient_id: str) -> int:
    """Tìm index của bệnh nhân theo mã BN, trả về -1 nếu không tìm thấy"""
    pid = patient_id.strip().upper()
    if not pid:
        return -1
    for i, record in enumerate(records):
        if record.startswith(pid + "-"):
            return i
    return -1


def normalize_name(name: str) -> str:
    """Chuẩn hóa tên bệnh nhân: thay - thành khoảng trắng + Title case"""
    cleaned = name.strip().replace("-", " ")
    return " ".join(word.capitalize() for word in cleaned.split())


def normalize_diagnosis(diagnosis: str) -> str:
    """Chuẩn hóa chẩn đoán: thay - thành khoảng trắng + Capitalize"""
    cleaned = diagnosis.strip().replace("-", " ")
    return cleaned.capitalize()


def is_valid_year(year_str: str) -> bool:
    """Kiểm tra năm sinh hợp lệ"""
    if not year_str.isdigit():
        return False
    year = int(year_str)
    current_year = datetime.datetime.now().year
    return 1900 <= year <= current_year


# ====================== CHỨC NĂNG ======================

def display_records(records: list):
    """Chức năng 1: Xem danh sách hồ sơ bệnh án"""
    print("\n--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    
    for i, record in enumerate(records, 1):
        parts = record.split("-")
        if len(parts) == 4:
            print(f"{i}. [{parts[0]}] {parts[1]:20} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
    print("--------------------------------------------------------------------------")


def add_patient(records: list):
    """Chức năng 2: Thêm hồ sơ bệnh nhân mới"""
    print("\n--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")
    
    ma_bn = input("Nhập mã bệnh nhân: ").strip().upper()
    if not ma_bn:
        print("Mã bệnh nhân không được để trống!")
        return
    if find_patient_index(records, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    
    ten_bn = input("Nhập tên bệnh nhân: ").strip()
    if not ten_bn:
        print("Tên bệnh nhân không được để trống!")
        return
    ten_bn = normalize_name(ten_bn)
    
    while True:
        nam_sinh = input("Nhập năm sinh: ").strip()
        if is_valid_year(nam_sinh):
            break
        print("Năm sinh không hợp lệ, vui lòng nhập lại!")
    
    chan_doan = input("Nhập chẩn đoán: ").strip()
    if not chan_doan:
        print("Chẩn đoán không được để trống!")
        return
    chan_doan = normalize_diagnosis(chan_doan)
    
    # Ghép thành chuỗi và thêm vào danh sách
    new_record = f"{ma_bn}-{ten_bn}-{nam_sinh}-{chan_doan}"
    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")


def update_diagnosis(records: list):
    """Chức năng 3: Cập nhật chẩn đoán theo mã BN"""
    print("\n--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")
    
    ma_bn = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    if not ma_bn:
        print("Mã bệnh nhân không được để trống!")
        return
    
    index = find_patient_index(records, ma_bn)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma_bn}!")
        return
    
    # Lấy thông tin hiện tại
    parts = records[index].split("-")
    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")
    
    chan_doan_moi = input("Nhập chẩn đoán mới: ").strip()
    if not chan_doan_moi:
        print("Chẩn đoán không được để trống!")
        return
    
    chan_doan_moi = normalize_diagnosis(chan_doan_moi)
    
    # Cập nhật chuỗi mới
    parts[3] = chan_doan_moi
    records[index] = "-".join(parts)
    print("Cập nhật chẩn đoán thành công!")


def generate_age_report(records: list):
    """Chức năng 4: Báo cáo phân loại theo độ tuổi"""
    print("\n--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
        return
    
    current_year = datetime.datetime.now().year
    tre_em = 0
    truong_thanh = 0
    cao_tuoi = 0
    
    for record in records:
        parts = record.split("-")
        if len(parts) == 4 and parts[2].isdigit():
            age = current_year - int(parts[2])
            if age < 16:
                tre_em += 1
            elif age <= 60:
                truong_thanh += 1
            else:
                cao_tuoi += 1
    
    print(f"Trẻ em: {tre_em} bệnh nhân")
    print(f"Trưởng thành: {truong_thanh} bệnh nhân")
    print(f"Người cao tuổi: {cao_tuoi} bệnh nhân")
    print("--------------------------------------")


# ====================== MENU CHÍNH ======================
def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
        print("1. Xem danh sách hồ sơ bệnh án")
        print("2. Thêm hồ sơ bệnh nhân mới")
        print("3. Cập nhật chẩn đoán theo Mã BN")
        print("4. Báo cáo phân loại theo độ tuổi")
        print("5. Thoát chương trình")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        match choice:
            case "1":
                display_records(patient_records)
            case "2":
                add_patient(patient_records)
            case "3":
                update_diagnosis(patient_records)
            case "4":
                generate_age_report(patient_records)
            case "5":
                print("\nCảm ơn bác sĩ đã sử dụng hệ thống!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1-5.")


if __name__ == "__main__":
    main()