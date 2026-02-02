def sortcheck(nums: list[int]):
    for i in range(1, len(nums)):
        if nums[i]<=nums[i-1]:
            return True
        
        return False
print(sortcheck([2,1,3,5,4]))