# Collections are specialized containers that are designed to address specific programming
#  needs efficiently and offer additional functionalities.

from collections import Counter 
#Counter is a subclass of dict used to track the count/frequency of elems
  
# Creating Counter from a list (sequence of items)  
print(Counter(['B','B','A','B','C','A','B','B','A','C']))
# Creating Counter from a dictionary
print(Counter({'A':3, 'B':5, 'C':2}))
# Creating Counter using keyword arguments
print(Counter(A=3, B=5, C=2))