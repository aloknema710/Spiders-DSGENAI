def nthlargesmall(nums,k):
    nums.sort()
    # ans = 0
    count = 1
    prevmax = nums[-1]
    for i in range(len(nums)-1,-1,-1):
        if(nums[i]!=prevmax):
            prevmax = nums[i]
            count += 1
        if count == k:
            # ans = nums[i]
            return nums[i]
        
nums = [3,2,3,1,2,4,5,5,6]
# nums = [1,2,2,3,3,4,5,5,6]
k = 4

print(nthlargesmall(nums,k))