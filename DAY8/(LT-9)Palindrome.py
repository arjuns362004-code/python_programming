def palindromeCheck(x):
    reversed = 0

    if x < 0 or (x % 10 == 0 and x != 0):
        return False

    while x > reversed:
        digit = x % 10
        reversed = reversed * 10 + digit
        x //= 10

    return x == reversed or x == reversed // 10


# Main
num = int(input("Enter a number: "))
print(palindromeCheck(num))