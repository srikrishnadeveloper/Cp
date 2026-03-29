import math

def dist(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)

def closest_pair(P):
    P = sorted(P)  # sort by x

    def solve(P):
        n = len(P)
        if n <= 3:
            mind=float('inf')
            pair=(None,None)
            for i in range(n):
                for j in range(i+1,n):
                    if mind>dist(P[i],P[j]):
                        mind=dist(P[i],P[j])
                        pair=(P[i],P[j])
            return mind,pair
        
        mid = n // 2
        midx = P[mid][0]

        dl,pair_l = solve(P[:mid])
        dr,pair_r = solve(P[mid:])
        if dl<dr:
            d,pair=dl,pair_l
        else:
            d,pair=dr,pair_r
            

        strip = [p for p in P if abs(p[0] - midx) < d]
        strip.sort(key=lambda x: x[1])
        
        for i in range(len(strip)):
            for j in range(i+1, min(i+7, len(strip))):
                ds= dist(strip[i], strip[j])
                if ds<d:
                    d=ds
                    pair=(strip[i],strip[j])

        return d,pair

    return solve(P)


Points = [(2,3), (12,30), (40,50), (5,1), (12,10)]
print("Minimum Distance:", closest_pair(Points))