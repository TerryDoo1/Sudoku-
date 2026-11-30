def transpose(grid):
    """each (i,j) entry is mapped to (j, i)"""
    return [[grid[j][i] for j in range(len(grid[0]))] for i in range(len(grid))]

grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [10, 11, 12]
    ]

for i in range(len(transpose(grid))):
    print(transpose(grid)[i])
