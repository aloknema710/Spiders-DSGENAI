
name = "John Doe"
age = 25

print("Name:", name, "Age:", age)
# Using f-string for formatted output   
print(f"Name: {name}, Age: {age}")
# Using format method for formatted output
print("Name: {}, Age: {}".format(name, age))
# Using % operator for formatted output
print("Name: %s, Age: %d" % (name, age))

newname = input("Enter your name: ")
age = input("Enter your age: ")
print (f"Name: {newname}, Age: {age}")

a = 5
b = 32

print(b//a)  # This will perform floor division, which returns the largest integer less than or equal to the division result.
print(b/a)   # This will perform normal division, which returns a float result.

# print (a**b) # This will print the result of raising 'a' to the power of 'b'.
# print (a%b)  # This will print the remainder of the division of 'a' by 'b'.
