def gale_shapley(n, men_pref, women_pref):
    # Initially all women are free
    women_partner = [-1] * n
    men_free = [True] * n
    men_next = [0] * n   # Next woman to propose
    free_count = n

    # Create ranking dictionary for women
    rank = []
    for w in range(n):
        ranking = {}
        for i in range(n):
            ranking[women_pref[w][i]] = i
        rank.append(ranking)

    while free_count > 0:
        for m in range(n):
            if men_free[m]:
                break

        # Man proposes to next preferred woman
        w = men_pref[m][men_next[m]]
        men_next[m] += 1

        # If woman is free
        if women_partner[w] == -1:
            women_partner[w] = m
            men_free[m] = False
            free_count -= 1
        else:
            m1 = women_partner[w]
            # Check if woman prefers new man
            if rank[w][m] < rank[w][m1]:
                women_partner[w] = m
                men_free[m] = False
                men_free[m1] = True
            # else she rejects

    return women_partner


# --------- MAIN PROGRAM ---------
n = int(input("Enter number of men/women: "))

print("\nEnter Men's Preferences (0 to n-1):")
men_pref = [list(map(int, input().split())) for _ in range(n)]

print("\nEnter Women's Preferences (0 to n-1):")
women_pref = [list(map(int, input().split())) for _ in range(n)]

result = gale_shapley(n, men_pref, women_pref)

print("\nStable Matching:")
for w in range(n):
    print(f"Man {result[w]} - Woman {w}")