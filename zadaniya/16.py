# f = [0]*1000
# for n in range(11000):
#     if n < 0:
#         f[n] == 2
#     elif n % 3 == 0 and n > 0:
#         f[n] = 9*n + f[n-3]
#     elif n > 0 and n % 3 != 0:
#         f[n] = n + f[n-1]
# print(f[10344] - f[10342])


# F = [0] * 10**6
# G = [0] * 10**6
# for n in range(250_000, 0, -1):
#     if n >= 248_045:
#         G[n] = n / 20 + 28
#     if n < 248_045:
#         G[n] = G[n+9] - 4

# for n in range(0, 250_000):
#     if n >= 19:
#         F[n] = F[n-4] + 3580
#     if n < 19:
#         F[n] = 6*(G[n-7] - 36)

# print(F[673])


# from functools import *
# @lru_cache(None)
# def g(n):
#     if n >= 28: return g(n-5) - 15
#     return 3*n - 4
# @lru_cache(None)
# def f(n):
#     if n < 31054: return f(n+4) + 3020
#     return 3*(g(n-2)  - 15)
# for i in range(5, 310600): g(i)
# for i in range(310600, 5, -1): f(i)
# print(f(15))





# from functools import *
# @lru_cache(None)
# def f(n):
#     if n >= 128: return f(n-5) + 1092
#     return 5*g(n-7) + 29
# @lru_cache(None)
# def g(n):
#     if n > 303728: return n - 15
#     return g(n+8)/2-109
# for i in range(3038000, 20, -1): g(i)
# for i in range(1, 303800): f(i)

# print(f(2049))


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n > 40: return f(n-4) + 3020
#     return 3*(g(n-2) - 15)
# @lru_cache(None)
# def g(n):
#     if n >= 301208: return 10*n + 50
#     return g(n+7) - 21
# for i in range(301250, 2025, -1): g(i)
# for i in range(38, 301250): f(i)
# print(f(2026))



# from functools import *
# @lru_cache(100)
# def f(n):
#     if n >= 19: return f(n-4) + 3580
#     return 6*(g(n-7) - 36)
# @lru_cache(None)
# def g(n):
#     if n >= 248045: return n/20 + 28
#     return g(n+9) - 4
# for i in range(250000, 30, -1): g(i)
# for i in range(30, 250000): f(i)
# print(f(673))

# from functools import *
# @lru_cache(None)
# def f(n):
#     if n > 30: return f(n-6) + 2048
#     return 3*(g(n-5) + 13)
# @lru_cache(None)
# def g(n): 
#     if n >= 221337: return 2*n + 50
#     return g(n+11) - 48
# for i in range(222500, 1, -1): g(i)
# for i in range(1, 222500): f(i)
# print(f(5078))



from functools import *

# @lru_cache(None)
# def f(n):
#     if n == 1: return 1
#     if n % 2 == 0: return n + f(n-1)
#     if n % 2 != 0: return 3*f(n-2)
# for i in range(1, 100): f(i)
# print(f(30))


# @lru_cache(None)
# def f(n):
#     return 2*(g(n-3) + 8)
# @lru_cache(None)
# def g(n):
#     if n < 10: return 2*n
#     if n >= 10: return g(n-2) + 1
# for i in range(10, 16000): g(i)
# for i in range(1, 16000): f(i)
# print(f(15548))


# def f(c, e):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c+2, e) + f(c*4, e)
# print(f(2, 17))


# @lru_cache(100)
# def f(n):
#     if n < 10: return 3
#     return (n+4)*f(n-5)

# for i in range(11, 257500): f(i)
# print((f(257487)//683 + 67*f(257477))//f(257472))


# @lru_cache(10000)
# def f(n):
#     if n == 1: return 1
#     if n > 1: return f(n-1)*n
# for i in range(2, 210500): f(i)
# print(f(200026)//f(200025))


# def f(n):
#     if n == 17256: return 1725800
#     return (n-1)*f(n-1)
# print((f(17258)+3*f(17257))/f(17256))




# def f(n):
#     if n == 3236: return 2*323800
#     return n*f(n-1)
# print((f(3238)/2 + f(3237))/f(3236))


