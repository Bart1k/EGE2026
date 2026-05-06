#5)
# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%3) + s
#         x //= 3
#     return s
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 4 == 0:
#         b += '00'
#     if n % 4 != 0:
#         b += cc(n%4*4)
#     r = int(b, 3)
#     if r < 50:
#         ans.append(n)
# print(max(ans))


#8)
# from itertools import *
# k = 0
# for x in product('0123456789abcdefghij', repeat = 5):
#     s = ''.join(x)
#     if s[0] != '0':
#         for c in '02468': s = s.replace(c, '2')
#         if s.count('2') + s.count('a')+s.count('c')+s.count('e')+s.count('g')+s.count('i') <=3:
#             for o in 'abcdefghij': s = s.replace(o, 'o')
#             if s.count('o') >= 2:
#                 k += 1
# print(k)


from re import *
s = open('files/24 (3).txt').readline()
nm = r'[1-9][0-9]*'
rg = rf'{nm}([*+]{nm})+'
reg = rf'(?=({rg}))'
m = 0
for i in finditer(reg, s):
    t = i.group(1)
    if eval(t) % 2 == 0:
        m = max(m, len(t))
print(m)