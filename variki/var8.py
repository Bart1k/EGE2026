# from itertools import *
# pic = 'ac ae bd bc cd ce cf ef'.split()
# tab = '45 46 45 12356 134 24'.split()
# for var in permutations('abcdef'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return (not(x<=y)) or z or (not(w))
# for a1,a2,a3,a4,a5 in product([0, 1], repeat = 5):
#     table = [(a1, 1, a2, 1), (a3, 1, 1, 1), (a4, 0, 0, a5)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)

# ans = []
# for n in range(2, 1000):
#     b = bin(n)[2:]
#     if b.count('0') == b.count('1'):
#         b += b[-1]
#     if b.count('0') > b.count('1'):
#         b += '1'
#     if b.count('0') < b.count('1'):
#         b += '0'
#     r = int(b,  2)  
#     if r % 6 == 0 and n > 93:
#         ans.append(n)
# print(min(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ПЮРЕ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s[0] == 'Ю' and s[1] == 'Р':
#         ans.append(k)
# print(min(ans))

# k = 0
# for s in open('files/09-23.txt'):
#     a = sorted([int(x) for x in s.split()])
#     am = max(a)
#     if (sum(map(int, a)) < a[0]) and (a[-1]%2 == sum(map(int, a[-1])) % 2):
#         k += 1
# print(k)


# from ipaddress import *
# for mask in range(32):
#     net = ip_network(f'117.35.122.92/{mask}', 0)
#     print(net, net.netmask)

# print(int('Z', 36)) #35
# print(int('X', 36)) #33
# from string import *
# for x in printable[:45]:
#     s1 = 35*45**4 + int(x, 36)*45**3 + 33*45**2 + 9*45**1 + 8
#     s2 = int(x, 36)*45**5 + 3*45**4 + 9*45**3 + 9*45**2 + 6*45**1 + 2
#     s = s1 + s2
#     if s % 26 == 0:
#         print(s // 26)

# p = list(range(55, 101))
# q = list(range(66, 130))
# a = []
# for x in range(150):
#     if ((x in p) <= (((x in q) and (x not in a)) <= (x not in p))) == False:
#         a.append(x)
# print(a)
# print(100-66)

# from sys import *
# setrecursionlimit(10**8)
# def f(n):
#     if n == 1:
#         return 1
#     if n > 1 and n % 2 == 0:
#         return 2*n + f(n-1) + f(n-3)
#     if n > 1 and n % 2 != 0:
#         return f(n-2) *3
# print(f(2026)/f(2021))

# def f(s, m):
#     if s >= 29: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+1, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 29) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 29) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 29) if not f(s, 2) and f(s, 4)])


def f(c, e):
    if c > e or c == 18: return 0
    if c == e: return 1
    if c < e: return f(c+4, e)+f(c+2,e)+f(c*3,e)
print(f(2, 6)*f(6,296))