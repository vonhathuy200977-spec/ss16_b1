# Danh sách chẩn đoán hiện tại của bệnh nhân Nguyễn Văn A
patient_diagnoses = ["Sốt Xuất Huyết"]
# Hàm chuẩn hóa tên bệnh và thêm vào hồ sơ
def add_diagnosis(raw_diagnosis, current_list):
    # Cố gắng chuẩn hóa tên bệnh
    new_diagnosis = raw_diagnosis.strip().title()
    # Thêm chẩn đoán vào danh sách bệnh án
    current_list.append(new_diagnosis)
    return current_list

# Bác sĩ nhập thêm một chẩn đoán mới bị lỗi định dạng
new_diagnosis = "  viEm phE QUan  "

# Gọi hàm để xử lý và cập nhật hồ sơ
updated_diagnoses = add_diagnosis(new_diagnosis, patient_diagnoses)
print("Hồ sơ bệnh án (Các chẩn đoán):", updated_diagnoses)

# hai dòng lệnh raw_diagnosis.strip() và raw_diagnosis.title() 
# trong hàm không hề làm thay đổi giá trị của biến raw_diagnosis vì string không thể bị gán lại hay thay đổi
# nên phải tạo biến hứng
# Để khắc phục lỗi "vỡ vụn" chữ cái và đưa nguyên vẹn một chuỗi (ví dụ: "Viem Phe Quan") vào danh sách, 
# ta cần thay thế extend() bằng phương thức append