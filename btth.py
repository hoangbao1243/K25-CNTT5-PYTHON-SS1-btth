import random

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")

year_of_birth = int(input("Nhập năm sinh: "))

phone_number = input("Nhập số điện thoại: ")
email = input("Nhập email: ")

symptom = input("Nhập triệu chứng ban đầu: ")

examination_fee = float(input("Nhập chi phí khám: "))

random_number = random.randint(100, 999)

patient_id = "BN" + str(year_of_birth) + str(random_number)

print("\n====================================")
print("THẺ BỆNH NHÂN")
print("====================================")

print("Mã BN :", patient_id)

print("Tên :", patient_name, type(patient_name))

print("Giới tính :", gender, type(gender))

print("Năm sinh :", year_of_birth, type(year_of_birth))

print("Điện thoại :", phone_number, type(phone_number))

print("Email :", email, type(email))

print("Triệu chứng :", symptom, type(symptom))

print("Chi phí :", examination_fee, "VND", type(examination_fee))

print("====================================")