# An iterator is an obj. in python that produces elems one at a time when next() function is called on it.
a = [5,6,7,8,9]   # any iterable- object which can be looped over and their dir contains __iter__() method.
# ai = iter(a)
# or
ai = a.__iter__()
# now dir(a) will contain __next__() also.
print(ai.__next__())
print(ai.__next__())
print(next(ai))
# After Last Elem it'll raise an exception when next is called.

# 2 Custom Iterator - Type of iterators which are created using class should contain iter and next mehtods.
class numbers:
    def __init__(self):
        self.num = 1
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.num < 10:
            res = self.num
            self.num += 1
            return res
        else:
            raise StopIteration
        
n1 = numbers()

print(n1.__next__())
print(n1.__next__())
print(n1.__iter__())