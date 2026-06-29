def mySqrt(x):
    i = 0

    while i * i <= x:
        i += 1

    return i - 1
#main
x=int(input("enter the number: "))
print(mySqrt(x))