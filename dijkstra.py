def dijkstra(graph,n,src):
    dist = [float('inf')]*n
    visited = [False]*n
    dist[src]=0
    for i in range(n):
        u=-1
        if not visited[i] and (u==-1 or dist[i]<dist[u]):
            u=i
        visited[i]=True
    for v in range(n):
        if graph[u][v]+dist[u]<dist[v]:
            dist[v] = graph[u][v]+dist[v]
    return dist
n = int(input("enter the number of vertices"))
print("adjaceney Matrix")
graph = []
for _ in range(n):
    graph.append(list(map(int,input().split())))
src = int(input("Enter the Source"))
print("shortest distance",dijkstra(graph,src,n))



n =  int(input("enter the nubmber of vertices"))
print("adjaency matrix")
graph = []
for _ in range(n):
    graph.append(list(map(int,input().split())))
src  =  int(input("enter the source"))
print("shorted distance",dijkstra(graph,src,n))
            

# def dijkstra(graph,n,src):
#     dist = [float('inf')]*n
#     visited = [False]*n

#     for i in range(n):
#         u =-1
#         if not visited[i] and (u==-1 or dist[i]<dist[u]):
#             u=i
#         visited[i]=True
#     for i in range(n):
#         if graph[u][v]+dist[u]<dist[v]:
#             dist[v] = graph[u][v]+dist[u]
#     return dist
# n =  int(input("enter the nubmber of vertices"))
# print("adjaency matrix")
# graph = []
# for _ in range(n):
#     graph.append(list(map(int,input().split())))
# src  =  int(input("enter the source"))
# print("shorted distance",dijkstra(graph,src,n))



    





# def dijkstra(graph, n, src):
#     dist = [float('inf')] * n
#     visited = [False] * n

#     dist[src] = 0

#     for _ in range(n):
#         # find minimum distance node
#         u = -1
#         for i in range(n):
#             if not visited[i] and (u == -1 or dist[i] < dist[u]):
#                 u = i

#         visited[u] = True

#         # update neighbors
#         for v in range(n):
#             if graph[u][v] != 0 and not visited[v]:
#                 if dist[u] + graph[u][v] < dist[v]:
#                     dist[v] = dist[u] + graph[u][v]

#     return dist


# # -------- INPUT ----------
# n = int(input("Enter number of vertices: "))
# graph = []

# print("Enter adjacency matrix:")
# for _ in range(n):
#     graph.append(list(map(int, input().split())))

# src = int(input("Enter source: "))

# # -------- OUTPUT ----------
# print("Shortest distances:", dijkstra(graph, n, src))