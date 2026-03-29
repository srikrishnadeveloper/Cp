def merge_count(arr):
    if len(arr)==1:
        return arr,0
    
    mid = len(arr)//2
    left,inv_left= merge_count(arr[:mid])
    right,inv_right= merge_count(arr[mid:])
    i = j = inv_split=0
    merged=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            merged.append(left[i])
            i=i+1
        else:
            merged.append(right[j])
            inv_split+=len(left)-1
            j+=1
    merged+=left[i:]
    merged+=right[j:]
    return merged,inv_split+inv_left,inv_right
arr = [1,8,2,3]
_,inversion = merge_count(arr)
print("Inversion_count",inversion)

# def merge_count(arr):
#     if len(arr)<=1:
#         return arr,0
    
#     mid = len(arr) // 2
#     left,inv_left = merge_count(arr[:mid])
#     right,inv_right = merge_count(arr[mid:])

#     merged = []
#     i = j = inv_spilt = 0

#     while i < len(left) and j < len(right):
#         if left[i] < right[j]:
#             merged.append(left[i])
#             i = i+1
#         else :
#             merged.append(right[j])
#             inv_spilt += len(left) - i
#             j = j+1
    
#     merged += left[i:]
#     merged += right[j:]

#     return merged,inv_spilt+inv_left+inv_right

# arr = [7, 5, 3, 1]
# _,inversion = merge_count(arr)
# print("total inversion",inversion)


# # mistakes += invesion count missing merged total and then sybmol swapping sometimes want to fix them