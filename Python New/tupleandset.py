a = (1, 2, 3, 4, 5, "three", 4.0, True, None)  # Example of a tuple with mixed types
# Tuples are immutable, ordered collections of items that can contain mixed data types.
# They are defined by enclosing elements in parentheses ().
print(a.index(4))  # Returns the index of the first occurrence of the element 4 in the tuple
print(a.count(4))  # Returns the number of occurrences of the element 4 in the tuple

a,b,c,d = (1, 2, 3, 4)  # Unpacking a tuple into multiple variables
print(a, b, c, d)  # Prints the unpacked values

# Sets are *unordered(you cannot access them through index values) collections of unique items, defined by enclosing elements in curly braces {}.
s = {1, 2, 3, 4, 5, "three", 4.0, True, None}  # Example of a set with mixed types

print(s)  # Prints the set
for item in s:          # we cannot use range(len(s)) with sets since they are unordered unindexed
    print(item)  # Iterates through each item in the set and prints it
    # integers hash values are unique and are stored as themselves, so they can be used as set elements


# Adding an element to the set
s.add(6)  # Adds the element 6 to the set
# Removing an element from the set
s.remove(4)  # Removes the element 4 from the set; raises KeyError if 4 is not present
# Discarding an element from the set
s.discard(5)  # Removes the element 5 from the set; does not raise an error if 5 is not present
# Checking if an element is in the set
print(3 in s)  # Returns True if 3 is in the set, otherwise False
# Checking if two sets are disjoint (no common elements)
s2 = {7, 8, 9}
print(s.isdisjoint(s2))  # Returns True if s and s2 have no elements in common
# Checking if a set is a subset of another set
print(s.issubset({1, 2, 3, 4, 5, "three", 4.0, True, None, 6}))  # Returns True if s is a subset of the given set
# Checking if a set is a superset of another set
print(s.issuperset({1, 2, 3}))  # Returns True if s contains all elements of the given set
# Union of two sets
s3 = {10, 11, 12}
print(s.union(s3))  # Returns a new set containing all elements from both s and s3
# Intersection of two sets
print(s.intersection(s3))  # Returns a new set containing only elements that are in both s and s3
# Difference between two sets
print(s.difference(s3))  # Returns a new set containing elements in s but not in s3
# Symmetric difference between two sets
print(s.symmetric_difference(s3))  # Returns a new set containing elements in either s or s3 but not in both
# Copying a set
s_copy = s.copy()  # Creates a shallow copy of the set s
# Clearing a set
s.clear()  # Removes all elements from the set, making it empty
# Length of a set
print(len(s_copy))  # Returns the number of elements in the set s_copy

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}
# print(set1 & set2)  and op
set1.update([4,5,6])  # Updates set1 with the union of set1 and set2
print(set1)


# arr = [1, 2, 3, 4, 5, 3, 2, 1]
# set3 = {1, 2, 3, 4, 5}
# set3.add(arr)