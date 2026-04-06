def subset(arr,index,curr):
    if len(arr)==index:
        print(curr)
        return
    subset(arr,index+1,curr)
    curr.append(arr[index])
    subset(arr,index+1,curr)
    curr.pop()

    
print("Subset")
arr=["A","B","C"]
subset(arr,0,[])



# def subset(arr,index,curr):
#     if len(arr)==index:
#         print(curr)
#         return
#     subset(arr,index+1,curr)
#     curr.append(arr[index])
#     subset(arr,index+1,curr)
#     curr.pop()
    
# arr=['A','B','C']
# subset(arr,0,[])
    
    
        
        