def sumof_digits(digit):
    S=0
    while(digit!=0):
        d=digit%10
        S+=d
        digit=digit//10
    print(S)
    
def sumof_digitsin_rec(digit,S):
    if(digit==0):
        return S
    return sumof_digitsin_rec(digit//10,S+(digit%10))

def fact(n):
    S=1
    while(n!=1):
        S*=n
        n-=1
    print(S)
def fact_rec(n):
    if(n==0):
        return 1
    return n*fact_rec(n-1)
n=fact_rec(6)


def binary_search(arr,key):
    left=0
    right=len(arr)- 
    while(left<right):
        mid=(left+right)//2
        if(arr[mid]==key):
            return mid
        elif(arr[mid]>key):
            right=mid-1
        else:
            left=mid+1
    return -1
# def binary_search_rec(arr,key,left,right):
#     if(left>right):
#         return -1
#     mid=(left+right)//2
#     if(arr[mid]==key):
#         return mid
#     elif(arr[mid]>key):
#         return binary_search_rec(arr,key,left,mid-1)
#     else:
#         return binary_search_rec(arr,key,mid+1,right)

def binary_serach(arr,key,left,right): #123456
    right = len(arr)-1
    left = arr[0]
    mid = (left+right)//2
    if(arr[mid]==key):
        return mid
    elif (arr[mid]>key):
        return binary_serach(arr.key,left,mid-1)
    else:
        return binary_serach(arr,key,right,mid+1)


def insertion sort(arr):
    for i in range(i,len(arr)):
        key  = arr[i]
        j = i-1
        while j>=0 and j>=i:
            arr[j+1] = arr[j]                            # 1 7 3 4 5 6 7
            j-=1
        arr[j+1] = key

            
        


# def insertion_sort(arr):
#     for i in range(1,len(arr)):
#         key=arr[i]
#         j=i-1
        
#         while j>=0 and arr[j]>key:
#             arr[j+1]=arr[j]
#             j-=1
#         arr[j+1]=key

def insertion_sort_rec(arr,n):
    if n<=1:
        return
    insertion_sort_rec(arr,n-1)
    key=arr[n-1]
    j=n-2
    while j>=0 and arr[j]>key:
        arr[j+1]=arr[j]
        j-=1
    arr[j+1]=g
    
arr=[23,2,43,44,4]
insertion_sort_rec(arr,len(arr))
print(arr)