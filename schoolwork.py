stack = [None]*5
first = 0

def push(item):
    global stack,first
    if first == 5:
        print("Stack overflow")
    else:
        stack[first] = item
        first = first+1
        return True

def pop():
    global stack, first
    if first == 0:
        print("Stack underflow")
    else:
        first -= 1
        item = stack[first]
        return item
push(2)
push(4)
push(6)
push(8)
push(10)
push(12)

print(pop())
print(pop())