def two_sum(numbers, target):
    seen = {}
    for i in range(len(numbers)):
        numneeded = target-numbers[i]
        if numneeded in seen:
            return [seen[numneeded],i]
        seen[numbers[i]] = i
    return None