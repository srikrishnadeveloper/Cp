def safe(row,col):
    for c in range(col):
        if board[row][c]=='Q':
            return False 
    
    r,c=row,col
    while r>=0 and c >=0:
        if board[r][c]=="Q":
            return False
        row-=1  
        col-=1
    while r<=n and c>=0:
        if board[r][c]=="Q":
            return False
        row+=1
        col-=1
    return True

def backtrack(col):
    if col==n:
        res.append(['.'.join(row)for row in range(row)])
        return res
    for r in range (n):
        if safe(row,col):
            board[row][col]="Q"
            backtrack(col+1)
            board[row][col]='.'

n=4
board=[['.'for _ in range(n)] for _ in range(n)]
row = n
col = n
res = []
backtrack(0)
for solution in res:
    for row in solution:
            print(row)
    print()



        


















# def safe(row, col):
#     # Check left side of the row
#     for c in range(col):
#         if board[row][c] == 'Q':
#             return False

#     # Check upper-left diagonal
#     r, c = row, col
#     while r >= 0 and c >= 0:
#         if board[r][c] == 'Q':
#             return False
#         r -= 1
#         c -= 1

#     # Check lower-left diagonal
#     r, c = row, col
#     while r < n and c >= 0:
#         if board[r][c] == 'Q':
#             return False
#         r += 1
#         c -= 1
#     return True
# def backtrack(col):
#     if col == n:
#         res.append([" ".join(row) for row in board])
#         return
#     for row in range(n):
#         if safe(row, col):
#             board[row][col] = 'Q'
#             backtrack(col + 1)
#             board[row][col] = '.'
# # Input
# n = 4
# board = [['.' for _ in range(n)] for _ in range(n)]
# res = []

# backtrack(0)

# # Output
# for solution in res:
#     for row in solution:
#         print(row)
#     print()
