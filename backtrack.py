def gernerate_subsets(fetures):
    n= len(fetures)
    subset = []

    def backtrack(index):
        #basecase
        if index ==n
            print(set(subset))
            return
        
        #include current feature
        subset.append(feature[index])
        backtrack(index+1)

        #exclude curren fetures
        subset.pop()
        backtrack(index+1)

    backtrack(0)

#sample Input
feature = ["A","B","C"]
print("total Possiblites",generate_subsets(feature));
# def generate_subsets(features):
#     n = len(features)
#     subset = []

#     def backtrack(index):
#         # Base case
#         if index == n:
#             print(set(subset))
#             return

#         # Include current feature
#         subset.append(features[index])
#         backtrack(index + 1)

#         # Exclude current feature (backtrack)
#         subset.pop()
#         backtrack(index + 1)

#     backtrack(0)


# # Sample Input
# features = ['A', 'B', 'C']
# generate_subsets(features)
