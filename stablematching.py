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
freemen= ["M1","M2","M3","M4"]
engaged = []
propsal_count = {
    "M1":0,
    "M2":0,
    "M3":0,
    "M4":0
}
while freemen:
    men = freemen[0]
    women= men_perf[men][women_perf]
    if women not in engaged:
        engaged[women]=men
        freemen.pop()
    else:
        current = engaged[women]
        if woment_perf[women].index(men)<women_perf[men].index(women):
            engaged[women]=men
            freemen.pop()
            freemen.append(men)
        else:
            pass
print("stable Matching")
for w in range(engaed):
    print(engaged[w],"=>",w)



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

# engaged ={}
# free_men = ["M1","M2","M3"]
# proposal_count = {
#     "M1":0,
#     "M2":0,
#     "M3":0
# }
# while free_men:
#     men = free_men[0]
#     women = men_pref[men][proposal_count[men]]
#     proposal_count[men]+=1
#     if women not in engaged:
#         engaged[women] = men
#         free_men.pop(0)
#     else:
#         current= engaged[women]
#         if women_pref[women].index(men)<=women_pref[women].index(current):
#             engaged[women]= men
#             free_men.pop(0)
#             free_men.append(current)
#         else:
#             pass
# print("Stable Matching")
# for w in engaged:  #for range function it needs a number not a dicotnary
#     print(engaged[w],"=>",w)
