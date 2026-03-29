def find_max(arr, low, high):
    if low == high:
        return arr[low]
    mid = (low + high) // 2
    max_left = find_max(arr, low, mid)
    max_right = find_max(arr, mid + 1, high)
       return max(max_left, max_right)

arr = [15, 42, 7, 29, 88, 54]
n = len(arr)

maximum = find_max(arr, 0, n - 1)

print("Maximum element =", maximum)
