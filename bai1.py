# Dữ liệu thống kê
data = [
    ("Faker", "10", "2", "8"),      # Bình thường
    ("ShowMaker", "15", "0", "10"), # Deaths = 0
    ("Chovy", "12", "ba", "5")      # API lỗi dữ liệu
]

def calculate_kda(kills, deaths, assists):
    return (kills + assists) / deaths

def display_kda(player_stats_list):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for player_stats in player_stats_list:
        name, kills, deaths, assists = player_stats
        try:
            kills = int(kills)
            deaths = int(deaths)
            assists = int(assists)

            kda = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {name} có chỉ số KDA là: {kda:.1f}")

        except ZeroDivisionError:
            print(f"Tuyển thủ {name}: KDA Hoàn hảo (Perfect Game)!")
            continue
        except ValueError:
            print(f"Tuyển thủ {name}: Lỗi dữ liệu không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

display_kda(data)
