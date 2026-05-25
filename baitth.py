du_lieu_goc = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    lua_chon = input("Nhập lựa chọn của bạn (1-4): ")

    if lua_chon == "1":
        print(du_lieu_goc)

    elif lua_chon == "2":
        du_lieu = du_lieu_goc.split(";")

        ho_ten = du_lieu[0].strip().title()
        nam_sinh = du_lieu[1].strip()

        tuoi = 2026 - int(nam_sinh)

        print("\nHọ tên:", ho_ten)
        print("Năm sinh:", nam_sinh)
        print("Tuổi:", tuoi)

    elif lua_chon == "3":
        du_lieu = du_lieu_goc.split(";")

        ho_ten = du_lieu[0].strip().title()
        nam_sinh = du_lieu[1].strip()

        tach_ten = ho_ten.split()

        ho = tach_ten[0]
        ten = tach_ten[-1]

        if len(tach_ten) > 2:
            ten_dem = tach_ten[1]
            email = ho[0].lower() + ten_dem[0].lower() + ten.lower() + "@company.com"
        else:
            email = ho[0].lower() + ten.lower() + "@company.com"

        ma_id = ten.upper() + nam_sinh[-2:]

        print("\n==============================")
        print(f"{'THẺ THÀNH VIÊN':^30}")
        print("==============================")
        print(f"Họ tên : {ho_ten}")
        print(f"Email  : {email}")
        print(f"Mã ID  : {ma_id}")
        print("==============================")

    elif lua_chon == "4":
        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")