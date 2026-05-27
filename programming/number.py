def armstrongnum(n):
    temp = n
    sum = 0
    power = len(str(n))
    while n > 0:
        digit = n % 10
        sum = sum + digit**power
        n = n // 10

    return sum == temp

def strongnum(n):
    temp = n
    res = 0
    while n>0:
        rem = n%10
        fact = 1
        for i in range(1,rem+1):
            fact = fact * i
        res = res + fact
        n = n//10

    if res == temp:
        return True
    else:
        return False

def strongbetween1ton(n):
    for i in range(1,n+1):
        if strongnum(i):
            print(i)

def nstrongnums(n):
    count = 1
    while n > 0:
        if strongnum(count):
            print()

# nstrongnums(3)

def perfectno(n):
    num = 0
    for i in range(1,n//2+1):
        if n%i==0:
            num = num + i
    
    if(num == n):
        return True
    else:
        return False

def perfectno_1_to_n(n):
    for i in range(1,n+1):
        if perfectno(i):
            print(i)

# def nperfectnums(n):


def nearnum(n):
    sq = n**2
    sum = 0
    while sq > 0:
        digit = sq % 10
        sum = sum + digit
        sq = sq//10

    if sum == n:
        return True
    else:
        return False
# 
# 

def harshadnum(n):
    temp = n
    sum = 0
    while n > 0:
        digit = n%10
        sum = sum + digit
        n = n//10

    if temp%sum == 0:
        return True
    else:
        return False

# def automorphic(n):
#     sq = n**2
#     temp = n
#     while sq > 0:
#         digit = sq % 10
        
#         sq = sq // 10


# def spynum()


def disariumnum(n):
    temp = n
    sum = 0
    while n > 0:
        digit = n % 10
        sum = sum + digit**len(str(n))
        n = n // 10

    if sum == temp:
        return True
    else: 
        return False
    # 1^1 + 2^2 + 5^3 = 135

# perfectno_1_to_n(100)
# print(nearnum(9))
# print(harshadnum(19))
# print(automorphic(25))
print(armstrongnum(145))