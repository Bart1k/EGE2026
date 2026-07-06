# s = open('files/24_1077 (1).txt').readline()
# for c in 'ABC': s = s.replace(c, 'a')
# m = k1 = k2 = k3 = k4 = l = 0
# for r in range(len(s)):
#     if s[r] == '1': k1 += 1
#     if s[r] == '2': k2 += 1
#     if s[r] == '3': k3 += 1
#     if s[r] == 'a': k4 += 1
#     while k4 > 0:
#         if s[l] == '1': k1 -= 1
#         if s[l] == '2': k2 -= 1
#         if s[l] == '3': k3 -= 1
#         if s[l] == 'a': k4 -= 1
#         l += 1
#     if all(s[i] <= s[i+1] for i in range(l, r)):
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_2422 (1).txt').readline()

# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while not all(c[i] <= c[i+1] for i in range(len(c)-1)): c = c[1:]
#     m = max(m, len(c))
# print(m)

# from re import *
# s = open('files/24_4642.txt').readline()
# rg = r'([AB][12])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//2)


# s = open('files/24_26549 (1).txt').readline()
# c = ''
# k = m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025':
#         if c[-4:] == '2025': k += 1
#         while k > 50:
#             if c[:4] == '2025': k -= 1
#             c = c[1:]
#         if k == 50 and c.count('Y') >= 140:
#             m = max(m, len(c))
# print(m)


# s = open('files/24_1144.txt').readline()
# m = 1020012012012
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1]=='A': c='A' 
#     if c[-1] == 'F':
#         if c[0] == 'A' and len(c)>2: m = min(m, len(c))
# print(m)


# s = open('files/24_1145.txt').readline()
# m = 1203012030123
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D':
#         if c[0] == c[-1] and len(c)>2: 
#             m = min(m, len(c))
#         c = 'D'
# print(m)


# s = open('files/24_21717.txt').readline()
# m = 1203012030123012
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] != 'Q':
#         while c.count('RSQ') == 130: 
#             m = min(m, len(c))
#             c = c[1:]
# print(m)




# s = open('files/24_1144 (1).txt').readline()

# m = 2131232131
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     while c[-1] == 'F': m = min(m, len(c))
#     c = c[1:]
# print(m)



s = open('files/24_21717.txt').readline()

c = ''
k = 0
m = 2913919239129312
for r in range(len(s)):
    c += s[r]
    if c[-1] == 'Q': c = 'Q'
    