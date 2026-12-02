def adjacent_check(grid, r, c):
    """Checks for adjacent 1"""
    if r == 0:
        if grid [r+1][c] == 1:
            return False
    elif r  == len(grid) - 1:
        if grid [r-1][c] == 1:
            return False
    else:
        if grid [r-1][c] == 1 or grid [r+1][c] == 1:
            return False
    
    if c == 0:
        if grid[r][c+1] == 1:
            return False
    elif c == len(grid[0]) - 1:
        if grid[r][c-1] == 1:
            return False
    else:
        if grid[r][c+1] == 1 or grid[r][c-1] == 1:
            return False 
    
    return True
        
       


def can_place(grid, r, c):
    """ Return True if a 1 can be placed at (r, c)"""
    
    #checks whether the position is in the grid
    if r > (len(grid) - 1) or c > (len(grid[0]) - 1):
        return False
    #checks for negative entries
    elif r < 0 or c < 0:
        return False
    #checks if cell is empty
    if grid[r][c] != 0:
        return False
    #checks for adjacent 1
    if not adjacent_check(grid, r, c):
        return False
        
    return True    
