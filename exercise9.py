def lcs_length(s, t):

    if len(s) == 0 or len(t) == 0:
        return 0

    elif s[-1] == t[-1]:
        return 1 + lcs_length(s[:-1], t[:-1])

    else:
        l1 = lcs_length(s[:-1], t)
        l2 = lcs_length(s, t[:-1])

        return max(l1, l2)


s = input("Enter the first string: ")
t = input("Enter the second string: ")

result = lcs_length(s, t)

print("Length of Longest Common Subsequence:", result)
