def findmax(arr,left,right):
    if left==right:
        return arr[left]
    mid=(left+right)//2
    left_max=findmax(arr,left,mid)
    right_max=findmax(arr,mid+1,right)
    return max(left_max,right_max)
arr=[12,2,4,5,29,100,-3]
print(findmax(arr,0,len(arr)-1))

def merge_count(arr):
    if len(arr)==1:
        return arr,0
    mid=len(arr)//2
    left,inv_left=merge_count(arr[:mid])
    right,inv_right=merge_count(arr[mid:])
    i=j=inv_split=0
    merged=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            merged.append(left[i])
            i+=1
        else:
            merged.append(right[j])
            inv_split+=len(left)-i
            j+=1
        merged+=left[i:]
        merged+=right[j:]
    return merged,inv_split+inv_right+inv_left
arr=[7,5,3,1]
_,inversion= merge_count(arr)
print("total inversion",inversion)

def quickselect(arr,k):
    if len(arr)==1:
        return arr[0]
    pivot=arr[len(arr)//2]
    left = [x for x in arr if x>pivot]
    mid = [x for x in arr if x==pivot]
    right = [x for x in arr if x<pivot]
    if k<=len(left):
        return quickselect(left,k)
    elif k<=len(left)+len(mid):
        return pivot
    else:
        return quickselect(right,k-len(left)+len(right))
arr = [2,4,1,4,2,4,6,7,8,9,10,2,4,4]
print(quickselect(arr,1))


def quicksort(arr):
    if len(arr) <= 1:
        return arr
    
    pivot = arr[len(arr)//2]
    
    # Same partition logic as yours (DESCENDING)
    left = [x for x in arr if x > pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x < pivot]
    
    # Recursively sort and combine
    return quicksort(left) + mid + quicksort(right)


# Example
arr = [2,4,1,4,2,4,6,7,8,9,10,2,4,4]
print(quicksort(arr))

import math
def closet(points):
    if len(points)<2:
        return float('inf'),None
    if len(points)==2:
        return math.dist(points[0],points[1]),(points[0],points[1])
    
    mid =len(points)//2
    d1,p1=closet(points[:mid])
    d2,p2=closet(points[mid:])
    d,pair = (d1,p2) if d1<d2 else (d2,p2)
    midx=points[mid][0]
    strip= [p for p in points if abs(p[0]-midx)<d]
    strip.sort(key=lambda x:x[0])
    for i in range(len(strip)):
        for j in range(i+1,min(i+7,len(strip))):
            if math.dist(strip[i],strip[j])<d:
                d= math.dist(strip[i],strip[j])
                pair =(strip[i],strip[j])
    return d,pair
pts = [(3,1),(2,3),(3,4)]
print(closet(pts))




def merge_two(a,b):
    i=j=0:
    while i<len(a) and j <len(b):
        if a[i]<b[j]:
            merged.append(a[i])
            i+=1
        else
            merged.append(b[j])
            j+=1
    merged +=a[i:]
    merged +=b[i:]
def mergeKsortedList(list):
    if not list:
        return []
    while len(list)>1
        l1 = list.pop()
        l2 = list.pop()
        list.append(merge_two(l1,l2))
    return list[0]
list  = [[1,2,3],[2,3,4],[5,7,8]]
result = mergeKsortedlist(list)
print("final answer",result)

class TreeNode:
    def __init__(self,val,left=None,right=None): #important right left
        self.val=val
        self.left=left
        self.right=right
def buildmaxtree(nums):
    if not nums:
        return None
    maxval= max(nums)
    index = nums.index(maxval)
    root = TreeNode(maxval)
    root_left= buildmaxtree(nums[:index])
    root_right= buildmaxtree(nums[index+1:]) #important index +1
    return root
nums=[1,2,53,6,3,7,5]
root=buildmaxtree(nums)
print("root",root.val)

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
                x = left[i][0] # left[i][0]
                h1 = left[i][1] # left[i][1]
                h2 = right[j][1] #right[j][1]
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


def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    print("Merging:", left, right)  # intermediate step

    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    print("Result:", result)  # intermediate result

    return result


# INPUT
salaries = [45000, 32000, 60000, 50000, 38000]

# OUTPUT
sorted_salaries = merge_sort(salaries)
print("Sorted Salaries:", sorted_salaries)


def power(x, n):
    if n == 0:
        return 1

    half = power(x, n // 2)

    if n % 2 == 0:
        return half * half
    else:
        return x * half * half


# Example
x = 2
n = 10
print("Result =", power(x, n))


def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]   # choosing first element as pivot
    print("Pivot:", pivot)

    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]

    print("Left:", left, "Right:", right)

    return quick_sort(left) + [pivot] + quick_sort(right)


# INPUT
prices = [1200, 500, 1500, 800, 300]

# OUTPUT
sorted_prices = quick_sort(prices)
print("Sorted Prices:", sorted_prices)

def quick_sort_desc(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]

    left = [x for x in arr[1:] if x >= pivot]   # changed
    right = [x for x in arr[1:] if x < pivot]   # changed

    return quick_sort_desc(left) + [pivot] + quick_sort_desc(right)


prices = [1200, 500, 1500, 800, 300]
print(quick_sort_desc(prices))