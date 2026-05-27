totalBill = int(input("nhập vào số hóa đơn trong ngày: "))
max = int(input("nhập vào giá trị hóa đơn thứ 1: "))
min = max 
for i in range(2,totalBill+1):
    bill_value = int(input("nhập vào giá trị hóa đơn thứ" + str(i) + ": "))
    if max < bill_value:
        max = bill_value
    if min > bill_value:
        min = bill_value
print("--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---")
print("Hóa đơn có giá trị cao nhất là: ", max,"VND")
print("Hóa đơn có giá trị thấp nhất là: ", min,"VND")