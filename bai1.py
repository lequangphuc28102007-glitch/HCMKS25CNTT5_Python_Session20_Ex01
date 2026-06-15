# Dữ liệu thống kê
player_stats = [
    ("Faker", "10", "2", "8"),
    ("ShowMaker", "15", "0", "10"),
    ("Chovy", "12", "ba", "5")
]


def calculate_kda(kills, deaths, assists):
    """
    Hàm tính KDA
    Có thể phát sinh:
    - ZeroDivisionError
    """
    return (kills + assists) / deaths


def display_kda_ranking(player_stats):
    print("--- BẢNG XẾP HẠNG KDA ---")

    for player in player_stats:
        name = player[0]
        kills = player[1]
        deaths = player[2]
        assists = player[3]

        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(
                kills,
                deaths,
                assists
            )

            print(f"{name}: KDA = {kda:.2f}")

        except ZeroDivisionError:
            print(f"{name}: KDA Hoàn hảo (Perfect Game)!")
            continue

        except ValueError:
            print(f"{name}: Lỗi dữ liệu không hợp lệ!")
            continue


# Chạy chương trình
display_kda_ranking(player_stats)

# Câu 1: Vì sao xuất hiện lỗi ZeroDivisionError: division by zero?
# Trong Python, phép chia có dạng:
# a / b
# Nếu b = 0 thì Python không thể thực hiện phép chia vì về mặt toán học không tồn tại phép chia cho 0.

# Câu 2: Nếu xóa ShowMaker thì Chovy sẽ gặp lỗi gì?
# Dữ liệu của Chovy:
# ("Chovy", "12", "ba", "5")
# Thông báo lỗi đầy đủ:
# ValueError: invalid literal for int() with base 10: 'ba'
# Nguyên nhân là API trả về dữ liệu dạng chữ thay vì dữ liệu số.

# câu 3: Đánh giá về cách đặt tên biến ds, x, n, k, d, a. Theo chuẩn Clean Code, bạn nên đổi tên các biến này thành gì để code tự giải thích được ý nghĩa của nó (Self-documenting code)?
# Các tên biến trên không thể hiện rõ ý nghĩa của dữ liệu.

# câu 4: Việc tách công thức tính KDA ra thành một hàm riêng biệt (ví dụ: calculate_kda(kills, deaths, assists)) mang lại lợi ích gì theo nguyên tắc DRY (Don't Repeat Yourself)?
# Lợi ích:
# Tuân thủ nguyên tắc DRY (Don't Repeat Yourself).
# Tránh lặp lại công thức ở nhiều vị trí.
# Dễ bảo trì và nâng cấp.
# Dễ kiểm thử (Unit Test).
# Có thể tái sử dụng trong các module khác.