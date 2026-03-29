from collections import deque

def bfs(cap, s, t, par):
    vis = [0]*len(cap)
    q = deque([s])
    vis[s] = 1

    while q:
        u = q.popleft()
        for v in range(len(cap)):
            if not vis[v] and cap[u][v] > 0:
                par[v] = u
                vis[v] = 1
                q.append(v)
    return vis[t]


def max_flow(cap, s, t):
    par = [-1]*len(cap)
    flow = 0

    while bfs(cap, s, t, par):
        f = float('inf')
        v = t

        while v != s:
            u = par[v]
            f = min(f, cap[u][v])
            v = u

        v = t
        while v != s:
            u = par[v]
            cap[u][v] -= f
            cap[v][u] += f
            v = u

        flow += f

    return flow


# Example
g = [
    [0,16,13,0,0,0],
    [0,0,10,12,0,0],
    [0,4,0,0,14,0],
    [0,0,9,0,0,20],
    [0,0,0,7,0,4],
    [0,0,0,0,0,0]
]

print("Max Flow =", max_flow(g, 0, 5))