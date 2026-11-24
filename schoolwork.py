def ReadProductIDs():
    codes = []
    in_file = open("products.txt", "r")
    line = in_file.readline()
    while line != "":
        code = line.strip()
        if code == None:
            break
        else:
            codes.append(int(code))
        line = in_file.readline()
    in_file.close()
    return codes


def BinarySearch(data,target):
    right = len(data)-1
    left = 0
    while left <= right:
        mid = (right+left) // 2
        if data[mid] > target:
            right = mid-1
        elif data[mid] < target:
            left = mid+1
        elif data[mid] == target:
            return mid
    return -1