from collections import Counter

def leastInterval(task,n):
    freq  = Counter(task)

    maxfreq = max(freq.values())
    count_max = list(freq.values()).count(maxfreq)

    #forumla:
    part = (maxfreq -1)* (n+1) + count_max    
    return max(len(task),part)

task  = input("Enter Char such as A A A B B B").split()

n = int(input("Enter cooldown time"))

result =  leastInterval(task,n)
print("Minmium time required is",result)





# from collections import Counter

# def leastInterval(tasks, n):# Count frequency of tasks
#     freq = Counter(tasks)
    
#     # Maximum frequency
#     maxFreq = max(freq.values())
    
#     # Count how many tasks have max frequency
#     countMax = list(freq.values()).count(maxFreq)
    
#     # Apply formula
#     part = (maxFreq - 1) * (n + 1) + countMax
    
#     # Return max of total tasks or calculated time
#     return max(len(tasks), part)


# # ---------------- MAIN PROGRAM ----------------

# # Input tasks (space separated)
# tasks = input("Enter tasks (space separated, like A A A B B B): ").split()

# # Input cooldown
# n = int(input("Enter cooldown (n): "))

# result = leastInterval(tasks, n)

# # Output result
# print("Minimum time required:", result)