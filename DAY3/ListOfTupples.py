tuple_list=eval(input("enter the list of tuples: "))
k=int(input("enter the column index k"))
product=1
for tup in tuple_list:
    product=product*tup[k]
print(f"product of vales:{k}:{product}")