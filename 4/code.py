# load, read and get the numbers from the file
file = open("input.txt", "r", encoding="utf-8")
content = file.read().strip().replace("\n", "")
# barcodes = content.splitlines()
barcode = content

from collections import Counter
tot_intructions = 0

#print(barcode)

print('current tot instruct', tot_intructions)

unique_chars = set(barcode) - {'?'}


if len(unique_chars) == 0:
    print('only ?')
    tot_intructions += 1

elif len(unique_chars) == 1:
    print('only one unique instruction')
    tot_intructions += 1

else:
    print('multiple unique instructions')
    barcode_count = Counter(barcode)
    unique_count = Counter(unique_chars)
    lenght = len(unique_count)
    #print('lenght',lenght)

    """
    for letter in unique_chars:
        new_barcode.append(letter)
    """
    # while minimizar el lenght siendo la combo valida
    valid = 0
    while not valid:
        groups = {}

        for i, char in enumerate(barcode):
            position = i % lenght

            if position not in groups:
                groups[position] = []

            groups[position].append(char)

        valid = 1
        for position, chars in groups.items():
            unique_chars_group = set(chars) - {'?'}
            if len(unique_chars_group) > 1:
                valid = 0     
        #print(groups)
        #print('valid', valid)
        if not valid:
            lenght += 1    

    tot_intructions += lenght

print('total instructions', tot_intructions)
file.close()
"""
from collections import Counter
tot_intructions = 0
for barcode in barcodes:
    print(barcode)

    print('current tot instruct', tot_intructions)

    unique_chars = set(barcode) - {'?'}


    if len(unique_chars) == 0:
        print('only ?')
        tot_intructions += 1

    elif len(unique_chars) == 1:
        print('only one unique instruction')
        tot_intructions += 1

    else:
        print('multiple unique instructions')
        barcode_count = Counter(barcode)
        unique_count = Counter(unique_chars)
        lenght = len(unique_count)
        print('lenght',lenght)
  
        
        for letter in unique_chars:
            new_barcode.append(letter)
    
        # while minimizar el lenght siendo la combo valida
        valid = 0
        while not valid:
            groups = {}

            for i, char in enumerate(barcode):
                position = i % lenght

                if position not in groups:
                    groups[position] = []

                groups[position].append(char)

            valid = 1
            for position, chars in groups.items():
                unique_chars_group = set(chars) - {'?'}
                if len(unique_chars_group) > 1:
                    valid = 0     
            print(groups)
            print('valid', valid)
            if not valid:
                lenght += 1    

        tot_intructions += lenght

print('total instructions', tot_intructions)
file.close()
"""