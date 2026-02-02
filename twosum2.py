def twoSum(numbers: list[int], target: int) -> list[int]:

    left = 0
    right = len(numbers)-1

    while left<right:
        s = numbers[left]+numbers[right]
        if s==target:
            return [left+1, right+1]
        elif s<target:
            left = left + 1
        else:
            right = right - 1



print(twoSum([2,7,11,15], 9))