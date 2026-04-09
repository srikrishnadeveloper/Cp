def generate_parenthesis(n):
    res = []

    def backtrack(s, open_count, close_count):
        
        # base case
        if len(s) == 2 * n:
            res.append(s)
            return

        # add '('
        if open_count < n:
            backtrack(s + "(", open_count + 1, close_count)

        # add ')'
        if close_count < open_count:
            backtrack(s + ")", open_count, close_count + 1)

    backtrack("", 0, 0)
    return res


print(generate_parenthesis(3))