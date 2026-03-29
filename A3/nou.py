class Item:
    def __init__(self,p,w):
        self.p = p
        self.w = w
        self.r = p/w

items = [
    Item(60,10),
    Item(100,20),
    Item(120,30)
]
items.sort(key=lambda x: x.r, reverse=True)

W = 50
n = len(items)
best = 0
def bound(i,weight,profit):
    if weight>=W:
        return profit
    b=profit
    total=weight
    while i<n and total+items[i].w<=W:
        total+=items[i].w
        b+=items[i].p
        i+=1
    if i<n:
        b+=(W-total)*items[i].r
    return b
def knapsack(i,weight,profit):
    global best
    if weight<=W and best<profit:
        best=profit
    if bound(i,weight,profit) <= best:
        return
    
    if i==n:
        return 
    knapsack(i+1,weight+items[i].w,profit+items[i].p)
    knapsack(i+1,weight,profit)
    
knapsack(0,0,0)

print("Maximum Profit:",best)
    
    
    
    
    
    
    
    