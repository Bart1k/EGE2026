# for x in range(1, 27001):
#     t = 3*27**9 + 2*27**6 + 27**3 - x
#     k = 0
#     while t > 0:
#         if t % 27 == 0:
#             k += 1
#         t //= 27
#     if k == 6:
#         print(x)
#         break


# from functools import *
# @lru_cache(None)
# def f(n):
#     if n >= 19: return f(n-4) + 3580
#     if n < 19: return 6*(g(n-7) - 36)
# @lru_cache(None)
# def g(n):
#     if n >= 248045: return n / 20  + 28
#     if n < 248045: return g(n+9) - 4
# for i in range(248046, 1, -1): g(i)
# for i in range(1, 700): f(i)
# print(f(673))



def div(x):
    d = set()
    for i in range(2, int(x**0.5) + 1):
        if x % i == 0:
            d |= {i, x//i}
    return sorted(d)

k = 0
for n in range(1350051, 1351052):
    if k == 5: break
    d = [i for i in div(n) if i % 100 == 11 and i != 11]
    if len(d) > 0:
        print(n, d[0])
        k += 1