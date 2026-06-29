n=input("enter the value: ")
increasing=True
decreasing=False
for i in range(len(n)-1):
    if int(n[i+1])!=int(n[i])+1:
        increasing=False
    if int(n[i+1])!=int(n[i])-1:
        decreasing=False
if increasing:
    print("increasing fancy number")
elif decreasing:
    print("decreasing fancy number")
else:
    print("not a fancy number")
