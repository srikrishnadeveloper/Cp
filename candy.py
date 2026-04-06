def candy(ratings):
    n = len(ratings)
    candies = [1]*n
    for i in range(1,n):
        if ratings[i]>ratings[i-1]:
            candies[i]=candies[i-1]+1
    for i in range(n-2,-1,-1):
        if ratings[i]>ratings[i+1]:
            candies[i]=max(candies[i],candies[i+1]+1)
    return sum(candies)
arr = list(map(int,input("enter rating of the children").split()))
result = candy(arr)
print("total candies required",result)








# def candy(ratings):
#     n = len(ratings)
    
#     # Step 1: give 1 candy to everyone
#     candies = [1] * n
    
#     # Step 2: left → right
#     for i in range(1, n):
#         if ratings[i] > ratings[i-1]:
#             candies[i] = candies[i-1] + 1
    
#     # Step 3: right → left
#     for i in range(n-2, -1, -1):
#         if ratings[i] > ratings[i+1]:
#             candies[i] = max(candies[i], candies[i+1] + 1)
    
#     # Step 4: total candies
#     return sum(candies)


# -------- INPUT ----------
# arr = list(map(int, input("Enter ratings: ").split()))

# -------- OUTPUT ----------
# print("Minimum candies:", candy(arr))