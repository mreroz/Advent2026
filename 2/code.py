# load, read and get the numbers from the file
file = open("input.txt", "r", encoding="utf-8")
content = file.read().strip()
orders = list(content)
"""
from collections import Counter

# Define priority
priority = "rvobyg"

# Count occurrences
counts = Counter(orders)

# Rearrange orders according to priority
new_orders = []
for letter in priority:
    new_orders.extend([letter] * counts[letter])

print(new_orders)
"""
from collections import Counter

sequence = "roygbv"
positions = {c: i for i, c in enumerate(sequence)}
counts = Counter(orders)

new_orders = []
previous = "v"

while counts:
    best = max(
        counts,
        key=lambda x: (positions[x] - positions[previous]) % 6 or 6
    )

    new_orders.append(best)
    counts[best] -= 1

    if counts[best] == 0:
        del counts[best]

    previous = best

print("Optimized:", ''.join(new_orders))

# create a sequence
sequence = "roygbv"
length = 20000
map = [sequence[i % len(sequence)] for i in range(length)]

# Go through the vector
if new_orders[0]=='r':
    steps = 5
else:
    steps = 0
j = 0
i = 0
#orders = ['v', 'b', 'g', 'y', 'o', 'r']
for i, order in enumerate(new_orders):
    while j < len(map):
        if order != map[j]:
            steps += 1
            j += 1
        else:
            break
    steps += 1
    j += 1
    
# print and close
#print(orders[-3:])
#print(len(orders))
print('total steps', steps)
file.close()
