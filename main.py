is_check = True
customer = 1
count_customer = 0
total =0
hoa_don_lon = 0
while is_check :
    print(f"Khach hang {customer}")
    order_value = float(input("Gia tri don hang : "))
    count_customer +=1
    total += order_value
    if order_value >1000000:
        hoa_don_lon +=1
    
    
    want_to_continue = input("Bạn có muốn tiếp tục không ? (C/K): ")
    while want_to_continue.strip().lower() != "k" and  want_to_continue.strip().lower() != "c" :
        print("Lựa chọn không hợp lệ")
        want_to_continue = input("Bạn có muốn tiếp tục không ? (C/K): ")
        
        
    if want_to_continue.strip().lower() == "c":
        is_checks = True
        customer+=1
    else :
        is_check = False


print("\n------Báo cáo doanh thu -----")
print(f"Tổng số hóa đơn : {count_customer}")
print(f"Tổng donh thu : {total}")
print(f"Số hóa đơn lớn: {hoa_don_lon}")
print(f"Tỉ lệ hóa đơn lớn: {(hoa_don_lon / count_customer)*100}% trên tổng đơn hàng")