import array as arr

num = int(input("Enter an integer: "))

def conversion(num):
    binaryNum = 0
    i = 0
    myList = []
    while(num > 0):  
        if num % 2 > 0:
            myList.append(1)
        elif num % 2 == 0:
            myList.append(0)
        num = num // 2
        i = i + 1
    myList.reverse()
    print(myList)
    return binaryNum

conversion(num)