mm=int(input("enter the value: "))

if mm<1:
    print("No Rain")
elif mm>=1 and mm<5:
    print("Light Rain")
elif mm>=5 and mm<10:
    print("Moderate Rain")
else:
    print("Heavy Rain")

