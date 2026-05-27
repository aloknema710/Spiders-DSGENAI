# fruits = ["apple", "banana", "cherry"]
a = [1, 2, 3, 4, 5,"three", 4.0, True, None, print()]  # Example of a list with mixed types
# list powers features
"""
1. mutable: You can change the contents of a list after it has been created.
2. ordered: The items in a list have a defined order, and that order will not change unless you explicitly reorder the list.
3. heterogeneous: A list can contain items of different data types, including other lists.
"""

# print(a[0:5:1])
a.append(6)  # Adding an element to the end of the list
a.insert(0, 0)  # Inserting an element at the beginning of the list
a.remove(4)  # Removing the first occurrence of the element 4 from the list
# a.sort()  # Sorting the list in ascending order
for i in range(len(a)):
    print(a[i]) # Accessing each element in the list using a for loop


l = [1, 2, 3, 4, 5]
# a = l.remove(2) # Removing the first occurrence of the element 2 from the list 
# print(a)

#for i in l:
#    if l[i] < l[i + 1]:
#        print(l[i], l[i + 1])  # This will raise an IndexError on the last iteration
# Corrected version to avoid IndexError
for i in range(len(l) - 1):
    if l[i] < l[i + 1]:
        continue  # Continue to the next iteration
    else:
        print("not sorted", l[i], l[i + 1])
        break  # Exit the loop if the condition is not met
else:
    print("The list is sorted in ascending order.")# Print a message if the loop completes without finding any unsorted pairs




list1 = range(100, 110)
print('index of elem 105 is:', list1.index(105))  # This will print the index of the element 105 in the list which is 5