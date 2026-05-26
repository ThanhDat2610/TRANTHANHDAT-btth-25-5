import datetime
current_date = datetime.date.today().year

raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print('=== HỆ THỐNG XỬ LÝ THÀNH VIÊN ===')
    print('1. Hiển thị chuỗi dữ liệu gốc ')
    print('2. Chuẩn hóa Họ tên và tính Tuổi')
    print('3. Tạo Mã ID và Email tự động')
    print('4. Thoát chương trình')
    print('='* 33)
    
    choice = input('Nhập lựa chọn của bạn (1-4): ')
    if choice == '1':
        print(f'Chuỗi dữ liệu gốc hiện tại:\n{raw_input}')
    elif choice =='2': # chuẩn hóa dữ liệu
        data = raw_input.split(';')
        name = data[0].strip().title()
        birth_year = int(data[1].strip())

        age = current_date - birth_year

        print('[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]: ')
        print('- Họ và tên: ', name)
        print(f'- Tuổi hiện tại: {age} tuổi')
    elif choice =='3':
        data = raw_input.split(';')
        name = data[0].strip().title()
        birth_year = data[1].strip()

        name_parts = name.split()

        ho = name_parts[0]
        ten_dem = name_parts[1]
        ten_chinh = name_parts[2]

        name_id = ten_chinh.upper()+birth_year[-2:]
        email = (f'{ho[0]}{ten_dem[0]}{ten_chinh}@company.com').lower()
        print('='* 33)
        print('   THẺ THÀNH VIÊN MỚI   ')
        print('='*33)
        print('Họ và tên: ',name)
        print('Mã id: ',name_id)
        print('Email: ',email)
    elif choice == '4':
        print("Chương trình đã dừng!")
        break
    else:
        print('Lựa chọn không hợp lệ, vui lòng chọn lại!')
    
    
         

       



