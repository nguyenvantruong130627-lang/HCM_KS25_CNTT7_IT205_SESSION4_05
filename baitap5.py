i = 1
total = 0
count_big_bill = 0
count_bill = 0
while True:
    cus_bill = int(input(f'Khách hàng {i} Nhập giá trị hóa đơn:'))
    continue_choice = input("Có muốn nhập tiếp không? (c/k)").lower()
    
    total = total + cus_bill
    count_bill = i
    if (continue_choice == 'k'):
        print('Thoát')
        break
    if(cus_bill >= 1000000):
        count_big_bill += 1
    i = i + 1

print(" -- Báo cáo tổng doanh thu cuối ngày Rikkei Store -- ")
print ("Tổng hóa đơn đã xử lý:", count_bill);
print("Tong doanh thu ngay hom nay:", total);
print ("Tống hóa đơn lớn hơn 1 triệu:", count_big_bill);

print (f"Tỉ lệ hóa đơn lớn đạt {(count_big_bill / count_bill)*100}")
