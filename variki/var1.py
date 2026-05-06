#1)
# from itertools import *
# tab = '237 156 15 56 234 247 16'.split()
# pic = 'ae ag bf bc bd cg ce de fg'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return (x <= w) and ((not z) or y) and (y <= x)
# for a1, a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(1, 1, 0, 1), (a1, a2, 1, 1), (1, 1, 0, 0), (0, 0, a3, a4), (0, 1, 0, 0)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1, 1, 1]:
#                 print(*p)

#5)
def cc(x):
    s = ''
    while x > 0:
        s = str(x % 3) + s
        x //= 3
    return s

ans = []
for n in range(1, 1000):
    b = cc(n)
    if (b.count('1') + b.count('2')) % 2 == 0:
        b += '0'
    else:
        b += '1'
    if (b.count('1') + b.count('2')) % 2 == 0:
        b += '0'
    else:
        b += '1'
    r = int(b, 3)
    if r > 337:
        ans.append(r)
print(min(ans))


#7)
# x = 81*2**23 / (4*36000*24)
# print(x/60)

#8)
# from itertools import *
# k = 0
# for x in product(sorted('КОФЕ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s == 'ФЕФКО':
#         print(k)

#9)
# k = 0
# for s in open('files/09-13.txt'):
#     a = [int(x) for x in s.split()]
#     a2 = [x for x in a if x % 2 == 0]
#     a1 = [x for x in a if x % 2 != 0]
#     pr = [a[i] % 2 != a[i + 1] % 2 for i in range(len(a) - 1)]
#     if sum(a2)> sum(a1) and all(pr):
#         k += 1
# print(k)

#12)
# for n in range(11, 1050):
#     s = '6' + n*'0'
#     while '666' in s or '000' in s:
#         if '666' in s:
#             s = s.replace('666', '00', 1)
#         else:
#             s = s.replace('000', '6', 1)
#     if s.count('0') == 0:
#         print(n)

#14)
# from string import *
# for x in printable[:17]:
#     a = int(f'370{x}102', 17) + int(f'8{x}3719', 17)
#     if a % 11 == 0:
#         print(x, a // 11)

#16)
# def f(n):
#     if n == 0:
#         return 0
#     if n > 0 and n % 2 == 0:
#         return f(n/2)+2
#     if n % 2 != 0 and n > 0:
#         return 3 + f(n-1)
# i = 0
# while f(i) != 21:
#     i += 1
# print(i)

