d = {1:"hello",2:56,3:True,4:56.23,5:"world","key":"value"}  # Example of a dictionary with mixed types 
# koi bhi data type key ki koi bhi data type value ho sakti hai
# key are kind of index for our values in dictionary, so they should be unique
# Dictionaries are unordered collections of key-value pairs, defined by enclosing elements in curly braces {}.
# CRUD operations on dictionaries:
# Create: Adding a new key-value pair to the dictionary 
print(len(d))
d["new_key"] = "new_value"  # Adds a new key-value pair to the dictionary
# Read: Accessing a value using its key
print(d[1])  # Accesses the value associated with the key 1 in the dictionary
# Update: Modifying the value associated with an existing key, you can also add values to the dictionary using the same key 
d[2] = "updated_value"  # Updates the value associated with the key 2 in the dictionary
# Delete: Removing a key-value pair from the dictionary
del d["key"]  # Removes the key-value pair with the key "key" from th

for key, value in d.items():  # Iterates through each key-value pair in the dictionary
    print(f"Key: {key}, Value: {value}")  # Prints the key and its corresponding value

for i in d:  # Iterates through each key in the dictionary
    print(f"Key: {i}, Value: {d[i]}")  # Prints the key and its corresponding value


#dict methods
# d.clear()  # Removes all key-value pairs from the dictionary

# shallow copy 
a = [1,2,3,4,5]         #list 
b = a.copy()          #shallow copy of list
b[0] = 100  # Modifying the first element of the copied list
# print(a)  # Prints the original list, which remains unchanged but if we have used b = a 
                    # then it will change the original list as well        

# d.get(1)  # Returns the value associated with the key 1 in the dictionary, or None if the key does not existe dictionary
# d.pop(2)  # Removes the key-value pair with the key# 2 from the dictionary and returns its value
# d.popitem()  # Removes and returns the last inserted key-value pair from the dictionary
# d.keys()  # Returns a view object containing all the keys in the dictionary
# d.values()  # Returns a view object containing all the values in the dictionarye dictionary
# d.items()  # Returns a view object containing all the key-value pairs in the dictionary
# d.update({6: "new_value"})  # Adds or updates the key-value pair

d1 = {1: 10, 2: 20, 3: 30, 4: 40}  # Another dictionary for demonstration
d2 = {4: 40, 5: 50}  # Another dictionary for demonstration
#d1.update(d2)  # Merges d2 into d1, adding or updating
for i in d2:  # Iterates through each key in d2
    d1[i] = d2[i]  # Adds or updates the key-value pairs from d2 into d1

print(d1)  # Prints the updated dictionary d1 after merging with d2
# d1.clear()  # Clears all key-value pairs from d1, making it an

c = [1, 1, 1, 1, 2, 2, 2, 3, 4, 5]  # Example list for demonstration

for i in c:  # Iterates through each element in the list c
    if i in c.keys():
        c[i] += 1 # Increments the count of the element if it exists in the dictionary c
    else:
        c[i] = 1 # Initializes the count of the element to 1 if it does not exist in the dictionary c
print(c)  # Prints the dictionary c after counting occurrences of each element

# lets take example of d1 and d2

for i in d2:
    if i in d1:  # Checks if the key from d2 exists in d1
        d1[i] += d2[i]  # If it exists, adds the value from d2 to the existing value in d1
    else:
        d1[i] = d2[i]  # If it does not exist, adds the key-value pair from d2 to d1

print(d1)  # Prints the updated dictionary d1 after merging with d2, where values are summed if keys match
# d1.update(d2)  # Merges d2 into d1, adding or