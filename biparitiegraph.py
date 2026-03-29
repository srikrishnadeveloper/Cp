# graph = {
#     "A1": ["J1", "J2"],
#     "A2": ["J1"],
#     "A3": ["J2", "J3"]
# }

# match = {}  # job → applicant


# def try_match(applicant, visited):
#     for job in graph[applicant]:

#         if job not in visited:
#             visited.add(job)

#             # If job is free OR we can shift
#             if job not in match or try_match(match[job], visited):
#                 match[job] = applicant
#                 return True

#     return False


# # Try for each applicant
# for applicant in graph:
#     visited = set()
#     try_match(applicant, visited)


# # Print result
# print("Matching:")
# for job in match:
#     print(match[job], "-", job)

# print("Maximum Matching Size =", len(match))

graph = {}
match = {}
def trymatch(applicant,visited):
    for job in graph[applicant]:
        if job not in visited:
            visited.add(job)
        if job not in match or trymatch(applicant,visited):
            match[job]=applicant
            return True
        return False
for applicant in graph:
    visited.set()
    trymatch(applicant,visited)
print("maxmum biaprtie graph")
for job in match:
    print(match[job],"->",job)

