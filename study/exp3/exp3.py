# # import math

# def bound(cost):
#     m=INF
#     for i in range(n):
#         for j in range(n):
#             if i!=j:
#                 m=min(m,graph[i][j])
#     return cost+(m*n)
# def tsp(cost,city,count):
#     if count==n:
#         best = min(best,cost+graph[city][0])
#         return
#     if bound(cost)>best:
#         return
#     for i in range(n):
#         if i not in visted and graph[city][i]!=0
#             visited[i]=True
#             tsp(cost+graph[city][i],i,count+1)
#             visited[i]=False
# visited[0]=True
# tsp(0,1,0)
# print("maximum time",best)

# visited[0] =True
# tsp(0,1,0)
# print("maxumin time:",best)

# import math
# INF = math.inf

# graph= [
#     [INF, 10, 15, 20], # cites
#     [10, INF, 35, 25],
#     [15, 35, INF, 30],
#     [20, 25, 30, INF]
# ]
# n=len(graph)[]
# visited = [False]*n
# best= INF

# def bound(cost):
#     m = INF
#     for i in range(n):
#         for j in range(n):
#             if i!=j:
#                 m = min(m,graph[i][j])
#     return cost + m*(n)
# def tsp(city,count,cost):   
#     global best
#     if count==n:
#         best = min(best,cost+graph[city][0]) #mistake made here at the travelling salesman problem here
#         return
#     if bound(cost)>=best:
#         return
#     for i in range(n):
#         if not visited[i] and graph[city][i]!=INF:
#             visited[i] = True
#             tsp(i,count+1,cost+graph[city][i]) 
#             visited[i] = False

# visited[0] =True
# tsp(0,1,0)
# print("maxumin time:",best)






# best = 0
# def bound(jobs,i,current_weight,current_profit,capacity):
#     total = current_profit
#     remaining_capacity = capacity-current_weight
#     for j in range(i,len(jobs)):
#         w,p=jobs[i]
#         if w <=remaining_capacity:
#             total+=p
#             remaining_capacity-=w
#         else:
#             total = p*(remaining_capacity/w)
#             break
#     return total
# def knapsack_bb(jobs,i,current_weight,current_profit,capacity):
#     global best
#     if bound(jobs,i,current_weight,current_profit,capacity)<=best:
#         return
#     if i==len(jobs):
#         best = max(best,current_profit)
#         return
#     w,p =jobs[i]
#     if w+current_weight<=capacity:
#         knapsack_bb(jobs,i+1,current_weight+w,current_profit+p,capacity)

#     knapsack_bb(jobs,i+1,current_weight,current_profit,capacity)

# item= [
#     [3,30],
#     [2,20],
#     [3,30]
# ]
# capacity = 7
# knapsack_bb(item,0,0,0,capacity)
# print("Maxmimum profit",best)


# class Interview
#     def __init__(self,p,d,ddl):
#         self.p=p
#         self.d=d
#         self.ddl=ddl
#         self.ratio=p/d
# interviews = [
#     Interview(2, 40, 5),
#     Interview(3, 50, 6),
#     Interview(1, 20, 3),
#     Interview(4, 70, 7)  
# ]
# interviews = sort(key=lambda x:x=ratio,reveresed=True)
# n= len(interviews)
# def bound(time,priority,index):
#     t=time
#     ub=prirority
#     for i in range(1,index):
#             ub+=prito
#             time+=interterview[i].t
#     return ub
# def bnb(index,priot,time):
#     if index==n:
#         best = max(best,proiorty)
#     if time>inteview.ddl
#         return
#     if t+inter




class Interview
    def __init__(self,d,p,ddl):
        self.p = p
        self.d = d
        self.ddl = ddl
        self.ratio = p/d
interviews = [
    Interview(2, 40, 5),
    Interview(3, 50, 6),
    Interview(1, 20, 3),
    Interview(4, 70, 7)  
]
interview = sort(key=lambda x:x=ratio,reverse=True)
n = len(interview)
def bound(index,time,pofit):
    ub = profit
    t = time
    for i in range(index,n):
        if t+interview[i].d<=interview[i].ddl:
            ub+= interview[i].p
            t+= interview[i].t
        else
            break
    return ub
def bnb(index,time,profit):
    global best
    if index==n:
        best = max(best,profit)
    if time>interview[index].ddl:
        return # if the time is alredy overthe deadline
    ub = bound(index,time,profit)
    if ub<=best #pruing condtion
        return
    bnb(index+1,time+interview[index].d,profit+interview[index].p)
    bnb(index+1,time,profit)
bnb(0,0,0)
print("maxmimum profit is",best)