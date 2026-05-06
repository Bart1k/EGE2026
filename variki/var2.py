# from itertools import *
# tab = '2467 15 58 178 2368 158 14 3456'.split()
# pic = 'ае аж бз бд вж вз гз гж ге де дз еж'.split()
# for var in permutations('абвгдежз'):
#     if all(str(var.index(y) + 1) in tab[var.index(x)] for x , y in pic):
#         print(*var)

#2)
# from itertools import *
# def f(x, y, z, w):
#     return ((not(x==y) and w) == (z <= x)) and w

# for a1, a2, a3, a4 in product([0, 1], repeat = 4):
#     table = [(1, 0, a1, 1), (1, 0, 1, a2), (0, 0, 1, a3), (0, 1, a4, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1, 1]:
#                 print(*p)

#5)
# ans = []
# for n in range(1, 1000):
#     b = hex(n)[2:]
#     avg = sum(map(int, str(n))) // len(str(n))
#     if avg > 5:
#         b = '1' + b
#     else:
#         b = '2' + b
#     r = int(b, 16)
#     if 310 < r < 350:
#         ans.append(n)
# print(min(ans))

#8)
# from itertools import *
# ans = []
# k = 0
# for x in product(sorted('КОРТ'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s.count('О') == 1 and s.count('Р') == 1:
#         ans.append(k)
# print(max(ans))

#9)
# k = 0
# for s in open('files/09-14.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a2 = [x for x in a if a.count(x) == 2]
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a2) == 4 and len(a1) == 2 and a[0] != a[1]:
#         k += 1
# print(k)

#14)
# for x in '0123456789abcd':
#     a = int(f'9{x}9{x}', 14) + int(f'a{x}90', 14)
#     if a % 8 == 0:
#         print(x, a // 8)

#16)
# from sys import *
# setrecursionlimit(10000000)
# def f(n):
#     if n >= 256:
#         return n
#     if n < 256:    
#         return 2*f(n+3) - f(n+4) + 3*n
# print(f(8800)/f(250))

#19-21)
def f(s, m):
    if s >= 61: return m % 2 == 0
    if m == 0: return 0
    h = [f(s+3, m-1), f(s+5, m-1), f(s*3, m-1)]
    return any(h) if (m-1)%2 == 0 else all(h)
print('19)', [s for s in range(1, 61) if not f(s, 1) and f(s, 2)])
print('20)', [s for s in range(1, 61) if not f(s, 1) and f(s, 3)])
print('21)', [s for s in range(1, 61) if not f(s, 2) and f(s, 4)])
