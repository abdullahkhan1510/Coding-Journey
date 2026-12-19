# a is 97, z is 122
countnew = 0
counts = []
text = input("Enter some text: ").lower()
for i in range(97,123):
    count = 0
    for letter in text:
        if letter == chr(i):
            count = count+1
    counts.append(count)
    
maxcount = counts[1]
maxcounti = 0
for i in range(len(counts)):
    if counts[i] > maxcount:
        maxcount = counts[i]

for i in range(0,26):
    if maxcount == counts[i]:
        countnew += 1
        maxcounti = i
maxcounti = maxcounti+97
lett = chr(maxcounti)
print(f"{lett} is the most frequent letter. It appears {maxcount} times.")