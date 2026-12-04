# load, read and get the numbers from the file
file = open("input.txt", "r", encoding="utf-8")
content = file.read().strip()
orders = list(content)

# create a sequence
sequence = "roygbv"
length = 20000
map = [sequence[i % len(sequence)] for i in range(length)]

# Go through the vector
steps = -1
j = 0
#orders = ['v', 'b', 'g', 'y', 'o', 'r']
for i, order in enumerate(orders):
    while j < len(map):
        if order != map[j]:
            steps += 1
            j += 1
        else:
            break
    steps += 1
    j += 1
    
# print and close
print(orders[-3:])
print(len(orders))
print('total steps', steps)
file.close()
