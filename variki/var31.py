# s = open('files/24_23762.txt').readline()
# l = k1 = k2 = m = 0
# for r in range(len(s)):
#     if s[r-3] + s[r-2] + s[r-1] + s[r] == '2025': k1 += 1
#     if s[r] == 'Y': k2 += 1
#     while k2 > 80:
#         if s[l] + s[l+1] + s[l+2] + s[l+3] == '2025': k1 -= 1
#         if s[l] == 'Y': k2 -= 1
#         l += 1
#     if k1 >= 90 and k2 == 80:
#         m = max(m, r-l+1)
# print(m)


# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if  x% i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(800001, 10**10):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 1:
#         m = d[0] + d[-1]
#         if m % 10 == 4:
#             print(n, m)
#             k += 1


# from functools import *
# @lru_cache(None)
# def f(n):
#     return 2*(g(n-3) + 8)
# @lru_cache(None)
# def g(n):
#     if n < 10: return 2*n
#     return g(n-2)+1
# for i in range(10, 10000): g(i)
# for i in range(1, 16000): f(i)
# print(f(15548))


f = open('files/26_23570.txt')
n, k = [int(x) for x in f.readline().split()]
moc = [int(f.readline()) for i in range(n)]
snegm = [10**20]*1001
for i in range(k):
    m, p = [int(x) for x in f.readline().split()]
    snegm[m] = min(snegm[m], p)
snegm = [[i, snegm[i]] for i in range(1, 1001)]
snegm.sort(key = lambda x: [x[1], x[0]])
mp = []
mm = []
for x in moc:
    for m, p in snegm:
        if m >= x:
            mm.append(m)
            mp.append(p)
            break
print(sum(mp), max(mm))