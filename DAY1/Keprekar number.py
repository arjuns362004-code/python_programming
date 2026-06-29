N=int(input("enter the number: "))
sq=N*N
d=len(str(N))
right=sq%(10**d)
left=sq//(10**d)
if left + right == N:
    print("keprekar number")
else:
    print("not keprekar number")