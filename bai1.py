# # Dữ liệu thống kê: (Tên tuyển thủ, Kills, Deaths, Assists)
# data = [
#     ("Faker", "10", "2", "8"),      # Tuyển thủ 1: Dữ liệu bình thường
#     ("ShowMaker", "15", "0", "10"), # Tuyển thủ 2: Không chết mạng nào (Deaths = 0)
#     ("Chovy", "12", "ba", "5")      # Tuyển thủ 3: Lỗi API trả về chữ 'ba' thay vì số 3
# ]

# # # Hàm xử lý dồn cục, đặt tên biến kém
# def tinh_toan(ds):
#     print("--- BẢNG XẾP HẠNG KDA ---")
#     for x in ds:
#         n = x[0]
#         k = x[1]
#         d = x[2]
#         a = x[3]
#         # Ép kiểu và tính toán trực tiếp
#         kda = (int(k) + int(a)) / int(d)
#         print("Tuyển thủ", n, "có chỉ số KDA là:", kda)

# # Chạy hệ thống
# tinh_toan(data)
#  Phân tích lỗi
# 1. Tại sao chương trình lại in ra dòng chữ ZeroDivisionError: division by zero?
# Do tuyển thủ ShowMaker có số mạng chết (Deaths) bằng 0. 
# Khi ép kiểu int("0") = 0 và thực hiện phép chia công thức KDA, mà phép chia cho 0 là lỗi toán học
# 2. Chương trình bào lỗi vì : Vì dữ liệu mạng chết của Chovy là chữ "ba", hàm int("ba") không thể ép kiểu chuỗi chữ thành số nguyên.
#  3. Các biến ds,x,n,k,d,a không mang ý nghĩa cụ thể. Đề xuất đổi:
# ds => players, x -> player, n -> name, k => kills, d => deaths, a => assists.
# 4. Lợi ích tách hàm calculate_kda: Giúp tái sử dụng code ở nhiều nơi mà không phải viết lại, đồng thời dễ bảo trì
data = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]

def calculate_kda(kills, deaths, assists):
    """Hàm đơn nhiệm tính KDA, chủ động ném lỗi nếu deaths = 0"""
    kill, death, assist = int(kills), int(deaths), int(assists)
    if death == 0:
        raise ZeroDivisionError
    return (kill + assist) / death

def tinh_toan(players_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player in players_list:
        name, kills, deaths, assists = player[0], player[1], player[2], player[3]
        try:
            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")
        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            
tinh_toan(data)