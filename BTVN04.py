patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]

from datetime import datetime

def find_patient_index(records, patient_id):
    pid = patient_id.strip().upper()
    for i, rec in enumerate(records):
        if rec.startswith(pid):
            return i
    return -1

def display_records(records):
    if not records:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        print("--- DANH SÁCH BỆNH NHÂN --------------------------------------------------")

        for i, rec in enumerate(records, start=1):
            parts = rec.split("-")
            print(f"{i}. [{parts[0]}] {parts[1]:15} | Năm sinh: {parts[2]} | Chẩn đoán: {parts[3]}")
        print("--------------------------------------------------------------------------")

def add_patient(records):
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    pid = input("Nhập mã bệnh nhân: ").strip().upper()
    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    
    if find_patient_index(records, pid) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return
    
    name = input("Nhập tên bệnh nhân: ").strip().title().replace("-", " ")
    if not name:
        print("Tên bệnh nhân không được để trống!")
        return
    
    while True:
        year = input("Nhập năm sinh: ").strip()
        if not year.isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue

        year_int = int(year)
        current_year = datetime.now().year
        if year_int < 1900 or year_int > current_year:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        break

    diagnosis = input("Nhập chẩn đoán: ").strip().capitalize().replace("-", " ")
    if not diagnosis:
        print("Chẩn đoán không được để trống!")
        return
    
    record = f"{pid}-{name}-{year}-{diagnosis}"
    records.append(record)

    print("Thêm hồ sơ bệnh nhân thành công!")

def update_diagnosis(records):
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    pid = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if not pid:
        print("Mã bệnh nhân không được để trống!")
        return
    
    index = find_patient_index(records, pid)
    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {pid}!")
        return
    
    parts = records[index].split("-")

    print(f"Tìm thấy bệnh nhân: {parts[1]}")
    print(f"Chẩn đoán hiện tại: {parts[3]}")

    new_diag = input("Nhập chẩn đoán mới: ").strip().capitalize().replace("-", " ")

    if not new_diag:
        print("Chẩn đoán bệnh không được để trống!")
        return
    parts[3] = new_diag
    records[index] = "-".join(parts)

    print("Cập nhật chẩn đoán thành công!")

def generate_age_report(records):
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    current_year = datetime.now().year
    child = adult = elder = 0

    for rec in records:
        parts = rec.split("-")
        year = int(parts[2])
        age = current_year - year
        if age < 16:
            child += 1
        elif age <= 60:
            adult += 1
        else:
            elder += 1

    print(f"Trẻ em: {child} bệnh nhân")
    print(f"Trưởng thành: {adult} bệnh nhân")
    print(f"Người cao tuổi: {elder} bệnh nhân")
    print("--------------------------------------")

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH ÁN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("==================================================")
    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        display_records(patient_records)
    elif choice == "2":
        add_patient(patient_records)
    elif choice == "3":
        update_diagnosis(patient_records)
    elif choice == "4":
        generate_age_report(patient_records)
    elif choice == "5":
        print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")