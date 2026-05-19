# Luồng
# Bước 1: Vòng lặp bắt đầu duyệt nhân viên số 1.
# Bước 2: Kế toán nhập working_days = 0.
# Bước 3: Hệ thống kiểm tra dòng if working_days == 0:. Điều kiện này Đúng, nên chương trình chạy vào bên trong 
# Bước 4: Sau khi in xong cảnh báo, vì cấu trúc if đã kết thúc và không có lệnh điều hướng nào khác, máy tính sẽ chạy tuột xuống dòng code ngay bên dưới nó.
# Bước 5: Nó tính bonus_amount = 0 * 200000 = 0 VNĐ.
# Bước 6: Nó oái oăm in ra thông báo: "-> Đã gửi Email: Chúc mừng nhận được 0 VNĐ tiền thưởng!".

# Lý do hệ thống vẫn lẳng lặng chạy xuống phần tính tiền và gửi email là vì Lệnh if
print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):
    print(f"--- Đang xử lý nhân viên số {employee_number} ---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue 
    
    bonus_amount = working_days * 200000
    print(f"Đã gửi Email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng!")
    print("------------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")