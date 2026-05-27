'''
    Insertion sort is unique algo.. which sorts large amount of data in list
    In this we consider given list into 2 types like sorted list and unsorted list
    In the beginning sortedlist contains 1 element and unsorted contains n
    comparing 1 elem from unsorted list with last elem.. from sorted
'''


def insertion_sort(l):
    k = 1
    for i in range(1,len(l)):
        key = l[i]
        j = i-1
        while j >= 0 and l[j] > key:
            l[j+1] = l[j]
            j = j - 1
