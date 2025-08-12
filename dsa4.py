def spiral_traversal(matrix, n):
    
    start_row, end_row = 0, n - 1
    start_col, end_col = 0, n - 1
    result = []

    while start_row <= end_row and start_col <= end_col:

        for i in range(start_col, end_col + 1):
            result.append(matrix[start_row][i])
            
        start_row += 1
        for i in range(start_row, end_row + 1):
            result.append(matrix[i][end_col])
            
        end_col -= 1
        if start_row <= end_row:
            for i in range(end_col, start_col -1, -1):
                result.append(matrix[end_row][i])
                
            end_row -= 1
        if start_col <= end_col:
            for i in range(end_row, start_row - 1, -1):
                result.append(matrix[i][start_col])
                
            start_col += 1

    return result

n = int(input("Enter the size of the matrix (n x n): "))    
matrix = []
print("Enter the Matrix row-wise:")
for row in range(n):
    row = list(map(int, input().split()))
    matrix.append(row)
spiral_order = spiral_traversal(matrix, n)
print("\nSpiral Order Traversal:")
print(spiral_order)