# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def proces(data):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for process in data:

        try: 
            name = process[0]
            match = process[1]
            MMR = process[2]  # Lấy điểm MMR
        
            # Tính toán tiền thưởng
            point = (match * 10) + (int(MMR) * 0.5)
            print(f"Tuyển thủ", name, "nhận được", point, "RP")
        except IndexError:
            print("Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)")
            continue
        except ValueError:
            print('Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"')
            continue
# Chạy hệ thống
proces(data)