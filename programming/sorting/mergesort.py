'''
    Best Example of Divide and conquer algorithm
    In this we need to divide the list into 2 parts and consider it as left_half and right half
    both halfs start dividing into another 2 halfs recursively until it cannot be divided into another code.

    Start Merging left and right halfs of element by comparing left elem > right element, if it is true swap elems..
    this process it takes place for all the elements.
'''


def merge_sort(l):
    if len(l) > 1:
        mid = len(l)//2
        left_half = l[:mid]
        right_half = l[mid:]
        print(left_half)
        print(right_half)
        print()
        merge_sort(left_half)
        merge_sort(right_half)


        # Merging the list
        i = 0
        j = 0
        k = 0

        while i < len(left_half) and j < len(right_half):
            if left_half[i] > right_half[j]:
                l[k] = right_half[j]
                j = j + 1

            else:
                l[k] = left_half[i]
                i = i + 1

            k = k + 1

        while i < len(left_half):
            l[k] = left_half[i]
            i = i + 1
            k = k + 1
        while j < len(right_half):
            l[k] = right_half[j]
            j = j + 1
            k = k + 1

l = [5,6,9,1,2,3,3,4,6,7,9,7,4,3]
merge_sort(l)
print(l)