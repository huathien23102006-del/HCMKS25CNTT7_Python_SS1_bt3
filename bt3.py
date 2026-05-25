# Bệnh nhân: [Họ tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa/Phòng khám]
# phân tích:
# kiểu dữ liệu vào của cả 3 là kiểu dữ liệu str 
# định dạng đầu ra sẽ là chuỗi họ tên, chuỗi mã bênh án, chỗ khoa/ phòng khám để chuyển tới
# mô tả: tạo các biến sử dụng input và kiểu dữ liệu là str
# b1: tạo 3 biến nhập họ tên, mã bệnh án, khoa/phòng khám
# b2: dùng print để in ra theo kiểu họ tên - mã bênh án - phòng khám/ khoa chuyển tới

name_patients = input("Nhập họ tên bệnh nhân: ")
medical_recordId = input("Nhập mã bệnh án: ")
move_to = input("Nhập tên khoa chuyển tới: ")

print("Bệnh nhân: ",name_patients," - ","Mã BA: ",medical_recordId," - ","Chuyển tới: ",move_to)