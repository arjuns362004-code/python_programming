name=input("enter the name: ")
mid=len(name)//2
firstpart=name[:mid]
secondpart=name[mid:]
reversefirstpart=firstpart[::-1]
reversesecondpart=secondpart[::-1]
newword=reversefirstpart+reversesecondpart
print(newword)