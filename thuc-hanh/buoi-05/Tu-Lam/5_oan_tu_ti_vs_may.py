import random
def may_chon():
    """Trả về ngẫu nhiên một trong ba lựa chọn của máy."""
    return random.choice(["keo", "bua", "bao"])
def xac_dinh_ket_qua(nguoi, may):
    """Xác định kết quả từ phía người chơi: Thắng, Thua hoặc Hòa."""
    if nguoi == may:
        return "Hòa"
    elif (
        (nguoi == "keo" and may == "bao")
        or (nguoi == "bao" and may == "bua")
        or (nguoi == "bua" and may == "keo")
    ):
        return "Thắng"
    else:
        return "Thua"
def main():
    lua_chon_nguoi = input().strip()
    # Kiểm tra tính hợp lệ
    if lua_chon_nguoi not in ["keo", "bua", "bao"]:
        print("Không hợp lệ")
        return
    # Gọi hàm may_chon() đúng một lần và lưu kết quả
    lua_chon_may = may_chon()
    # In kết quả theo đúng định dạng yêu cầu
    print(f"Máy chọn: {lua_chon_may}")
    print(xac_dinh_ket_qua(lua_chon_nguoi, lua_chon_may))
if __name__ == "__main__":
    main()