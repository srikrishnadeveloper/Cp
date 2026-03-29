import random
import time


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

start = time.perf_counter() 
arraysize = 10
arr = [random.randint(1,100) for _ in range(arraysize)]
insertionsort(arr)
printArray(arr)
end =  time.perf_counter()
print(f" {end - start:.8f} seconds")