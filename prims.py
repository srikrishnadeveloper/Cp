def primMst(graph,n):
    INF = float('inf')
    minEdgeWeight = [INF]*n
    parent = [-1]*n
    inTree = [False]*n
    minEdgeWeight[0] = 0
    for _ in range(n):
        u=-1
        for i in range(n):
            if not inTree[i] and (u==-1 or minEdgeWeight[i]<minEdgeWeight[u]):
                u=i 
        inTree[u]=True
        for v in range(n):
            if graph[u][v]!=0 and not inTree[v]:
                if graph[u][v]<minEdgeWeight[v]:
                    minEdgeWeight[v] = graph[u][v]
                    parent[v]=u
    return parent
graph = []
n=int(input("Enter Number of vertices"))
print("Enter Adjaency Matrix")
for _ in range(n):
    graph.append(list(map(int, input().split())))
print("\nEdges in Mst:")
parent = primMst(graph,n)
for i in range(1,n):
    print(parent[i],"-",i,"=",graph[i][parent[i]])
          
 
# def primMST(graph, n):
#     INF = float('inf')

#     # Step 2: initialize    
#     minEdgeWeight = [INF] * n
#     parent = [-1] * n
#     inTree = [False] * n

#     # Step 3: start from vertex 0
#     minEdgeWeight[0] = 0

#     # Step 4: repeat V times
#     for _ in range(n):

#         # Step 5: find minimum vertex not in tree
#         u = -1
#         for i in range(n):
#             if not inTree[i] and (u == -1 or minEdgeWeight[i] < minEdgeWeight[u]):
#                 u = i

#         # Step 6: include in MST
#         inTree[u] = True

#         # Step 7: check all neighbors
#         for v in range(n):
#             if graph[u][v] != 0 and not inTree[v]:
                
#                 # Step 8: relax edge
#                 if graph[u][v] < minEdgeWeight[v]:
#                     minEdgeWeight[v] = graph[u][v]
#                     parent[v] = u

#     return parent
# n = int(input("Enter number of vertices: "))

# graph = []
# print("Enter adjacency matrix:")
# for _ in range(n):
#     graph.append(list(map(int, input().split())))

# parent = primMST(graph, n)

# print("\nEdges in MST:")
# for i in range(1, n):
#     print(parent[i], "-", i, "=", graph[i][parent[i]]) 