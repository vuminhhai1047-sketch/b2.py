# Biến toàn cục lưu tổng điểm hiện tại
total_points = 100

# Hàm cộng điểm thưởng: Thiết kế theo dạng Pure Function
def add_reward_points(current_total, points_earned):
    # Tính toán tổng điểm mới dựa trên tham số truyền vào
    new_total = current_total + points_earned
    print(f"Đã cộng thêm {points_earned} điểm.")
    # Trả kết quả về để cập nhật biến bên ngoài
    return new_total

# Khách mua hàng được thưởng 50 điểm
# Cập nhật lại biến toàn cục bằng kết quả trả về từ hàm
total_points = add_reward_points(total_points, 50)

# In ra kết quả cuối cùng theo yêu cầu
print("Tổng điểm hiện tại của khách hàng:", total_points)