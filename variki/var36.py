#25
# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(7800001, 10**10):
#     if k == 5: break
#     d = [i for i in div(n) if p(i) and i != n]
#     if len(d) > 0:
#         m = max(d) + min(d)
#         if m % 100 == 63 and m % len(d) == 0:
#             print(n, m)
#             k += 1
            

#24
# s = open('files/24_26549 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while c.count('2025') > 50: c = c[1:]
#     if c.count('2025') == 50 and c.count('Y') >= 140 and c[-4]+c[-3]+c[-2]+c[-1]=='2025':
#         m = max(m, len(c))
# print(m)

#19-21
def f(s, m):
    if s <= 15: return m % 2 == 0
    if m == 0: return 0
    h = [f(s-3, m-1), f(s-7, m-1), f(s//4, m-1)]
    return any(h) if (m-1)%2==0 else all(h)
print('19)', [s for s in range(16, 100) if f(s, 2)])
print('20)', [s for s in range(16, 100) if not f(s, 1) and f(s, 3)])
print('21)', [s for s in range(16, 100) if not f(s, 2) and f(s, 4)])