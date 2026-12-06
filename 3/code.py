# load, read and get the numbers from the file
with open("input.txt", "r", encoding="utf-8") as file:
    matrix = [list(line.strip()) for line in file]
"""
print(matrix)

complete = 0
tot_squares = 0
square_found = 0

for i in range(len(matrix)):
    for j in range(len(matrix[0])):
        if matrix[i][j] == '#':
            complete = 0
            i_sp = i
            j_sp = j 
            while complete != 1:
                match square_found:
                    case 0:
                        square_found = 1
                        square_vtx_1_i = i
                        square_vtx_1_j = j
                        j += 1
                    case 1:
                        if j >= len(matrix[0]):
                            complete = 1
                            square_found = 0
                            break
                        elif matrix[i][j] == '#':
                            square_found = 2
                            square_vtx_2_i = i
                            square_vtx_2_j = j
                        else:
                            j += 1
                    case 2:
                        square_vtx_3_i = square_vtx_1_i + (square_vtx_2_j - square_vtx_1_j)
                        if square_vtx_3_i >= len(matrix):
                            complete = 1
                            square_found = 0
                            break
                        elif matrix[square_vtx_3_i][square_vtx_1_j] == '#':
                            square_found = 3
                        else: 
                            square_found = 1
                            break

                    case 3:
                        if matrix[square_vtx_3_i][square_vtx_2_j] == '#':
                            complete = 1
                            tot_squares += 1
                            square_found = 0
                        else:
                            # no other vertex found in the same line
                            square_found = 1
                            break
            i = i_sp
            j = j_sp
"""
rows = len(matrix)
cols = len(matrix[0])
tot_squares = 0

for i in range(rows):
    for j in range(cols):

        if matrix[i][j] == '#':
            for k in range(j + 1, cols):
                if matrix[i][k] == '#':
                    size = k - j

                    if i + size >= rows:
                        continue
                    if matrix[i + size][j] == '#' and matrix[i + size][k] == '#':
                        tot_squares += 1

print(tot_squares)
file.close()
