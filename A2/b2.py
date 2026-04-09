def safe(row,col):
    for c in range(col):
        if board[row][c]=='Q':
            return False
    c,r=col,row
    while r>=0 and c>=0:
        if board[r][c]=='Q':
            return False
        r-=1
        c-=1
    while r<n and c>=0: #should be r<n not ==
        if board[r][c]=='Q':
            return False
        r+=1
        c-=1
    return True
def backtrack(col):
    if col==n: # not len n
        res.append(["".join(row) for row in board])
        return
    for row in range(n):
        if safe(row,col):
            board[row][col]='Q'
            backtrack(col+1)
            board[row][col]='.'
n=4
board = [['.'for _ in range(n)]for _ in range(n)]
res=[]
backtrack(0)
for soltuion in res:
    for row in soltuion:
        print(row)
    print()
    
