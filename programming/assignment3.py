def pattern1(n):
    for  i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            print(i+1,end=' ')
        print()

def pattern2(n):
    for  i in range(n):
        num = 1
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            print(num,end=' ')
            num = num + 1
        print()

def pattern3(n):
    num = n
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i + 1):
            print(num,end=' ')
        
        num = num - 1
        print()

def pattern4(n):
    for  i in range(n):
        num = n
        for j in range(n-i-1):
            print(' ',end=' ')
        for  k in range(2*i + 1):
            print(num,end=' ')
            num = num - 1
            if(num<0):
                num = n
        print()

def pattern5(n):
    for  i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            print(chr(65+i),end=' ')
        print()

def pattern6(n):
    num = n
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i + 1):
            print(chr(65+num-1),end=' ')
        
        num = num - 1
        print()

def pattern7(n):
    for i in range(n):
        for j in range(i):
            print(' ',end=' ')
        for k in range(2*(n-i)-1):
            print(i+1, end=' ')
        print()

def pattern8(n):
    for i in range(n):
        num = 1
        for j in range(i):
            print(' ',end=' ')
        for k in range(2*(n-i)-1):
            print(num,end=' ')
            num = num + 1
        print()

def pattern9(n):
    for i in range(n):
        for j in range(i):
            print(' ',end=' ')
        for k in range(2*(n-i)-1):
            print(chr(65+n-i-1),end=' ')
        print()

def pattern10(n):
    char = 0
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            print(chr(65+char),end=' ')
            char += 1
        print()

def pattern11(n):
    num = 1
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            print(num,end=' ')
            num += 1
            if(num>9):
                num = 1
        print()

def pattern12(n):
    charnum = ord('Z')
    for i in range(n):
        for j in range(i):
            print(' ',end=' ')
        for k in range(2*(n-i)-1):
            print(chr(charnum),end=' ')
            charnum -= 1
        print()

def pattern13(n):
    num = 1
    for i in range(n):
        if i%2 == 0:
            for k in range(n-i-1):
                print(' ',end=' ')
            for k in range(2*i+1):
                print(num,end=' ')
            
            num += 1
        
        else:
            for j in range(n-i-1):
                print(' ',end=' ')
            for k in range(2*i+1):
                print('*',end=' ')
            
        print()

def pattern14(n):
    num = 1
    for i in range(n):
        for j in range(n-i-1):
            print(' ',end=' ')
        for k in range(2*i+1):
            if (i+k)%2 != 0:
                print('*',end=' ')
            else:
                print(num,end=' ')
                num += 1
        print()

def pattern19(n):
    for i in range(2*n-1):
        if i < n:
            for j in range(i+1):
                print(j+1,end=' ')
        else:
            for j in range(2*n - i - 1):
                print(j+1,end=' ')    
        print()

def pattern20(n):
    for i in range(n-1,-n,-1):
        num = 1
        for k in range(abs(i)):
            print(' ',end=' ')
        for j in range(n - abs(i)):
            print(num,end=' ')
            num=num+1
        print()

#21 and 22 are same with ascii

def pattern23(n):
    for i in range(n-1,-n,-1):
        char = n
        for j in range(n - abs(i)):
            print(chr(65+char-1),end=' ')
            char -= 1

        print()

def pattern24(n):
    for i in range(n-1,-n,-1):
        char = n
        for j in range(abs(i)):
            print(' ',end=' ')
        for k in range(n-abs(i)):
            print(chr(65+char-1),end=' ')
            char -= 1
        print()

# pattern 25 an 26 are same as prev..

def pattern27(n):
    num = 1
    for i in range(n):
        for j in range(i):
            print(' ',end=' ')
        for k in range(2*(n-i)-1):
            if (i+k)%2 == 0:
                print(num,end=' ')
                num += 1
            else:
                print('*',end=' ')
        print()

# def pattern28(n):

# pattern1(4)
# pattern2(4)
# pattern3(4)
# pattern4(4)
# pattern5(4)
# pattern6(4)
# pattern7(4)
# pattern8(4)
# pattern9(4)
# pattern10(4)
# pattern11(4)
# pattern12(4)
# pattern13(4)
# pattern14(4)
# pattern19(3)
# pattern20(3)
# pattern23(3)
# pattern24(3)
pattern27(4)
# pattern28(4)