best = 0
def bound(jobs,i,current_weight,current_profit,capacity):
    total = current_profit
    remaining_capacity = capacity-current_weight
    for j in range(i,len(jobs)):
        w,p=jobs[i]
        if w <=remaining_capacity:
            total+=p
            remaining_capacity-=w
        else:
            total = p*(remaining_capacity/w)
            break
    return total
def knapsack_bb(jobs,i,current_weight,current_profit,capacity):
    global best
    if bound(jobs,i,current_weight,current_profit,capacity)<=best:
        return
    if i==len(jobs):
        best = max(best,current_profit)
        return
    w,p =jobs[i]
    if w+current_weight<=capacity:
        knapsack_bb(jobs,i+1,current_weight+w,current_profit+p,capacity)

    knapsack_bb(jobs,i+1,current_weight,current_profit,capacity)

item= [
    [3,30],
    [2,20],
    [3,30]
]
capacity = 7
knapsack_bb(item,0,0,0,capacity)
print("Maxmimum profit",best)

# best = 0

# def bound(jobs, i, current_weight, current_profit, capacity):
#     total = current_profit
#     remaining_capacity = capacity - current_weight

#     # Add items greedily (fractional idea)
#     for j in range(i, len(jobs)):
#         w, p = jobs[j]
#         if w <= remaining_capacity:
#             total += p
#             remaining_capacity -= w
#         else:
#             total += p * (remaining_capacity / w)
#             break

#     return total


# def knapsack_bb(jobs, i, current_weight, current_profit, capacity):
#     global best

#     # PRUNE
#     if bound(jobs, i, current_weight, current_profit, capacity) <= best:
#         return

#     if i == len(jobs):
#         best = max(best, current_profit)
#         return

#     w, p = jobs[i]

#     # TAKE
#     if current_weight + w <= capacity:
#         knapsack_bb(jobs, i+1,
#                     current_weight + w,
#                     current_profit + p,
#                     capacity)

#     # SKIP
#     knapsack_bb(jobs, i+1, current_weight, current_profit, capacity)


# # Example
# items = [(2,40),(3,50),(4,60)]
# capacity = 5

# knapsack_bb(items, 0, 0, 0, capacity)
# print("Maximum Profit =", best)