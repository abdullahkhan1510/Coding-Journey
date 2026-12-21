numbers = [4,10,9,8,7,19,14,19]
def second_largest(numbers):
    temp = 0
    largest  = float("-inf")
    second_largest = float("-inf")
    for i in range(len(numbers)):
        if numbers[i]>largest:
            temp = largest
            largest = numbers[i]
            second_largest = temp
        elif numbers[i]>second_largest and numbers[i] != largest:
            second_largest = numbers[i]
    
    if second_largest == float("-inf"):
        return None
    else: 
        return second_largest
print(second_largest(numbers))