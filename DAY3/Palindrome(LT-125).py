#leetcode question number:125

checkPalindrome=input("enter the text")
cleaned=""
for ch in checkPalindrome:
    if ch.isalnum():
        cleaned+=ch.lower()
if cleaned==cleaned[::-1]:
    print(True)
else:
    print(False)