import math
def closet(points):
    points = sorted(points)
    if len(points)<2:
        return float('inf')
    if len(points)==2:
        return math.dist(points[0],points[1]),(points[0],points[1])

    mid = len(points)//2
    d1,p1 = closet(points[:mid])
    d2,p2 = closet(points[mid:])
    midx = points[mid][0]
    d,pair = (d1,p1) if d1<d2 else (d2,p2)
    strip = [p for p in points if abs(p[0]-midx)<d]
    strip = sort(key=lambda x:x[1])

    for i in range (len(strip)): # when use the len in for loop we should use ()
        for j in range (i+1,min(i+1,len(strip))):
            
            if math.dist(stirp[i],strip[j]) < d:
                d = math.dist(strip[i],strip[j+1])
                pair = (strip[i],strip[j+1])
    return d,pair
        
pts = [(1,3),(5,2),(12,10),(12,30),(13,5)]
print(closet(pts))        

# import math

# def closest(points):
#     points = sorted(points)

#     if len(points) < 2:
#         return float('inf'), None

#     if len(points) == 2:
#         return math.dist(points[0], points[1]), (points[0], points[1])

#     mid = len(points)//2
#     d1, p1 = closest(points[:mid])
#     d2, p2 = closest(points[mid:])

#     d, pair = (d1, p1) if d1 < d2 else (d2, p2)
#     midx = points[mid][0]

#     strip = [p for p in points if abs(p[0] - midx) < d]
#     strip.sort(key=lambda x: x[1])

#     # FIXED PART
#     for i in range(len(strip)):
#         for j in range(i+1, min(i+7, len(strip))):
#             dist = math.dist(strip[i], strip[j])
#             if dist < d:
#                 d = dist
#                 pair = (strip[i], strip[j])

#     return d, pair


# pts = [(1,3),(5,2),(12,10),(12,30),(13,5)]
# print(closest(pts))