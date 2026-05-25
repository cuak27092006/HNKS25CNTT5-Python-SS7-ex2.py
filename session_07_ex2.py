# 1 lỗi
# Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name
# Trong Python, chuỗi (string) là kiểu dữ liệu bất biến (immutable).
# 2 code đã sửa
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)