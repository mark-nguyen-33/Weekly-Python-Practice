# Problem: Write a function count_islands(grid) that takes a 2D list of 0s (water) and 1s (land) and returns the number of islands. 
# An island is a group of 1s connected horizontally or vertically. Diagonal neighbors do not connect.

def count_islands(grid : list[list[int]]) -> int:
    # Variables
    islands : int = 0
    island_chain : set[tuple[int, int]] = set() # List of locations to check for land without increasing island count
    remaining_locations : set[tuple[int,int]] = set() # List of remaining locations to check
    # Helper Functions
    # Removes the location from remaining_locations and if it is land adds all adjacent locations to island_chain
    def check(row : int, column : int): 
        remaining_locations.discard((row,column))
        if grid[row][column] == 1:
            if (row + 1, column) in remaining_locations: island_chain.add((row + 1, column))
            if (row - 1, column) in remaining_locations: island_chain.add((row - 1, column))
            if (row, column + 1) in remaining_locations: island_chain.add((row, column + 1))
            if (row, column - 1) in remaining_locations: island_chain.add((row, column - 1))
    # Function Core
    # Fills in remaining_locations with all (row, column) tuples
    for r in range(len(grid)): 
        for c in range(len(grid[r])): remaining_locations.add((r,c))
    # Checks an abitary remaining location increasing island count if it is land
    while len(remaining_locations) > 0:
        row, column = remaining_locations.pop()
        if grid[row][column] == 1: 
            islands += 1
            check(row, column)
        # Iterates through connected locations and checks them without increasing island count
        while len(island_chain) > 0: 
            row, column = island_chain.pop()
            check(row, column)
    return islands

def max_island_area(grid : list[list[int]]) -> int:
    # Variables
    max_area : int = 0
    current_area : int = 0
    island_chain : set[tuple[int, int]] = set() # List of locations to check for land without increasing island count
    remaining_locations : set[tuple[int,int]] = set() # List of remaining locations to check
    # Helper Functions
    # Removes the location and if it is land increments area and adds all adjacent locations to island_chain
    def check(row : int, column : int): 
        nonlocal current_area
        remaining_locations.discard((row,column))
        if grid[row][column] == 1:
            current_area += 1
            if (row + 1, column) in remaining_locations: island_chain.add((row + 1, column))
            if (row - 1, column) in remaining_locations: island_chain.add((row - 1, column))
            if (row, column + 1) in remaining_locations: island_chain.add((row, column + 1))
            if (row, column - 1) in remaining_locations: island_chain.add((row, column - 1))
    # Function Core
    # Fills in remaining_locations with all (row, column) tuples
    for r in range(len(grid)): 
        for c in range(len(grid[r])): remaining_locations.add((r,c))
    # Checks an abitary remaining location
    while len(remaining_locations) > 0:
        row, column = remaining_locations.pop()
        if grid[row][column] == 1: 
            check(row, column)
        # Iterates through connected locations and checks them
        while len(island_chain) > 0: 
            row, column = island_chain.pop()
            check(row, column)
        max_area = max(max_area, current_area)
        current_area = 0
    return max_area


print("Spec examples")
print(count_islands([[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]), "expected 3")
print(count_islands([[1, 1, 1], 
                     [0, 1, 0], 
                     [1, 1, 1]]), "expected 1")
print(count_islands([[1, 0, 1], [0, 1, 0], [1, 0, 1]]), "expected 5")
print(count_islands([]), "expected 0")
print(count_islands([[0, 0], [0, 0]]), "expected 0")

print("Edge cases")
print(count_islands([[]]), "expected 0")
print(count_islands([[1]]), "expected 1")
print(count_islands([[0]]), "expected 0")
print(count_islands([[1, 1], [1, 1]]), "expected 1")
print(count_islands([[1, 0, 1, 0, 1]]), "expected 3")
print(count_islands([[1], [0], [1]]), "expected 2")
print(count_islands([[1, 1, 1, 1, 1],
                     [0, 0, 0, 0, 1],
                     [1, 1, 1, 0, 1],
                     [1, 0, 1, 0, 1],
                     [1, 0, 1, 1, 1]]), "expected 1")   # winding island

print("Large input (watch for recursion limits and slowness)")
print(count_islands([[1] * 300 for _ in range(300)]), "expected 1")

print("Original grid is unchanged")
original = [[1, 1, 0], [0, 0, 1], [1, 0, 1]]
count_islands(original)
print(original, "expected [[1, 1, 0], [0, 0, 1], [1, 0, 1]]")

print("Bonus: max_island_area")
print(max_island_area([[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 1]]), "expected 4")
print(max_island_area([[1, 1, 1], [0, 1, 0], [1, 1, 1]]), "expected 7")
print(max_island_area([[1, 0, 1], [0, 1, 0], [1, 0, 1]]), "expected 1")
print(max_island_area([]), "expected 0")
print(max_island_area([[0]]), "expected 0")
print(max_island_area([[1, 1, 1, 1, 1],
                       [0, 0, 0, 0, 1],
                       [1, 1, 1, 0, 1],
                       [1, 0, 1, 0, 1],
                       [1, 0, 1, 1, 1]]), "expected 17")
print(max_island_area([[1] * 300 for _ in range(300)]), "expected 90000")