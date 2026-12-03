QueueData = [None] * 20
QueueTail = -1
QueueHead = -1


def Enqueue(Item):
    global QueueData, QueueHead, QueueTail
    if QueueTail < 19:
        if QueueHead == -1:
            QueueHead = 0
        QueueTail += 1
        QueueData[QueueTail] = Item
        return True
    else:
        return False


def Dequeue():
    global QueueTail, QueueHead, QueueData
    if QueueHead == -1 or QueueHead > QueueTail:
        return "Empty"
    else:
        item = QueueData[QueueHead]
        QueueHead += 1
        if QueueHead > QueueTail:
            QueueHead = -1
            QueueTail = -1
        return item


def CalculateCheckDigit(SixDigits):
    if len(SixDigits) != 7:
        return "False"
    for i in range(6):
        if not SixDigits[i].isdigit():
            return "False"
    sum1 = int(SixDigits[0]) + int(SixDigits[2]) + int(SixDigits[4])
    sum2 = int(SixDigits[1]) * 3 + int(SixDigits[3]) * 3 + int(SixDigits[5]) * 3
    sumtotal = sum1 + sum2
    num = sumtotal % 10
    if num == 10:
        num = "X"
    return str(num)


def StoreItems():
    invcount = 0
    for i in range(10):
        code = input("Enter code: ")
        val = CalculateCheckDigit(code)
        if val != "False" and val == code[6]:
            if Enqueue(code):
                print("Item stored")
            else:
                print("Queue is full")
        else:
            invcount += 1
    print(f"Number of invalid items: {invcount}")
    return invcount


StoreItems()
print(Dequeue())