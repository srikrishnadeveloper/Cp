
import math
INF = math.inf

graph= [
    [INF, 10, 15, 20], # cites
    [10, INF, 35, 25],
    [15, 35, INF, 30],
    [20, 25, 30, INF]
]
n=len(graph)[]
visited = [False]*n
best= INF

def bound(cost):
    m = INF
    for i in range(n):
        for j in range(n):
            if i!=j:
                m = min(m,graph[i][j])
    return cost + m*(n)
def tsp(city,count,cost):   
    global best
    if count==n:
        best = min(best,cost+graph[city][0]) #mistake made here at the travelling salesman problem here
        return
    if bound(cost)>=best:
        return
    for i in range(n):
        if not visited[i] and graph[city][i]!=INF:
            visited[i] = True
            tsp(i,count+1,cost+graph[city][i]) 
            visited[i] = False

visited[0] =True
tsp(0,1,0)
print("maxumin time:",best)



# import math

# INF = math.inf

# graph = [
#     [INF, 10, 15, 20], # cites
#     [10, INF, 35, 25],
#     [15, 35, INF, 30],
#     [20, 25, 30, INF]
# ]

# n = 4
# visited = [False]*n
# best = INF

# def bound(cost):
#     m = INF
#     for i in range(n):
#         for j in range(n):
#             if i != j:
#                 m = min(m, graph[i][j])
#     return cost + m*n

# def tsp(city, count, cost):
#     global best

#     if count == n:
#         best = min(best, cost + graph[city][0])
#         return

#     if bound(cost) >= best:
#         return

#     for i in range(n):
#         if not visited[i] and graph[city][i] != INF:
#             visited[i] = True
#             tsp(i, count+1, cost + graph[city][i])
#             visited[i] = False
    
# visited[0] = True
# tsp(0,1,0)

# print("Minimum response time:", best)
