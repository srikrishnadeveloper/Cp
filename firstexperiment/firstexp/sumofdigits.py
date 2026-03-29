#Trick to get last digit  n % 10
# tirck to remove last digit 12345 // 10 = 1234
# 1. Start
# 2. Input number n
# 3. sum = 0
# 4. While n > 0:
#        digit = n % 10
#        sum = sum + digit
#        n = n // 10
# 5. Print sum
# 6. Stop


# n = 12345;
# digit=0;
# while n>0:  #here we can't use the n because it lenght like becase it just var not sequenece of number
#     digit += n%10;
#     n = n//10
# print(digit)








# n = 13042007
# digit=0
# while n>0:
#     digit +=n%10
#     n = n//10
# print(digit)



# recursive a function that call itself 
def summation(n):
    if n==0:
        return 0
    return (n%10)+summation(n//10)
n = 12345
print(summation(n))


