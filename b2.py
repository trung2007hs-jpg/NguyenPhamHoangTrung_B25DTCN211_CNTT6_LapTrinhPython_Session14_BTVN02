# Lỗi:
#    - Python có cơ chế tự động gắn nhãn biến cục bộ nếu trong hàm có hành động gán thay đổi giá trị (=). Do đó, 'total_points' trong hàm bị coi là biến cục bộ mới, chưa có value.
#    - Khi thực hiện vế phải 'total_points + points_earned', Python không tìm thấy giá trị cục bộ nào trước đó nên báo lỗi UnboundLocalError.

# Sửa(cách 2):
#    - Chuyển hàm add_reward_points thành một hàm độc lập = cách truyền cả 2 giá trị đầu vào là điểm cũ và điểm mới.
#    - Sử dụng lệnh 'return' để trả kết quả tổng điểm mới ra ngoài.
#    - Ở luồng chạy chính, lấy biến toàn cục 'total_points' hứng lấy giá trị trả về từ hàm để cập nhật.

total_points = 100

def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")
    return new_total  # Trả về tổng điểm mới sau khi cộng dồn

total_points = add_reward_points(total_points, 50)

print("Tổng điểm hiện tại của khách hàng:", total_points)