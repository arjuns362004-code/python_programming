nums = input("enter the numbers seperated by space").split()

even = 0
odd = 0

for num in nums:
    num=int(num)
    if num % 2 == 0:
        even += 1
    else:
        odd += 1

print("Even numbers:", even)
print("Odd numbers:", odd)