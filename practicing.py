def most_freq(nums):
    counts = {}
    for i in range(len(nums)):
        if nums[i] in counts:
            counts[nums[i]]+=1
        else:
            counts[nums[i]] = 1
    max_freq = 0
    max_frequent = 0
    for val in counts:
        if counts[val]>max_freq:
            max_freq = counts[val]
            max_frequent = val
    return max_frequent
nums = [5, 5, 3, 3, 3]
print(most_freq(nums))