def input_matrix(rows,cols):
    matrix = []
    print(f"Enter the elements for a {rows}x{cols} matrix:")
    for i in range(rows):
        row = list(map(int, input(f"Enter row {i+1} (space-separated values):").split()))
        matrix.append(row)
    return matrix

def add_matrices(matrix1, matrix2):
    result = []
    for i in range(len(matrix1)):
        row = []
        for j in range(len(matrix1[0])):
            row.append(matrix1[i][j]+matrix2[i][j])
        result.append(row)
    return result

rows = int(input("Enter the number of rows:"))
cols = int(input("Enter the number of columns:"))

print("Matrix 1:")
matrix1 = input_matrix(rows,cols)
print("\nMatrix 2:")
matrix2 = input_matrix(rows, cols)
result = add_matrices(matrix1, matrix2)
print("\nMatrix 1:")
for row in matrix1:
    print(row)

print("\nResult of Matrix Addition:")
for row in result:
    print(row)