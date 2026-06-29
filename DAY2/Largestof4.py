a=int(input("enter the value: "))
b=int(input("enter the value: "))
c=int(input("enter the value: "))
d=int(input("enter the value: "))
if a>=b and a>=c and a>=d:
    print(a)
elif b>=c and b>=d:
    print(b)
elif c>=d:
    print(c)
else:
    print(d)