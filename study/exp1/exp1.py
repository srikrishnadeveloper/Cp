# total=0
# digit=0
# def sumofdigit(n):
#     global total,digit
#     if n==0:
#         return print(total)
#     digit=n%10
#     total=total+digit
#     n=n//10
#     sumofdigit(n)
# sumofdigit(500)
# print(total)

# def sumofdigits(n):
#     total=0
#     while(n!=0):
#         digit=n%10
#         total+=digit
#         n=n//10
#     print(total)
# sumofdigits(1232993)


# recusive
# def fact(n):
#     if n==0:
#         return 1
#     return n*fact(n-1)
# print(fact(10))

# def intefact(n):
#     result=1
#     for i in range(1,n+1):
#         result =result*i
#     print(result)
# intefact(10)

# n=4 power 2
# 4*4
# def power(x,n):
#     result =1
#     for i in range(n):
#         result = result*x
#     return result
# print(power(2,4))

# recursive
# def power(x,n):
#     if n==0:
#         return 1
#     return x*power(x,n-1)
        
# print(power(2,4))

# def binary_search(arr,key):
#     left=0
#     right=len(arr)
#     while(left<right):
#         mid=(left+right)//2
#         if(arr[mid]==key):
#             return arr[mid]
#         elif(arr[mid]>key):
#             right=mid-1
#         else:
#             left=mid+1
# arr=[1,3,4,9]
# print(binary_search(arr,9))

# def binary_search(arr,key):
#     left=0
#     right=len(arr)-1
#     while(left<right):
#         mid=(left+right)//2
#         if(arr[mid]==key):
#             return mid
#         elif(arr[mid]>key):
#             right=mid-1
#         else:
#             left=mid+1
#     return -1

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




# def insertionsort(arr):
#     for i in range(1,len(arr)):
#         key = arr[i]
#         j=i-1
#         while j>=0 and arr[j]>key:
#             arr[j+1]=arr[j]
#             j-=1 #important 
#             arr[j+1]=key
#     print(arr)
# arr=[1,3,4,5,9,6,7,7]
# insertionsort(arr)

# def combination_of_nnum(digits):
#     arr={'2':'abc',
#          '3':'def',
#          '4':'ghi',
#          '5':'jkl',
#          '6':'mno',
#          '7':'pqrs',
#          '8':'tuv',
#          '9':'wxyz'}
#     ans=[""]
#     for i in digits:
#         temp=[]
#         for j in ans:
#             for k in arr[i]:
#                 temp.append(j+k)
#     ans=temp
#     print(ans)
# combination_of_nnum('5')

# def next_permuentation(nums):
#     n=len(nums)
#     i=n-2
#     while i>=0 and nums[i]>=nums[i+1]:
#         i-=1
#     if i>=0:
#         j=n-2
#         while nums[j]<=nums[i]:
#             j-=1
#         nums[i],nums[j]=nums[j],nums[i]
#     nums[i+1:] = reversed(nums[i+1:])
#     return nums
# nums=[1,2,3,4,5]
# print(next_permuentation(nums))



def pattern(s,p):
    i,j=0,0
    star,match=-1,0
    while i <len(s):
        if j<len(p) and (s[i]==p[j] or p[j]=='?'):
            j+=1
            i+=1
        elif j<len(p) and p[j]=='*':
            star=j
            match=i #match = i not 
            j+=1
        elif star!=-1:
            j=star+1
            match+=1
            i=match+1
        else:
            return False
    while j<len(p) and p[j]=='*':
            j+=1
    return j==len(p)
print(pattern("aa", "a"))        # False
print(pattern("aa", "a*"))       # True
print(pattern("ab", "*?"))       # True
print(pattern("mississippi", "m*iss*?pi"))  # True    










# def pattern(s, p):
#     i, j = 0, 0
#     star, match = -1, 0

#     while i < len(s):
#         if j < len(p) and (s[i] == p[j] or p[j] == '?'):
#             i += 1
#             j += 1

#         elif j < len(p) and p[j] == '*':
#             star = j
#             match = i
#             j += 1

#         elif star != -1:
#             j = star + 1
#             match += 1
#             i = match

#         else:
#             return False

#     # check remaining pattern
#     while j < len(p) and p[j] == '*':
#         j += 1

#     return j == len(p)


# print(pattern('aa', 'a*a'))

