luot_doan = 0 
key = 82
check = True 
while check : 
    
    value = int(input(f'Lượt đoán {luot_doan + 1} - Nhập số của bạn'))
    if value == key :
        print(f'Chúc mừng bạn đã trúng thưởng quà đặc biệt ở lượt {luot_doan + 1}')
        check = False 
    elif value > key :
        print('Số bạn nhập lớn hơn số may mắn')
    elif value < key :
        print('Số bạn nhập nhỏ hơn số may mắn')
        
    luot_doan += 1
    
    
    if luot_doan == 5 :
        print('Bạn đã hết lượt đoán')
        check = False
        

    