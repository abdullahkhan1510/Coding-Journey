def contains_duplicate(nums):
    counts = {}
    for num in nums:
        if num in counts:
            return True
        else:
            counts[num] = 1
    return False

print(contains_duplicate([1,2,3,4,1]))