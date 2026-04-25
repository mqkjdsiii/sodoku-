from pprint import pprint

def find_next_empty(puzzle):
    # find the next row, col on the puzzle that's not filled yet --> rep with -1
    # RETURN ROW, col tuple (or (None, None) if there is none)

    for r in range(9):
        for c in range(9):
            if puzzle[r][c] == -1:
                return r, c
    return None, None

# keep in mind that we are using 0-8 for our indices
def is_valid(puzzle, guess, row, col):
    # check row
    row_vals = puzzle[row]
    if guess in row_vals:
        return False

    # check column
    col_vals = [puzzle[i][col] for i in range(9)]
    if guess in col_vals:
        return False

    # check 3x3 square
    row_start = (row // 3) * 3
    col_start = (col // 3) * 3

    for r in range(row_start, row_start + 3):
        for c in range(col_start, col_start + 3):
            if puzzle[r][c] == guess:
                return False

    return True

def solve_sudoku(puzzle):
    # solve sudoku using backtracking!

    row, col = find_next_empty(puzzle)
    # step1: if there's nowhere left, then we're done because we only allowed valid inputs
    if row is None:
        return True
    # step2: try guesses
    for guess in range(1, 10):
        if is_valid(puzzle, guess, row, col):
            puzzle[row][col] = guess
            if solve_sudoku(puzzle):
                return True
            # backtrack
            puzzle[row][col] = -1
    # no valid number found, trigger backtracking
    return False

if __name__ == '__main__':
    example_board = [
        [3, 9, -1,   -1, 5, -1,   -1, -1, -1],
        [-1, -1, -1,   2, -1, -1,   -1, -1, 5],
        [-1, -1, -1,   7, 1, 9,   -1, 8, -1],

        [-1, 5, -1,   -1, 6, 8,   -1, -1, -1],
        [2, -1, 6,   -1, -1, 3,   -1, -1, -1],
        [-1, -1, -1,   -1, -1, -1,   -1, -1, 4],

        [5, -1, -1,   -1, -1, -1,   -1, -1, -1],
        [6, 7, -1,   1, -1, 5,   -1, 4, -1],
        [1, -1, 9,   -1, -1, -1,   2, -1, -1]
    ]
    solved = solve_sudoku(example_board)
    print(solved)
    pprint(example_board)