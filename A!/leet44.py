def pattern(s,p):
    i,j=0,0
    start,match=-1,0
    while i<len(s):
        if j<len(p) and (s[i]==p[j] or p[j]=='?'):
            i+=1
            j+=1
        elif j<len(p) and p[j]=='*':
            start=j
            match=i
            j=j+1
        elif start!=-1:
            j=start+1
            match+=1
            i=match
        else:
            return False
    while i<len(p) and p[j]=='*':
        j+=1
    return j==len(p)
print(pattern('aa','a*a'))
            