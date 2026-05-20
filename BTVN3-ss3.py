# [BÁO CÁO GIẢI PHÁP KỸ THUẬT]:
# - Sử dụng 'for in range(1, 4)' để quản lý chính xác số lượt 3 nhân viên.
# - Ứng dụng '.strip()' để giải quyết triệt để bẫy khoảng trắng/dữ liệu rác.
# - Sử dụng mô hình cấu trúc 'if - else' toàn vẹn để phân luồng in phiếu an toàn.

for turn in range(1, 4):
    print(f"\n>>> [LƯỢT NHẬP LIỆU {turn}/3] <<<")
    
    raw_id = input("Nhập Mã nhân viên (ví dụ: NV001): ")
    raw_name = input("Nhập Họ và tên nhân viên: ")
    raw_dept = input("Nhập Phòng ban công tác: ")
    
    employee_id = raw_id.strip()
    full_name = raw_name.strip()
    department = raw_dept.strip()
    
    print("               KẾT QUẢ XỬ LÝ HỒ SƠ                ")
    
    if employee_id == "" or full_name == "":
        print("[HỆ THỐNG CẢNH BÁO LỖI VÀ TỪ CHỐI TIẾP NHẬN]")
        print("LỖI: Mã nhân viên hoặc Họ tên không được bỏ trống hoặc nhập ký tự rác!")
    else:
        print("         PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ              ")
        print(f" Mã nhân viên : {employee_id}")
        print(f" Họ và tên    : {full_name}")
        print(f" Phòng ban    : {department if department != '' else 'Chưa phân phối'}")
        
  