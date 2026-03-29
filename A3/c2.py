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

W = 50
n = len(items)

items.sort(key=lambda x: x.r, reverse=True)

best = 0

def bound(i, weight, profit):
    if weight >= W:
        return 0

    b = profit
    total = weight

    while i < n and total + items[i].w <= W:
        total += items[i].w
        b += items[i].p
        i += 1

    if i < n:
        b += (W-total)*items[i].r

    return b

def knapsack(i, profit, weight):
    global best

    if weight <= W and profit > best:
        best = profit

    if i == n:
        return

    if bound(i,weight,profit) <= best:
        return

    knapsack(i+1,
             profit + items[i].p,
             weight + items[i].w)

    knapsack(i+1, profit, weight)

knapsack(0,0,0)

print("Maximum Profit:",best)
