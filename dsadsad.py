import time 
print("hello")
sa = 0
hi = []
while sa < 5:
    print("enter a num to add to list")
    sa += 1
    time.sleep(0.1)

    ta = int(input())
    time.sleep(0.1)

    hi.append(ta)
    print("your list length is:",str(len(hi)))
    time.sleep(0.1)

    print("the list items are: ")

    print(hi)
    time.sleep(0.1)

indNums = len(hi)
index = 0

print("ok so these are your items")
while index != indNums:
    print(hi[index])
    time.sleep(0.1)
    index += 1


doAgain = input("you want to edit something? if yes type y?:  ")

while doAgain == "y":
    whatTo= int(input("what numer to remove "))
    indDel = hi.index(whatTo)
    hi.pop(indDel)
    print(hi)
    doAgain = input("you want to edit something? if yes type y?:  ")
    
print("the end")




#hi.append ()

#hi[0]=10 تغيير باول انديكس
#hi.pop()
#by = len(hi) lenght
#hi = hi[0:2] slice