    import time 
    import random

def insertionsort(arr):
    for i in range(1,len(arr)):
        key = arr[i]
        j = i-1

        while j>=0 and key <arr[j]:
            arr[j+1] = arr[j]
            j-=1
        arr[j+1] = key
        
def printArray(arr):
    for i in range(0,len(arr)):
        print(arr[i])

def binarysearch(arr,target):
        low = 0
        high = len(arr)-1

        if(low <= high):
            mid = (low+high) // 2

        if target < arr[mid]:
            for i in range(low,arr[mid]):
                if (target == arr[i]):
                    print(f"the traget is found at the index {i}")
        else:
            for i in range(mid,arr[high]):
                    if (target == arr[i]):
                        print(f"the traget is found at the index {i}")

print("program fully executed")

start = time.perf_counter() 
arraysize = 10
arr = [random.randint(1,100) for _ in range(arraysize)]
target = int(input("element"))
insertionsort(arr)
binarysearch(arr,target)
printArray(arr)
end =  time.perf_counter()
print(f" {end - start:.8f} seconds")