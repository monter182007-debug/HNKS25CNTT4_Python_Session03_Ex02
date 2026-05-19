# Phân tích lỗi
# Trong Python, các câu lệnh có cùng mức độ thụt lề (indentation) 
# với khối if (nhưng nằm ngoài if) sẽ luôn được thực thi sau khi khối if kết thúc.
# Ở đoạn code cũ phần tính bonus_amount và print(-> Đã gửi email...) ko thuộc về 
# Khối lệnh nào ràng buộc do đó if đúng hay sai code sau vẫn 

# Sửa code
print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")
for employee_number in range(1, 4):
    print(f"--- Đang xử lý nhân viên số {employee_number} ---")
    
    working_days = int(input("Nhập số ngày công trong tháng: "))
    
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        # Them else vào chỉ ktra nếu điều kiên đúng
    else:
        # Chỉ tính và gửi email khi ngày công lớn hơn 0
        bonus_amount = working_days * 200000
        print(f"-> Đã gửi email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng")
        
    print("----------------------------------------\n")
print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")