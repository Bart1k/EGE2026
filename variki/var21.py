#ХУЙНЯ
# s = open('files/24_24680.txt').readline()
# m = 2
# for l in range(len(s)):
#     for r in range(m, len(s)):
#         c = s[l:r]
#         if c.count('Y') > 150: break
#         if c.count('X') > 0:
#             if c.count('Y') <= 150 and c.count('X')/len(c) <= 0.05:
#                 m = max(m, len(c))
# print(m)
#ТЕМКА
s = open('files/24_24680.txt').readline()
k1 = k2 = l = m = 0
for r in range(len(s)):
    if s[r] == 'X': k2 += 1
    if s[r] == 'Y': k1 += 1
    while (k1 > 150) or (l < r and k2/len(s[l:r]) > 0.05): 
        if s[l] == 'Y': k1 -= 1
        if s[l] == 'X': k2 -= 1
        l += 1
    if k1 <= 150:
        m = max(m, r - l + 1)
print(m)