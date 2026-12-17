import random
def tao_cau_hoi(can_duoi=1, can_tren=20):
    """Tạo hai số nguyên ngẫu nhiên và trả về (a, b, tổng)."""
    a = random.randint(can_duoi, can_tren)
    b = random.randint(can_duoi, can_tren)
    return a, b, a + b
def cham_cau_tra_loi(tra_loi, dap_an, diem_dung=10):
    """Trả về diem_dung nếu trả lời đúng, ngược lại trả về 0."""
    if tra_loi == dap_an:
        return diem_dung
    return 0
def main():
    # Gọi hàm tạo câu hỏi với giá trị mặc định (từ 1 đến 20)
    a, b, dap_an = tao_cau_hoi()
    # Hiển thị câu hỏi và đọc câu trả lời
    print(f"Tính: {a} + {b} = ?")
    tra_loi = int(input())
    # Chấm  với mức điểm mặc định (10 điểm)
    diem = cham_cau_tra_loi(tra_loi, dap_an)
    # In thông báo kết quả
    if diem > 0:
        print("Chính xác!")
    else:
        print(f"Chưa đúng. Đáp án là {dap_an}.")

    print(f"Điểm: {diem}")
if __name__ == "__main__":
    main()