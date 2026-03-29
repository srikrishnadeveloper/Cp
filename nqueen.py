#    0   1   2   3
# 0 [ ] [ ] [Q] [ ]
# 1 [ ] [ ] [ ] [ ]
# 2 [ ] [X] [ ] [ ]
# 3 [ ] [ ] [ ] [ ]

def solve_n_queens(n):
    board = [[0 for _ in range(n)] for _ in range(n)]

    def is_safe(row, col):
        # Check column
        for i in range(row):
            if board[i][col] == 1:
                return False

        # Check left diagonal
        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == 1:
                return False
            i -= 1
            j -= 1

        # Check right diagonal
        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == 1:
                return False
            i -= 1
            j += 1

        return True


    def backtrack(row):
        if row == n:
            for r in board:
                print(r)
            print()
            return

        for col in range(n):
            if is_safe(row, col):
                board[row][col] = 1
                backtrack(row + 1)
                board[row][col] = 0  # backtrack

    backtrack(0)


# Sample Input
solve_n_queens(4)
