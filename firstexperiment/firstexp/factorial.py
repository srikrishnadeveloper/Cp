# 5 factorial is 125 
# n = 6
# i =1
# while n>0:
#     i= i*n
#     n = n-1k
# print(i)
#recuruse
n=6
i =1
def factorial(n):
    if n<0:
        return 
    i=i*n
    return factorial(n-1)
print(i)
