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

# class Interview:
#     def __init__(self, d, p, ddl):
#         self.d = d
#         self.p = p
#         self.ddl = ddl
#         self.ratio = p / d


# interviews = [
#     Interview(2, 40, 5),
#     Interview(3, 50, 6),
#     Interview(1, 20, 3),
#     Interview(4, 70, 7)
# ]

# interviews.sort(key=lambda x: x.ratio, reverse=True)

# n = len(interviews)
# best = 0

# def bound(index, time, profit):
#     ub = profit
#     t = time

#     for i in range(index, n):
#         if t + interviews[i].d <= interviews[i].ddl:
#             t += interviews[i].d
#             ub += interviews[i].p
#         else:
#             break

#     return ub


# def BNB(index, time, profit):
#     global best

#     if index == n:
#         best = max(best, profit)
#         return

#     if time > interviews[index].ddl:
#         return

#     if profit > best:
#         best = profit

#     ub = bound(index, time, profit)

#     if ub <= best:
#         return

#     # include interview
#     BNB(index+1,
#         time + interviews[index].d,
#         profit + interviews[index].p)

#     # exclude interview
#     BNB(index+1, time, profit)


# BNB(0, 0, 0)

# print("Maximum Priority:", best)