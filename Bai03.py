teams_list = []
match_schedule = []

def input_teams():
    print("\n--- NHẬP DANH SÁCH ---")
    user_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    if not user_input.strip():
        print("Danh sách nhập vào không được để trống!")
        return

    raw_teams = [team.strip().upper() for team in user_input.split(",") if team.strip()]
    
    unique_teams = []
    for team in raw_teams:
        if team not in unique_teams:
            unique_teams.append(team)

    global teams_list
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def generate_schedule():
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    global match_schedule
    match_schedule = []
    
    n = len(teams_list)
    for i in range(n):
        for j in range(i + 1, n):
            match_schedule.append(f"{teams_list[i]} vs {teams_list[j]}")

    for idx, match in enumerate(match_schedule, start=1):
        print(f"{idx}. {match}")
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
    return match_schedule

def generate_match_ids():
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return

    for idx, match in enumerate(match_schedule, start=1):
        team1, team2 = match.split(" vs ")
        
        t1_code = f"{team1[0:3]:X<3}"
        t2_code = f"{team2[0:3]:X<3}"
        match_num = f"{idx:02d}"
        
        match_id = f"M{match_num}-{t1_code}-{t2_code}"
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def main():
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Không dùng itertools)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            input_teams()
        elif choice == "2":
            generate_schedule()
        elif choice == "3":
            generate_match_ids()
        elif choice == "4":
            print("\nĐóng hệ thống thành công. Tạm biệt!")
            break
        else:
            print("\nLựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")

if __name__ == "__main__":
    main()