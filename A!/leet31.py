def permutation(arr):
    n=len(arr)
    idx=-1
    for i in range(n-1,0,-1):
        if(arr[i]>arr[i-1]):
            idx=i-1
            break
    if idx==-1:
        arr.reverse()
        return
    idx2=idx+1
    max=9999
    for i in range(n-1,idx,-1):
        if(arr[i]>arr[idx] and arr[i]<max):
            idx2=i
            max=arr[i]
    arr[idx],arr[idx2]=arr[idx2],arr[idx]
    arr[idx+1:]=arr[idx+1:][::-1]
    
    

    
    
arr=[3,2,4]

permutation(arr)
print(arr)