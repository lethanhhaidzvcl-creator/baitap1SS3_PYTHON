print("---PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG---")
total_budget = 0
for employee_number in range(1, 4):
    print("Đang sử lý nhân viên số", employee_number)
    salary = int(input("Nhập lương (VNĐ): "))
    total_budget = total_budget + salary
print("tổng lương của 3 nhân viên là:", total_budget, "VNĐ")