def search_insert(numbers, target):
    if target in numbers: 
        for i in range(0,len(numbers)):
            if numbers[i] == target:
                return i
    else:
        
        for i in range(0,len(numbers)):
            if target > numbers[len(numbers)-1]:
                return len(numbers)
            elif target>numbers[i]:
                pass
            else:
                return i
    return 0
print(search_insert([1, 3, 5, 6],4))
