price=float(input("enter the price: "))
numberoftickets=int(input("enter the number:"))
category=int(input("enter category 1 or 0 "))
amount=price*numberoftickets
discount=0
if numberoftickets>15:
    discount+=20
if category==1:
    discount+=5
if discount>0:
    amount=amount-(amount*discount/100)
    if numberoftickets>15 and category==1:
        print("discount applied - 1.maxTickets and 2.Student")
    elif numberoftickets>15:
        print("maximum discount applied")
    else:
        print("Student Discount only")
else:
    print("no discount")
print("Total Amount:",amount)


