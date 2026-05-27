# Nameless func - does not have any name instead it contains lambda keyword
# Contains n no. of arguments with comma seperation
var1 = lambda n: n%3 == 0 and n%4 == 0
print(var1(12))

l1 = [2,42,60,72,4,24,36]
print(list(filter(var1,l1)))


print(list(map(lambda n : n**2,l1)))

from functools import reduce
print(list(reduce(lambda a,b : a if a>b else b,l1)))    