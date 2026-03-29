

# men_pref = {
#     "M1":["W1","W2","W3"],
#     "M2":["W1","W2","W3"],
#     "M3":["W1","W2","W3"]
# }

# women_pref =  {
#     "W1":["M1","M2","M3"],
#     "W2":["M1","M2","M3"],
#     "W3":["M1","M2","M3"]
# }

# # inltilize all men as free men
# free_men = ["M1","M2","M3"]
# #inlize engaged dictonary 
# engaged={}
# # inlinze a proposal count
# proposal_count = {
#     "M1":0,
#     "M2":0,
#     "M3":0,
# }

# while free_men:
#     men = free_men[0]
#     women = men_pref[men][proposal_count[men]]
#     proposal_count[men]+=1
#     if women not in engaged:
#         engaged[women]=men
#         free_men.pop(0)
#     else:
#         current  = engaged[women]

#         if women_pref[women].index(men) < women_pref[women].index(current):#wommen pref is accesd by women da not men
#             engaged[women]= men
#             free_men.pop(0)
#             free_men.append(current)
#         else:
#             pass
# print("stable matching")
# for w in engaged:
#     print(engaged[w],"->",w)
men_pref = {
    "M1":["W1","W2","W3"],
    "M2":["W1","W2","W3"],
    "M3":["W1","W2","W3"]
}

women_pref =  {
    "W1":["M1","M2","M3"],
    "W2":["M1","M2","M3"],
    "W3":["M1","M2","M3"]
}

engaged ={}
free_men = ["M1","M2","M3"]
proposal_count = {
    "M1":0,
    "M2":0,
    "M3":0
}
while free_men:
    men = free_men[0]
    women = men_pref[men][proposal_count[men]]
    proposal_count[men]+=1
    if women not in engaged:
        engaged[women] = men
        free_men.pop(0)
    else:
        current= engaged[women]
        if women_pref[women].index(men)<=women_pref[women].index(current):
            engaged[women]= men
            free_men.pop(0)
            free_men.append(current)
        else:
            pass
print("Stable Matching")
for w in engaged:  #for range function it needs a number not a dicotnary
    print(engaged[w],"=>",w)
