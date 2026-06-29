N = int(input("enter the number: "))

if N<= 100:
    bill = N * 1.5
elif N <= 200:
    bill = (100 * 1.5) +((N-100)* 2.5)
else:
    bill = (100 * 1.5) + (100 * 2.5 )+ ((N-200) * 4)

print(bill)