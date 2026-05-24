print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Nhập tuổi: '))
sympton = input('Nhập triệu chứng bệnh: ')

print('--- PHIẾU KHÁM BỆNH ---')
print('Họ tên bệnh nhân: ', name_patient)
print('Tuổi: ', age)
print('Triệu chứng: ', sympton)

"""
Chương trình không gây crash nhưng dữ liệu in ra sai là vì mã nguồn mẫu đặt sai vị trí tên biến,
phải đặt biến name_patient ở dòng print tên bệnh nhân
age ở dòng print tuổi
symptom ở dòng print triệu chứng
"""