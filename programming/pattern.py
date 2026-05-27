def pattern1(rows):
    for i in range(rows):              # i | str | spc
        for j in range(rows-i-1):      # 0 |  1  |  3
            print(" ",end=" ")         # 1    3     2
                                       # 2    5     1
        for k in range(2*i + 1):       # 3    7     0
            print('*',end=" ")
    
        print()

def pattern2(rows):
    for i in range(rows):
        for k in range(i):
            print(' ',end=' ')
        for j in range(2*(rows - i) - 1):
            print('*',end=' ')
        # for k in range(i):
        #     print(' ',end=' ')

        print()

def pattern3(rows):
        char = 0
        for i in range(rows):
            for j in range(rows-i-1):
                print(" ",end=' ')
            for k in range(2*i + 1):
                print(chr(char+65),end=' ')
                char += 1

            print()

def pattern4(rows):
        for i in range(rows):
            num = 1
            for j in range(rows-i-1):
                print(" ",end=' ')
            for k in range(2*i + 1):
                print(num,end=' ')
                num += 1
                if num > 9:
                    num = 1

            print()

def pattern5(rows):
    for i in range(2*rows - 1):
        if(i < rows):
            stars = i + 1
        else:
            stars = 2*rows - i - 1
        for j in range(stars):
            print('*',end=' ')
        
        print()

    # for i in range(rows - 1,-rows,-1):
    #     for  j in range(rows - abs(i)):
    #         print('*',end=' ')
    #     print()

def pattern6(rows):
    for i in range(rows-1,-rows,-1):
        for j in range(abs(i)):
            print(' ',end=' ')
        for k in range(rows - abs(i)):
            print('*',end=' ')
        print()

import math
# pascal triangle
def patternncr(n):
    for i in range(n):
        # for j in range(n-i):
        print(' '*(n-i),end='')
        for k in range(i+1):
            print(math.comb(i,k),end=' ')
        
        print()

def pattern7(n):
        for i in range(1,n+1):
            num = n//2
            for j in range(i):
                if(j%2)!=0:
                    print(num,end=' ')
                    num = num - 1
                else:
                    print('*',end=' ')

            print()



# pattern1(5)
# pattern2(5)
# pattern3(5)
# pattern4(5)
# pattern5(3)
# pattern6(3)


# patternncr(4)
pattern7(5)