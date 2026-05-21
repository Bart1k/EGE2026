# from itertools import *
# def f(x, y, z, w):
#     return (w <= (not(z <= x))) or y
# for a1, a2, a3, a4,a5, a6, a7 in product([0, 1], repeat = 7):
#     table = [(1 ,a1, a2, a3), (0, 1 ,0, a4), (a5, 0, a6, a7)]
#     if len(table) == len(set(table)):
#         for p in permutations('zxwy'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0]:
#                 print(*p)


# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%7) + s
#         x //= 7
#     return s
# for n in range(1, 1000):
#     b = cc(n)
#     if sum(map(int ,b)) % 2 == 0:
#         b += '555'
#     else:
#         b = '33' + b + '6'
#     r = int(b, 7)
#     if r < 12717:
#         print(n)


# from itertools import *
# k = 0
# for x in product('0123456789abcdef', repeat = 4):
#     s = ''.join(x)
#     if s[0] !='0':
#         if s.count('3') == 1 and all(s[i]!=s[i+1] for i in range(len(s) - 1)):
#             k += 1
# print(k)

# k = 0
# ans = []
# for s in open('files/09-39.txt'):
#     a = [int(x) for x in s.split()]
#     k += 1
#     if (a[0]>=a[1]>=a[2]>=a[3]>a[4]>=a[5]>=a[6]) and ((a[0]+a[-1])//2 > sum(a[1:-1])//5):
#         ans.append(k)
#     if k == 2:
#         print(sum(a))
# print(min(ans))


# a = [int(x) for x in open('files/17_23376.txt')]
# am = max([x for x in a if x > 0 and 10000<=x<=99999 and x % 100 == 37])

# ans = []
# for i in range(len(a) - 1):
#     if ((10000<=abs(a[i])<=99999) + (10000<=abs(a[i+1])<=99999)) == 1 and (a[i]+a[i+1])**2 > am**2:
#         ans.append(a[i]+a[i+1])
# print(len(ans), max(ans))


# from re import *
# s = open('files/24_23568.txt').readline()
# rg = r'([A-Z][0-9]+[A-Z])'
# m = 0
# reg = rf'(?=({rg}))'
# for i in finditer(reg, s):
#     t = i.group(1)
#     start_index = i.start()
#     if t[0] == t[-1]:
#         m = max(m, len(t))
#     if m == 1952:
#         print(start_index)
#         break
# print(m)


def fact(x):
    i = 2
    d = []
    while i**2 < x:
        while x % i == 0:
            d.append(i)
            x //= i
        i += 1
    if x > 1:
        d.append(x)
    return sorted(d)
k = 0
for n in range(6086056, 10**10):
    if k == 5: break
    d = fact(n)
    if len(d) == 2 and str(d[0]).count('6')==1 and str(d[1]).count('6')==1:
        print(n, max(d))
        k += 1
