# for loops 

# for loop with range
for i in range(5):                         # range can also written as range(0, 5, 1)
    print(i)  # This will print numbers from 0 to 4. 

# for loop with range to reverse
for i in range(5, 0, -1):                 
    print(i)  # This will print numbers from 5 to 1 in reverse order.

n = int(input("Enter a number for table generation: "))
# for loop to generate multiplication table
for i in range(1, 11):  # Generates table from 1 to 10                  // range(n, 51, 5) would also generate table from n to 50
    print(f"{n} x {i} = {n * i}")  # Prints the multiplication table for the given number n

#loop for strings

string = "Hello World"
# for loop to iterate through each character in a string
for i in range(len(string)):  # This will iterate through the indices of the string.
    print(string[i])  # This will print each character of the string "Hello World" on a new line.
for i in string:
    print(i)  # This will print each character of the string "Hello World" on a new line.

for char in string:
    print(char)  # This will print each character of the string "Hello World" on 

n = 5
sum = 0
for i in range(1, n+1):
    sum = sum + i
    
print(sum)  

a = 'naman'
b = ''
for i in range(len(a)-1,-1,-1):
   b += a[i]  # prints the string in reverse order
print(b)

if(b == a): 
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")


# while loop is used when => jab tak koi condition met nahi ho jaati

num = int(input("Enter a number to seperate it's digits: "))
digits = ''
while num > 0:
    digit = num % 10
    digits = str(digit) + digits
    num = num // 10
for i in digits:
    print(i)    