#Cau 1 
# price_product = float(input('Nhập đơn giá của một sản phẩm: '))
# Amount_buy = int(input('Nhập số lượng mua: '))
# first_Total_price = price_product * Amount_buy
# if first_Total_price >= 1000000:
#     Last_price = first_Total_price * 0.1
# else:
#     Last_price = first_Total_price
# print(f'Số tiền cuối cùng khách hàng phải thanh toán là: {Last_price}')
# Câu 2
# Password = 123456
# Count_login = 3
# Password = int(input('Nhập mật khẩu của bạn tại đây: '))
# while Password != 123456:
#     print(f'Mật khẩu sai vui lòng nhập lại,Bạn còn {Count_login} lần')
#     Password = int(input('Nhập mật khẩu của bạn tại đây: '))
#     Count_login -= 1
#     if Count_login == 0:
#         exit()
# print('Nhập mật khẩu thành công')
#câu 3
Add_product = 1
count_product = 0
Total_product = 0
while Add_product != 0:
    Add_product = int(input('Nhập số lượng hàng nhập vào: '))
    if Add_product < 0:
        print('Số lượng không hợp lệ')
        continue
    elif Add_product > 0:
        Total_product += Add_product
        count_product += 1
    elif Add_product == 0:
        print(f'Tổng số hàng trong kho:{Total_product}')
        print(f'Số thùng hàng hợp lệ đến hiện tại:{count_product} ')
        break
    