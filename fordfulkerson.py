

# from collection import dequeue
# def bfs(capcity,source,sink,parent):
#     visited = set()
#     queue = dequeue([source])
#     visited.add(source)
#     while queue:
#          u = queue.popleft()
#          if v not in visited and capacity[u][v]>0:
#             parent[v] =u
#             visited.add(v)
#             queue.append(v)
#             if v ==sink:
#                 return true
#     return false
# def fordfulkerson(capacity,source,sink):
#     parent = {}
#     maxflow=0
#     while bfs(capacity,source,sink,parent):
#         flow = float('INF')
#         s = sink
#         while s!=source:
#             flow = min(flow,capacity[s][s])
#             parent[s]
#         v=sink
#         whiile v!=source:
#             u = capacity[v]
#             capacity[u][v]-=flow
#             capacity[v]= setdefault(u,0)
#             capacity[v][u]+=flow
#         maxflow +flow
#     return maxflow
# capacity={
#     "S":{"A":10,"b":20},
#     "S":{"A":10,"b":20},
#     "T":{"A":10,"b":20},
# }
# print("maximula flow:" fordfulkerson(capcity,"S","T"))


# # from collection import dequeue

# # def bfs(capcity,source,sink,parent):
# #     visted = set() 
# #     queue = dequeue([source])
# #     visited.add(source)

# #     while queue:
# #         u = queue.popleft()
# #         if v not in visited and capcity[u][v]>0
# #             parent[v] = u
# #             visited.add(v)
# #             queue.append(v)
# #             if v == sink:
# #                 return true
# #     return False
# # def fordfulkerson(capcity,source,sink):
# #     parent = {}
# #     maxflow = 0
# #     while bfs(capcity,source,sink):
# #         flow = float('inf')
# #         s = sink
# #         while s!= source:
# #             flow = min(flow,capcity[s][s])
# #             s = parent[s]
# #         v= sink
# #         while v!=source
# #             u = capcity[v]
# #             capcity[u][v]-=flow
# #             capcity[v] = setdefault(u,0)
# #             capcity[v][u]+=flow
# #         max_flow+=flow
# #     return max_flow

        
# # # def ford_fulkerson(capacity, source, sink):
# # #     parent = {}
# # #     max_flow = 0

# # #     while bfs(capacity, source, sink, parent):
# # #         # Find minimum capacity in path
# # #         flow = float('inf')
# # #         s = sink

# # #         while s != source:
# # #             flow = min(flow, capacity[parent[s]][s])
# # #             s = parent[s]

# # #         # Update capacities
# # #         v = sink
# # #         while v != source:
# # #             u = parent[v]
# # #             capacity[u][v] -= flow
# # #             capacity[v].setdefault(u, 0)
# # #             capacity[v][u] += flow
# # #             v = u

# # #         max_flow += flow

# # #     return max_flow


# # capacity = {
# #     "S": {"A": 10, "B": 5},
# #     "A": {"B": 15, "T": 10},
# #     "B": {"T": 10},
# #     "T": {}
# # }

# # print("Maximum Flow =", ford_fulkerson(capacity, "S", "T"))