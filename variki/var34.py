# from itertools import *
# pic = 'аб бд бв вд вг ве ге де дк ек'.split()
# tab = '27 1567 67 5 246 2357 1236'.split() 
# for var in permutations('абвгдек'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#          print(*var)


# from math import *
# bit = ceil(log2(4080+17))
# byte = ceil(bit*257/8)
# ob = (byte*8388608)//2**20
# print(ob)


# x = 5*1296**2021 - 4*216**2022 + 3*36**2023 - 2*6**2024 - 2025
# k = 0
# while x > 0:
#     t = x % 36
#     if t %2 == 0: k += 1
#     x //= 36
# print(k)


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n < 10: return 1
#     return (n+3)*f(n-3)
# for i in range(0, 260000): f(i)
# t = (f(247563)//519 + 477*f(247560))//f(247557)
# print(t)


# def f(s1, s2, m):
#     if s1 + s2 >= 154: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+4, s2, m-1), f(s1*3, s2, m-1), f(s1, s2+4, m-1), f(s1, s2*3, m-1)]
#     return any(h) if (m-1) % 2 == 0 else all(h)
# #print('19)', [s for s in range(1, 142) if f(11, s, 2)])
# print('20)', [s for s in range(1, 142) if not f(11, s, 1) and f(11, s, 3)])
# print('21)', [s for s in range(1, 142) if not f(11, s, 2) and f(11 ,s, 4)])


f = [0]*250000
for n in range(250000):
    if n < 10:
        f[n] = 1
    else:
        f[n] = (n+3)*f[n-3]
print((f[247563]//519 - 477*f[247560])//f[247557])