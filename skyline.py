def getSkyline(buildings):

        if not buildings:
            return []

        if len(buildings) ==1:
            L,R,H = buildings[0]
            return [(L,H),(R,0)]
        
        mid  = len(buildings) // 2 
        left = getSkyline(buildings[:mid])
        right =getSkyline(buildings[mid:])
        i = j =0
        h1 = h2 = 0
        skyline = []

        while i<len(left) and j<len(right):
            if left[i][0] < right[j][0]:    
                x,h1 = left[i]
                i+=1
            elif left[i][0] > right[j][0]:
                x,h2 = right[j]
                j+=1
            else:
                x = left[i][0]
                h1 = left[i][1]
                h2 = right[j][1]
                i+=1
                j+=1
            
            h = max(h1,h2)
            if not skyline or skyline[-1][1] != h:
                skyline.append((x,h))

        return skyline + left[i:] + right[j:]

buildings = [
        [2, 9, 10],
        [3, 7, 15],
        [5, 12, 12]
]
print(getSkyline(buildings))