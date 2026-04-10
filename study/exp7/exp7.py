# # # import heapq
# # # class Node:
# # #     def __init__(self,char,freq):
# # #         self.char =char
# # #         self.freq =freq
# # #         self.right =self.left = 0
# # #     def __lt__(self,other):
# # #         return self.freq<other.freq
# # # def buildhuffman(char,freq):
# # #     heap = []
# # #     for i in range(len(char)):
# # #         heapq.heappush(heap,Node(char[i],freq[i]))
# # #     while len(heap)>1:
# # #         l= heapq.heappop(heap)
# # #         r= heapq.heappop(heap)
# # #         new=Node(None,l.freq+r.freq)
# # #         new.left=l
# # #         new.right=r
# # #         heapq.heappush(heap,new)
# # #     return heap[0]
# # # def printCode(root,code=""):
# # #     if root:
# # #         if root.char:
# # #                 print(root.char, ":", code)
# # #                 return 
# # #         printCode(root.left,code+"0")
# # #         printCode(root.right,code+"1")
    
# # # char = ["s","b","i"]
# # # freq=[12,1,4]
# # # root = buildhuffman(char,freq)
# # # printCode(root)




# # # def dijkstra(graph,src,n):
# # #     dist = [float('inf')]*n
# # #     visited = [False]*n
# # #     dist[src]=0
# # #     for i in range(n):
# # #         u=-1
# # #         for i in range(n):
# # #             if not visited[i] and (u==-1 or dist[i]<dist[u]):
# # #                 u=i
# # #         visited[u]=True
# # #         for v in range(n):
# # #             if graph[u][v]!=0 and not visited[v]:
# # #                 if graph[u][v]+dist[u]<dist[v]:
# # #                     dist[v]=graph[u][v]+dist[u]
# # #     return dist
# # # graph = [
# # #     [0, 10, 0, 30, 100],
# # #     [10, 0, 50, 0, 0],
# # #     [0, 50, 0, 20, 10],
# # #     [30, 0, 20, 0, 60],
# # #     [100, 0, 10, 60, 0]
# # # ]
# # # n = 5
# # # src = 4
# # # print(dijkstra(graph,src,n))




# # def find(parent,x):
# #     if (parent[x]!=x):
# #         parent[x] = find(parent,parent[x])
# #     return parent[x]
# # def union(parent,u,v):
# #     root_u = find(parent,u)
# #     root_v = find(parent,v)
# #     parent[root_v] =root_u
# # def kruskal(n,edges):
# #     edges.sort(key=lambda x:x[2])
# #     parent = [i for i in range(n)]
# #     mst =[]
# #     cost =0
# #     for u,v,w in graph:
# #         if find(parent,u)!=find(parent,v):
# #             union(parent,u,v)
# #             mst.append(u,v,w)
# #             cost+=w
# #     return mst,cost






# # def find(parent,x):
# #     if (parent[x]!=x):
# #         parent[x] = find(parent,parent[x])
# #     return parent[x]
# # def union(parent,u,v):
# #     root_u = find(parent,u)
# #     root_v = find(parent,v)
# #     parent[root_v]=root_u
    
# # def kruskal(n,edges):
# #     parent = [i for i in range(n)]
# #     edges.sort(key=lambda x:x[2])
# #     mst=[]
# #     cost=0
# #     for u,v,w in edges:
# #         if(find(parent,u)!=find(parent,v)):
# #             union(parent,u,v)
# #             mst.append([u,v,w])
# #             cost+=w
# #     return mst,cost
# # n = int(input("Enter vertices"))
# # m = int(input("Enter Edges"))
# # edges= []
# # print("Enter edges (u v wegith):")
# # for _ in range(m):
# #     u, v, w = map(int, input().split())
# #     edges.append((u, v, w))
# # mst,cost =kruskal(n,edges)
# # print("Total cost",cost)



# def primMst(graph,n):
#     INF = float('inf')
#     minEdgeWeight = [INF]*n
#     parent = [-1]*n
#     inTree = [False]*n
#     minEdgeWeight[0] = 0
#     for _ in range(n):
#         u=-1
#         for i in range(n):
#             if not inTree[i] and (u==-1 or minEdgeWeight[i]<minEdgeWeight[u]):
#                 u=i 
#         inTree[u]=True
#         for v in range(n):
#             if graph[u][v]!=0 and not inTree[v]:
#                 if graph[u][v]<minEdgeWeight[v]:
#                     minEdgeWeight[v] = graph[u][v]
#                     parent[v]=u
#     return parent

# graph = [
#     [0, 2, 0, 6, 0],
#     [2, 0, 3, 8, 5],
#     [0, 3, 0, 0, 7],
#     [6, 8, 0, 0, 9],
#     [0, 5, 7, 9, 0]
# ]
# n = 5

# print("\nEdges in Mst:")
# parent = primMst(graph,n)
# for i in range(1,n):
#     print(parent[i],"-",i,"=",graph[i][parent[i]])








from collections import Counter

def leastInterval(tasks, n):# Count frequency of tasks
    freq = Counter(tasks)
    
    # Maximum frequency
    maxFreq = max(freq.values())
    
    # Count how many tasks have max frequency
    countMax = list(freq.values()).count(maxFreq)
    
    # Apply formula
    part = (maxFreq - 1) * (n + 1) + countMax
    
    # Return max of total tasks or calculated time
    return max(len(tasks), part)


# ---------------- MAIN PROGRAM ----------------

# Input tasks (space separated)
tasks = input("Enter tasks (space separated, like A A A B B B): ").split()

# Input cooldown
n = int(input("Enter cooldown (n): "))

result = leastInterval(tasks, n)

# Output result
print("Minimum time required:", result)