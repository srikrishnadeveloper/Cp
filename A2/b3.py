def back(r,c,i):
    if i==len(word):
        return True
    if(r<0 or c<0 or r>=row or c>=col or word[i]!=grid[r][c]or (r,c) in path):
        return False
    path.add((r,c))
    found = (
        back(r+1,c,i+1)or
        back(r-1,c,i+1)or
        back(r,c+1,i+1)or
        back(r,c-1,i+1)
    )
    path.remove((r,c))
    return found
def solution():
    for r in range(row):
        for c in range(col):
            if back(r,c,0):
                return True
    return False
path=set()
word=input("enter the word")    
grid = [
    ['A','B','C','E'],
    ['S','F','C','S'],
    ['A','D','E','E']
]
row =3
col =4
print()
if solution():
    print('yes')
else:
    print('no')    









# def back(r,c,i):
#     if i==len(word):
#         return True
#     if( r<0 or c<0 or r>=row or c>=col or word[i]!=grid[r][c] or (r,c) in path):
#         return False
    
#     path.add((r,c))
#     found=(back(r+1,c,i+1) or back(r-1,c,i+1) or back(r,c-1,i+1) or back(r,c+1,i+1))
#     path.remove((r,c))
#     return found
    
# def solution():
#     for r in range(row):
#         for c in range(col):
#             if back(r,c,0):return True
#     return False
# row=3
# col=4
# grid = [
#     ['A','B','C','E'],
#     ['S','F','C','S'],
#     ['A','D','E','E']
# ]
# path=set()

# word=input("Enter the Word:")

# if solution():
#     print("yes")
# else:
#     print("no")
