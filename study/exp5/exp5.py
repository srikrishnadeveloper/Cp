# men_perf = {
#     "M1":["W1","W2","W3"],
#     "M2":["W1","W2","W3"],
#     "M3":["W1","W2","W3"]
# }

# women_perf =  {
#     "W1":["M1","M2","M3"],
#     "W2":["M1","M2","M3"],
#     "W3":["M1","M2","M3"]
# }
# freemen= ["M1","M2","M3"]
# engaged = {}
# propsal_count = {
#     "M1":0,
#     "M2":0,
#     "M3":0,
# }
# while freemen:
#     men=freemen[0] # no pop
#     women= men_perf[men][propsal_count[men]]
#     propsal_count[men]+=1 #proppasal count 
#     if women not in engaged:
#         engaged[women]=men
#         freemen.pop(0)
#     else:
#         current = engaged[women]
#         if women_perf[women].index(men)<=women_perf[women].index(current):
#             engaged[women]=men
#             freemen.pop(0) #pop(0)
#             freemen.append(current)
#         else:
#             pass
# print("stable matching")
# for women in engaged:
#     print(engaged[women],"=>",women)

# graph = {
#     "A1": ["J1", "J2"],
#     "A2": ["J1"],
#     "A3": ["J2", "J3"]
# }
# match={}
# def trymatch(applicant,visited):
#     for job in graph[applicant]:
#         if job not in visited:
#             visited.add(job)
#             if job not in match or trymatch(match[job],visited):
#                     match[job]=applicant
#                     return True
#     return False
# for applicant in graph:
#     visited =set()
#     trymatch(applicant,visited)
# print("matching jobs")
# for job in match:
#     print(match[job],"=>",job)

from collections import deque
def bfs(capacity,source,sink,parent):
    visited = set()
    queue = deque([source])
    visited.add(source)
    while queue:
        u=queue.popleft()
        for v in range(len(capacity)):
            if v not in visited and capacity[u][v]>0:
                visited.add(v)
                queue.append(v)
                parent[v]=u
            return True
    return False
def fordfulkerson(capacity,source,sink):
    parent = {}
    maxflow=0
    while bfs(capacity,source,sink,parent):
        flow =float('inf')
        s = sink
        while s!=source:
            flow=min(flow,capacity[parent[s]][s])
            parent[s]=s
        v=sink
        while v!=sink:
            u = capacity[v]
            capcity[u][v]-=flow
            capcity[v]=setdefault(u,0)
            capcity[v][u]+=flow
        maxflow+=flow
    return maxflow
graph = [
    [0,10,5,0],
    [0,0,15,10],
    [0,0,0,10],
    [0,0,0,0]
]

print("Maximum Flow:", fordfulkerson(graph, 0, 3))

