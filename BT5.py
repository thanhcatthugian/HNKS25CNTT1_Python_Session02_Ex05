patient_name = str(input("Họ và tên bệnh nhân: "))
age = int(input("Tuổi: "))
spo2_level = float(input("Nồng độ oxy trong máu - SpO2: "))
heart_rate = int(input("Nhịp tim - Nhịp/phút: "))
cardhas_insurance = str(input("Có thẻ Bảo hiểm Y tế không?(Vui lòng chỉ gõ 'yes' hoặc 'no'): "))

if spo2_level < 90 or heart_rate > 120:
    alert = "Báo động ĐỎ (Cấp cứu khẩn)"
elif spo2_level > 90 and spo2_level < 95 or heart_rate > 100 and heart_rate < 120:
    alert = "Báo động VÀNG (Theo dõi sát)"
else:
    alert = "XANH (Khám thường)"

if age<6 or age >=80:
    announcement = "Miễn phí (0 VNĐ)"
elif cardhas_insurance =="yes":
    announcement = "Giảm 50% (250,000 VNĐ)"
else:
    announcement = "Thu 100% (500,000 VNĐ)"


print("Phiếu Khám Bệnh Điện Tử")
print(f"Tên: {patient_name}")
print(alert)
print(announcement)

print("\nLog hệ thống")
print(f"Tên: {patient_name}",type(patient_name))
print(f"Tuổi: {age}",type(age))
print(f"Nồng độ oxy trong máu - SpO2: {spo2_level}",type(spo2_level))
print(f"Nhịp tim - Nhịp/phút: {heart_rate}",type(heart_rate))
print(f"Có thẻ Bảo hiểm Y tế không?(Vui lòng chỉ gõ 'yes' hoặc 'no'): {cardhas_insurance}",type(cardhas_insurance))
print(alert,type(alert))
print(announcement,type(announcement))
