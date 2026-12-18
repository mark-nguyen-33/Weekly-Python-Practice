# Problem: Write a function spiral_order(matrix) that takes a 2D list (rows of equal length) 
# and returns all of its elements in clockwise spiral order, starting at the top-left corner and moving right first.

def spiral_order(matrix : list[list]) -> list:
    # Variables Used
    input : list[list] = []
    for row in matrix: input.append(row.copy())
    output : list = []
    current_row : int = 0
    current_column : int = 0
    # Helper Functions
    def is_open_slot(row : int, column : int) -> bool:
        if row >= len(input) or row < 0: return False # Out of bounds row
        if column >= len(input[row]) or column < 0: return False # Out of bounds column
        if input[row][column] is None: return False
        return True
    def move_and_close(new_row : int, new_column : int):
        nonlocal input
        nonlocal current_row
        nonlocal current_column
        output.append(input[current_row][current_column])
        input[current_row][current_column] = None
        current_row = new_row
        current_column = new_column
    # Function Core
    while is_open_slot(current_row, current_column):
        while is_open_slot(current_row, current_column + 1): move_and_close(current_row, current_column + 1)
        while is_open_slot(current_row + 1, current_column): move_and_close(current_row + 1, current_column)
        while is_open_slot(current_row, current_column - 1): move_and_close(current_row, current_column - 1)
        while is_open_slot(current_row - 1, current_column): move_and_close(current_row - 1, current_column)
        if not is_open_slot(current_row, current_column + 1): move_and_close(current_row, current_column)
    return output

def spiral_fill(n : int) -> list[list[int]]:
    # Variables Used
    output = []
    for i in range(n): output.append([-1 for _ in range(n)])
    current_row : int = 0
    current_column : int = 0
    current_num : int = 1
    # Helper Functions
    def is_open_slot(row : int, column : int) -> bool:
        if row >= len(output) or row < 0: return False # Out of bounds row
        if column >= len(output[row]) or column < 0: return False # Out of bounds column
        if output[row][column] == -1: return True
        return False
    def insert_and_move(new_row : int, new_column : int):
        nonlocal current_num
        nonlocal current_row
        nonlocal current_column
        nonlocal output
        output[current_row][current_column] = current_num
        current_row = new_row
        current_column = new_column
        current_num += 1
    # Function Core
    while is_open_slot(current_row, current_column):
        while is_open_slot(current_row, current_column + 1): insert_and_move(current_row, current_column + 1)
        while is_open_slot(current_row + 1, current_column): insert_and_move(current_row + 1, current_column)
        while is_open_slot(current_row, current_column - 1): insert_and_move(current_row, current_column - 1)
        while is_open_slot(current_row - 1, current_column): insert_and_move(current_row - 1, current_column)
        if not is_open_slot(current_row, current_column + 1): insert_and_move(current_row, current_column)
    return output


print("Spec examples")
print(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), "expected [1, 2, 3, 6, 9, 8, 7, 4, 5]")
print(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]), "expected [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]")
print(spiral_order([[1, 2], [3, 4]]), "expected [1, 2, 4, 3]")
print(spiral_order([[1, 2, 3]]), "expected [1, 2, 3]")
print(spiral_order([[1], [2], [3]]), "expected [1, 2, 3]")
print(spiral_order([]), "expected []")

print("Edge cases")
print(spiral_order([[1]]), "expected [1]")
print(spiral_order([[1, 2], [3, 4], [5, 6]]), "expected [1, 2, 4, 6, 5, 3]")
print(spiral_order([[1, 2, 3], [4, 5, 6]]), "expected [1, 2, 3, 6, 5, 4]")
print(spiral_order([[1, 2], [3, 4], [5, 6], [7, 8]]), "expected [1, 2, 4, 6, 8, 7, 5, 3]")
print(spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]), "expected [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]")
print(spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]), "expected [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]")

print("Original matrix is unchanged")
original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
spiral_order(original)
print(original, "expected [[1, 2, 3], [4, 5, 6], [7, 8, 9]]")

print("Bonus: spiral_fill")
print(spiral_fill(0), "expected []")
print(spiral_fill(1), "expected [[1]]")
print(spiral_fill(2), "expected [[1, 2], [4, 3]]")
print(spiral_fill(3), "expected [[1, 2, 3], [8, 9, 4], [7, 6, 5]]")
print(spiral_fill(4), "expected [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]")