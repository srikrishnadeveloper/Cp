def findmax(arr,left,right):
    if left==right:
        return arr[left]
    mid = (left+right)//2
    left_max = findmax(arr,left,mid)    
    right_max = findmax(arr,mid+1,right)    

    return max(left_max,right_max)
arr= [33,23,53,63,9]
print(findmax(arr,0,len(arr)-1))


# def find_max(arr,left,right):
#     if left == right:
#         return arr[left]
    
#     mid = (left+right) //2 # for floating point to round down number
#     left_max = find_max(arr,left,mid)
#     right_max = find_max(arr,mid+1,right)

#     return max(left_max,right_max)

# arr = [15,34,24,23,54,33,88]
# print("Maxmuim value:",find_max(arr,0,len(arr)-1))