# from functools import *
# @lru_cache(None)
# def f(n):
#     if n < 31054: return f(n+4) + 3020
#     return 3*(g(n-2) - 15) 
# @lru_cache(None)
# def g(n):
#     if n >= 28: return g(n-5) - 15
#     return 3*n - 4
# for i in range(33000, 10, -1): f(i)
# print(f(15))

# def f(x, y):
#     return (78125 >= y + 4*x) or (a > x) and (a > y)

# pairs = []
# for x in range(1, 100000):
#     y_min = 78125 - 4*x + 1
#     if y_min > 0:
#         pairs.append((x, y_min))
# for a in range(1, 100000):
#     if all(f(x, y) for x, y in pairs):
#         print(a)
#         break

def f(x, y):
    return (x*y>a) or (x > y) or (74 > x)
for a in range(10000, 1, -1):
    if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
        print(a)
        break
