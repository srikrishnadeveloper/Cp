# def lis(arr):
#     n=len(arr)
#     dp=[1]*n
#     for i in range(n):
#         for j in range(n):
#             if arr[i]>arr[j]:
#                 dp[i]=max(dp[i],dp[j]+1)
#     return max(dp)
# arr=[9,5,3,2,1]
# print(lis(arr))

# def lps(s):
#     n=len(s)
#     dp =[[0]*n for _ in range(n)]
#     for i in range(n):
#         dp[i][i]=1
#     for length in range(2,n+1):
#         for i in range(n-length+1):
#             j=i+length-1
#             if s[i]==s[j]:
#                 dp[i][j]=2+dp[i+1][j-1] if length>2 else 2
#             else:
#                 dp[i][j] = max(dp[i+1][j],dp[i][j-1])
#     return dp[0][n-1]
# print(lps("BABCBAB"))


# def climbstrais(n):
#     if n<2:
#         return n
#     dp=[0]*(n+1)
#     dp[1],dp[2]=1,2
#     for i in range(3,n+1):
#         dp[i]=dp[i-1]+dp[i-2]
#     return dp[n]
# print(climbstrais(5))



# def mincost(grid):
#     n=len(grid)
#     m=len(grid[0])
#     dp=[[0]*m for _ in range(n)]
#     dp[0][0]=grid[0][0]
#     for i in range(n):
#         dp[i][0]=dp[i-1][0]+grid[i][0]

#     for j in range(m):
#         dp[0][j]=dp[0][j-1]+grid[0][j]

#     for i in range(n):
#         for j in range(m):
#             dp[i][j] = grid[i][j]+min(dp[i-1][j],dp[i][j-1])
#     return dp[n-1][m-1]
# grid=[[1,2,3],[2,3,3]]

# print(mincost(grid))



# def uniquepath(m,n):
#     dp = [[1]*n for _ in range(m)]
#     for i in range(1,m):
#         for j in range(1,n):
#             dp[i][j] = dp[i-1][j]+dp[i][j-1]
#     return dp[m-1][n-1]
# print(uniquepath(3,3))


# def rob():
#     prev=curr=0
#     for num in nums:
#         prev,curr=curr,max(curr,prev+num)
#     return curr
# nums =[2,3,4,1,2,3,4]
# print(rob())

# def coinChange(coins,amount):
#     dp=[float('inf')]*(amount+1)
#     dp[0]=0
#     for i in range(1,amount+1):
#         for coin in coins:
#             dp[i]=min(dp[i],dp[i-coin]-1)
#     return dp[amount] if dp[amount]!=float('inf') else -1

# coins=[2,3,4,5]
# amount=4
# print(coinChange(coins,amount))

# def lcs(text1, text2):
#     m, n = len(text1), len(text2)
#     dp = [[0]*(n+1) for _ in range(m+1)]
#     for i in range(1,m+1):
#         for j in range(1,n+1):
#             if text1[i-1] == text2[j-1]:
#             dp[i][j] = dp[i-1][j-1] + 1
#             else:
#             dp[i][j] = max(dp[i-1][j], dp[i][j-1])
#     return dp[m][n]
# text1 = input("Enter first string: ")
# text2 = input("Enter second string: ")
# result = lcs(text1, text2)
# print("Length of LCS =", result)

# def maxSubArray(nums):
#     max_sum = nums[0]
#     curr = nums[0]
#     for i in range(1,len(nums)):
#         curr = max(nums[i], curr+nums[i])
#         max_sum = max(max_sum, curr)
#     return max_sum
# nums = [1,3,3,4,2]
# result = maxSubArray(nums)    
# print("Maximum Subarray Sum =", result)


def mindistance(word1,word2):
    m,n=len(word1),len(word2)
    dp=[[0]*(n+1) for _ in range(m+1)]
    for i in range(m+1):
        dp[i][0]=1
    for i in range(n+1):
        dp[0][i]=1
    for i in range(m+1):
        for j in range(n+1):
            if word1[i-1]==word2[j-1]:
                dp[i][j]=dp[i-1][j-1]
            else:
                dp[i][j]=1+min(dp[i-1][j],dp[i][j-1],dp[-1][j-1])
    return dp[m][n]
word1 = "srik"
word2 = "qw"
print(mindistance(word1,word2))
