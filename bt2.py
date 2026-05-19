print("--- hệ thống sàng lọc máu ---")

try:
    donor_age = int(input("Nhập tuổi người hiến máu: "))
    donor_weight = float(input("Nhập cân nặng người hiến máu (kg): "))
except ValueError:
    print("Định dạng dữ liệu nhập vào không hợp lệ.")
    exit()

if donor_age >= 18 and donor_weight >= 50:
    print("Kết quả: đủ điều kiện. Vui lòng di chuyển vào phòng hiến máu.")
else:
    print("Kết quả: ko đủ điều kiện. Cảm ơn bạn đã quan tâm.")
    
    reasons = []
    if donor_age < 18:
        reasons.append(f"Tuổi dưới 18 (Hiện tại: {donor_age} tuổi)")
    if donor_weight < 50:
        reasons.append(f"Cân nặng dưới 50 kg (Hiện tại: {donor_weight} kg)")
        
    print(f"Lý do: {', '.join(reasons)}")