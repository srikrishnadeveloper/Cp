def stable_match(n, men_pref, women_pref):
    w_partner = [-1]*n
    free = list(range(n))   # free men
    next_p = [0]*n

    # ranking for women
    rank = [{m:i for i,m in enumerate(women_pref[w])} for w in range(n)]

    while free:
        m = free.pop(0)
        w = men_pref[m][next_p[m]]
        next_p[m] += 1

        if w_partner[w] == -1:
            w_partner[w] = m
        else:
            m1 = w_partner[w]
            if rank[w][m] < rank[w][m1]:
                w_partner[w] = m
                free.append(m1)
            else:
                free.append(m)

    return w_partner


# -------- MAIN --------
n = int(input())
men_pref = [list(map(int, input().split())) for _ in range(n)]
women_pref = [[(int, input() for _ in range(n)]for _ in range(n)]

res = stable_match(n, men_pref, women_pref)

for w in range(n):
    print(res[w], "-", w)