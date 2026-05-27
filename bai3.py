name_us = input("Nhập tên bệnh nhân")
age = int(input('Nhập tuổi bệnh nhân'))

if((age >= 80 and age < 150) or (age > 0 and age <= 6)):
    print('bệnh nhân', name_us, 'được ưu tiên')
else:
    print('bệnh nhân', name_us, 'không ưu tiên')
