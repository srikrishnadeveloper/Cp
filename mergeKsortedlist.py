def merge_two(a,b):
    i = j =0
    merged = []

    while i <len(a) and j< len(b):
        if a[i] < b[j]:
            merged.append(a[i])
            i+=1
        else:
            merged.append(b[j])
            j+=1
        
    merged += a[i:]
    merged += b[j:] # improtant :

    return merged

def mergeKsortedlist(list):
    if not list:
        return []
    
    while len(list)>1: #comparing with the len of list is greather than the 1
        l1 = list.pop()
        l2 = list.pop()
        list.append(merge_two(l1,l2))

    return list[0]


list  = [[1,2,3],[2,3,4],[5,7,8]]
result = mergeKsortedlist(list)
print("final answer",result)










# def merge_two(a,b):
#     i= j= 0
#     merged= []

#     while i<len(a) and j <len(b):
#         if a[i] <b[j]:
#             merged.append(a[i])
#             i+=1
#         else:
#             merged.append(b[j])
#             j+=1
        
#     merged += a[i:]
#     merged += b[j:]

#     return merged


# def mergeKsortedlist(lists):
#     if not lists:
#         return [] #important change it to [] never none becaues return lists
    
#     while len(lists)>1:
#         l1 = lists.pop()
#         l2 = lists.pop()
#         lists.append(merge_two(l1,l2))

#     return lists[0]

# lists = [[1,2,3],[6,7,8],[5,6,7]]
# result = mergeKsortedlist(lists)
# print(result)