'''
    Sorting is an Algo Used to rearrange the elements either in ascending or descending order,
    Each Sorting Technique has it's own importance while arranging the elements of higher order and lower order.

    Bubble/Sinking Sort-
    Take 2 variables i and j, when i pointing to 1st index j should always points to it's next index
    check if l[i] > l[j], if it is swap both

    Selection Sort-
    In this find the min.. elem.. in the list and need to swap with the ith elem..
    find the min elem.. in each iteration, while coming out of the inner loop
    perform swapping.

    Take 2 Var's i and j
    consider min. element from i index where i is pointing that'll be considered as a min elem.
    select min.. elem in the list,swap with ith elem.
'''

def bubblesort(l):
    for i in range(len(l)):
        j = len(l) - 1
        # for j in range(i+1,len(l)):
        #     if l[i] > l[j]:
        #         temp = l[j]
        #         l[j] = l[i]
        #         l[i] = temp
        #         # l[i],l[j] = l[j],l[i]

        while j>=i :
            if l[j] < l[i]:
                l[j],l[i] = l[i],l[j]
            j = j - 1


def selectionsort(l):
    for i in range(len(l)):
        min_ele = i
        for j in range(i+1,len(l)):
            if l[min_ele] > l[j]:
                min_ele = j
        
        l[min_ele],l[i] = l[i],l[min_ele]


l = [5,3,8,4,2,1,6,7,-3,10,-2]
# l.sort()
print("Before Sorting ->",l)
# bubblesort(l)
selectionsort(l)
print("After Sorting ->",l)