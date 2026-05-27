# block of code to be executed only when wanted
def add(a, b):
    """Returns the sum of a and b."""
    return a + b

print(add(2, 3))
# positional arguments is implemented
def subtract(a, b):
    """Returns the difference of a and b."""
    return a - b

print(subtract(5, 2))




def hello(name, age):
    """Returns a greeting message."""
    print(f"Hello, {name}! You are {age} years old.")
# this example shows how to call a function with keyword arguments
hello(age = 30, name= "Alice")


def multiply(a, b = 6):
    """Returns the product of a and b, with b defaulting to 6."""
    return a * b

print(multiply(3))  # Uses default value for b
print(multiply(3, 4))  # Overrides default value for b
def divide(a, b):
    """Returns the quotient of a and b."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b

print(divide(10, 2))  # Normal division
print(divide(10, 0))  # This will raise an exception
# this example shows how to call a function with default arguments
