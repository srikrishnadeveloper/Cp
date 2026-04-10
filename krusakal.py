# # find parent function
# # then union if not same so avoid cycle
# # then kruskal
# #    inlizelise parent mst sort edges 
# #    for loop again check if two u and v pareent != if yes then union them and append the uvw to mst 
# #          increase the cost and then return cost and mst 


def find(parent, x):
    if parent[x] != x:
        parent[x] = find(parent, parent[x])
    return parent[x]
          

def union(parent, u, v):
    root_u = find(parent, u)
    root_v = find(parent, v)
    parent[root_u] = root_v


def kruskal(n, edges):
    # Step 1: sort edges by weight
    edges.sort(key=lambda x: x[2])

    parent = [i for i in range(n)]
    mst = []
    cost = 0

    # Step 2: process edges
    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, u, v)
            mst.append((u, v, w))
            cost += w

    return mst, cost


# -------- INPUT ----------
n = 4

edges = edges = [
        (0, 1, 10),
        (0, 2, 6),
        (0, 3, 5),
        (1, 3, 15),
        (2, 3, 4)
    ]
print("Enter edges (u v weight):")
# -------- OUTPUT ----------
mst, cost = kruskal(n, edges)

print("MST edges:")
for u, v, w in mst:
    print(u, "-", v, "=", w)

print("Total cost:", cost)