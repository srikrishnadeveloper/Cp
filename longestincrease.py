# def list(arr):
#     n =len(arr)
#     dp = [1]*n
#     for i in range(n):
#         for j in range(i):
#             if arr[i]>arr[j]:   #if arr[i]<arr[j] then it is longest decreaseing subsequence
#                 dp[i] = max(dp[i],dp[j]+1)
#     return max(dp)
# arr = [10,3,4,5,3,2,1,0,6,8]
# print(list(arr))

#longest palindorma
def lps(s):
    n = len(s)
    dp = [[0]*n for _ in range(n)]

    for i in range(n):
        dp[i][i] = 1
    for length in range(2,n+2):
        for i in range(n-length+1):
            j = i + length-1
            if s[i]==s[j]:
                dp[i][j] = +2+dp[i+1][j-1] if length>2 else 2
            else:
                dp[i][j] = max(dp[i-1][j],dp[i][j-1])
        return dp[0][n-1]
print(lps("BBABCBCAB"))
            