def generateParenthesis(n):
    res=[]
    def back(S,in_c,clo_c):
        if(len(S)==2*n):
            res.append(S)
            return
        if in_c<n:
            back(S+'(',in_c+1,clo_c)
        if clo_c<in_c:
            back(S+')',in_c,clo_c+1)
    back("",0,0)
    return res

print(generateParenthesis(3))