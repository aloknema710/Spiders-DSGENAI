a = input(int("Enter a number: "))

try:
    print(10 / a)

except ZeroDivisionError:
    print("You cannot divide by zero")

else:
    print("Division successful with no exception") 

finally:
    print("This block always executes, regardless of exceptions")


#raise ValueError("This is a custom error message")  # Raises a ValueError with a custom message can be 
#usedinside try block to raise an exception intentionally
print("ok i have done division")