# def subset(arr,curr,index):
#     if index==len(arr):
#         print(curr)
#         return
#     subset(arr,curr,index+1)
#     curr.append(arr[index])
#     subset(arr,curr,index+1)
#     curr.pop()
# arr = ['A','M','M','A']
# subset(arr,[],0)



# def safe(row,col):
#     for c in range(col):
#         if board[row][c]=='Q':
#             return False
#     r,c=row,col
#     while r>=0 and c>=0:
#         if board[r][c]=='Q':
#             return False
#         r-=1
#         c-=1
#     while r<n and c>=0:
#         if board[r][c]=='Q':
#             return False
#         r+=1
#         c-=1
#     return True
# def backtrack(col):
#     if col==n:
#         res.append([".".join(row)for row in board]) # important board not range here
#         return #another
#     for row in range(n):
#         if safe(row,col):
#             board[row][col]='Q'
#             backtrack(col+1)
#             board[row][col]='.'
# n=8
# board=[["."for _ in range(n)]for _ in range(n)]
# res=[]
# backtrack(0)
# for solutions in res:
#     for row in solutions:
#         print(row)
#     print()


# def genereateparthess(n):
#     res = []
#     def backtrack(s,opencount,closecount):
#         if len(s)==2*n:
#             res.append(s)
#             return
#         if opencount<n:
#             backtrack(s+"(",opencount+1,closecount)
#         if closecount<opencount:
#             backtrack(s+")",opencount,closecount+1)
#     backtrack("",0,0)
#     return res #important
# print(genereateparthess(3))

# def allapathsourcetarget(graph):
#     res=[]
#     target=len(graph)-1
#     def dfs(node,path):
#         if node==target:
#             res.append(path[:])
#             return
#         for nei in graph[node]:
#             path.append(nei)
#             dfs(nei,path)
#             path.pop()
#     dfs(0,[0])
#     return res
# graph = [[1, 2], [3], [], [2]]
# print(allapathsourcetarget(graph))


# def backtrack(emp):
#     if emp==n:
#         solutions.append(assign[:])
#         return
#     for task in range(n):
#         if not used[task] and conflict[emp][task]==0:
#             used[task]=True
#             assign[emp]=task
#             backtrack(emp+1)
#             used[task]=False
# solutions = []
# n=3
# used = [False]*n
# assign = [-1]*n
# conflict=[
#     [0, 1, 0],
#     [0, 0, 1],
#     [1, 0, 0]
# ]
# backtrack(0)
# for sol in solutions:
#     for i in range(n):
#         print(f'{i+1},{sol[i]+1}')