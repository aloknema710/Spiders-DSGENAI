import math

'''
    Bucket Sort: It is a unique sorting technique used to sort huge number of elems..
                this algorithm takes extra time and space 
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

def bucketSort(l):
    # find total buckets to create

    total_buckets = round(math.sqrt(len(l)))

    #create total buckets in the form of nested list
    buckets = []
    for i in range(total_buckets):
        buckets.append([])
    print(buckets)

    #iterating through each elem and inserting it to respective bucket
    max_ele = max(l)
    for i in l:
        idx = math.ceil(((total_buckets * i))/max_ele)
        print(idx)
        buckets[idx-1].append(i)
    print(buckets)


    # sorting each bucket
    for i in buckets:
        bubblesort(i)
    print(buckets)

    # Merging All

    # array = []
    # for i in buckets:
    #     array.extend(i)
    # print(array)

    k = 0
    for i in range(total_buckets):
        for j in range(len(buckets[i])):
            l[k] = buckets[i][j]
            k = k + 1


l = [9,8,7,3,2,1,6,5,4,11,22,33,19,20,10,23,56,12,27,34,45,18]
print('before sorting ->',l)
bucketSort(l)
print('After sorting ->',l)
