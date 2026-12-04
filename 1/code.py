# load, read and get the numbers from the file
file = open("input.txt", "r", encoding="utf-8")
content = file.read()
numbers = [int(x) for x in content.split()]

# find and sort the freq of all the numbers
freq = {}
for number in numbers:
    if number in freq:
        freq[number] += 1
    else:
        freq[number] = 1

sorted_numbers = sorted(freq.items(), key=lambda x: x[1])

# pt.1 - select the top 3 most common and multiply
top3_tuple = sorted_numbers[-3:]
top3_numbers = [x[0] for x in top3_tuple]

tot = 1
for n in top3_numbers:
    tot *= n

print('top common', tot)

# part 2 - find and multiply the 3 least numbers
least3_tuple = sorted_numbers[:3]
least3_numbers = [x[0] for x in least3_tuple]

tot_2 = 1
for n in least3_numbers:
    tot_2 *= n

print('least common', tot_2)

file.close()
