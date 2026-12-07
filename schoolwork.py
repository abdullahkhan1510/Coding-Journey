marks = [
    [75, 82, 91],
    [65, 72, 58],
    [90, 95, 88],
    [45, 62, 53]
]
coltotals = []
avgs = []
for col in range(len(marks[0])):
    total = 0
    for row in range(len(marks)):
        num = marks[row][col]
        total += num
    avg = total/4
    avgs.append(avg)
lowestexam = avgs[0]
lowestexamindex = 0
for i in range(len(avgs)):
    if avgs[i] < lowestexam:
        lowestexam = avgs[i]
        lowestexamindex = i
for i in range(0,len(avgs)):
    print(f"Exam {i} average: {avgs[i]}")

print(f"Lowest average: {lowestexam}")
print(f"Exam index: {lowestexamindex}")