matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

matrix[0][1] = 20  # update value at row 0, column 1
print(matrix[0][1])  # print updated value

# loop through 2D list
for row in matrix:
    for item in row:
        print(item)  # print each element