#leetcode question number : 13

inputRoman=input("enter the roman value")
result=0
romanDict={'I':1,'V':5,'X':10,'L':50,'C':100,'D':500,'M':100}
for i in range(len(inputRoman)-1):
    if romanDict[inputRoman[i]] < romanDict[inputRoman[i + 1]]:
        result=result-romanDict[inputRoman[i]]
    else:
        result=result+romanDict[inputRoman[i]]
result=result+romanDict[inputRoman[-1]]
print(result)
