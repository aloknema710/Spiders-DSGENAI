def pattern1(n):
    for i in range(n):
        print('* '*n)

def pattern2(n):
    for i in range(1,n+1):
        print((str(i)+" ")*n)

def pattern3(n):
    for i in range(1,n+1):
        print('* '*i)

def pattern5(n):
    for i in range(n):
        print('*'*(n-i))

def pattern6(n):
    for i in range(n):
        # print(' '*(n-i-1)+'* '*(i+1))
        print('  '*(n-i-1)+'* '*(i+1))

def pattern7(n):
    for i in range(n):
        # print(' '*(n-i-1)+'* '*(i+1))
        print('  '*(n-i-1)+'* '*(i+1))

def pattern8(n):
    for i in range(n):
        print('  '*(i)+'* '*(n-i))

def pattern9(n):
    for i in range(n):
        print('  '*(n-i-1)+'* '*(2*i+1))

def pattern10(n):
    for i in range(n):
        print('  '*i+'* '*(2*(n-i)-1)+'  '*i)

def pattern11(n):
    for i in range(n-1,-n,-1):
        print('* '*(n-abs(i)))

def pattern12(n):
    for i in range(n-1,-n,-1):
        print('  '*(abs(i))+'* '*(n-abs(i)))


# pattern1(4)
# pattern2(4)
# pattern3(4)
# pattern4(4) same as previous but with numbers
# pattern5(4)
# pattern7(4)
# pattern8(4)
# pattern9(4)
# pattern10(4)
# pattern11(4)
pattern12(4)