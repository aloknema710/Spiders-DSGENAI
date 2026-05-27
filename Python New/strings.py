'''strings in python'''
# Strings take more spaces than other variables beacause it stores every character with their own unicode.
# Unicodes is a universal character encoding standard that assigns a unique number(code point) to every character regardless of language.

# Strings are immutable in python, meaning you can't change them after they're created.
# However, you can create a new string based on an existing one.

a = 65
print(chr(a))  # This will print the character 'A', which is the Unicode character for the code point 65.
print(ord('A'))  # This will print 65, which is the Unicode code point for the character 'A'.

string = "Hello World"
#positive indexing can be used to access characters from the beginning of the string.
print(string[0])  # This will print the first character of the string, which is 'H'.
print(string[0:5])  # This will print the first five characters of the string, which is 'Hello'.
print(string[0:5:2])  # This will print every second character from index 0 to 5, which is 'Hlo'.
print(string[6::])  # This will print the characters from index 6 to the end of the string, which is 'World'.
#negative indexing can be used to access characters from the end of the string.
print(string[-1])  # This will print the last character of the string, which is 'd'.

temp = ['hello', 'this', 'World']
arr = [i[0].upper() for i in temp]
print(arr)

a='geeksfo rgeeks'
print(a.split('ee'))  # splits the string into a list of words based on whitespace by default
#['g', 'ksfo rg', 'ks']
print(a.split('ee',1))  #splits into a list of words based on the first occurrence of 'ee'
#['g', 'ksfo rgeeks']

