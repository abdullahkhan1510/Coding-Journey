def missing_number(numbers):
    nums1 = set()
    for number in numbers:
        nums1.add(number)
    num2 = set()
    for number in range(0,len(numbers)+1):
        num2.add(number)
    for number in num2:
        if number in nums1:
            pass
        else:
            return number
print(missing_number([0,1,3,4]))