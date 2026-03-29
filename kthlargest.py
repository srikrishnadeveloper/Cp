def quickselect(arr,k):
    if len(arr)==1:
        return arr[0]
    
    piviot = arr[len(arr)//2]
    left = [x for x in arr if x>pivot]
    mid = [x for x in arr if x==pivot]
    right = [x for x in arr if x<pivot]

    if k <len(left):
        return quickselect(left,k)
    elif k<len(left)+len(mid):
        return piviot
    else:
        return quickselect(right,k-len(left)+len(right))

arr = [2,4,4,5,5,5,9]
k = 9
print("quickselectig",quickselect(arr,9))



def quickselect(arr,k):
    if len(arr) ==1:
        return arr[0]

    pivot = arr[len(arr)//2]

    left = [x for x in arr if x > pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x < pivot]

    if k <= len(left):
        return quickselect(left,k)
    elif k<=len(left) + len(mid):
        return pivot
    else:
        return quickselect(right ,k -len(left)+len(mid))
    
arr = [7, 5, 3, 1, 12, -16, 4, -2]
k = 3
print(quickselect(arr,k))