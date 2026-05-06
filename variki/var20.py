# from itertools import *
# pic = 'ab ae bf bc cf cd df de ef eg fg'.split()
# tab = '237 135 124567 357 2346 35 134'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return (not w) <= ((y or (not z)) == (x <= (not y)))
# for a1,a2,a3,a4,a5,a6,a7,a8 in product([0,1], repeat = 8):
#     table = [(a1,1,a2,a3), (1, a4, a5, 1), (1, 1, a6, 1), (a7, 1, a8, 1)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [0, 0, 0, 0]:
#                 print(*p)


# from itertools import *
# k = 0
# for x in product('МИРАЖ', repeat = 5):
#     s = ''.join(x)
#     if s.count('И') <= 1 and s.count('А') <= 1:
#         k += 1
# print(k)

# from ipaddress import *
# net = ip_network('112.208.0.0/255.255.224.0', 0)
# k = 0
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if t[-1] == t[-2] == t[-3]:
#         k += 1
# print(k)

# k = 0
# for x in range(1, 2031):
#     t = 7**170 + 7**100 - x
#     while t > 0:
#         if t % 7 == 0: 
#             k += 1
#         t //= 7
#     if k == 71:
#         print(x)

# b = list(range(36, 52))
# mn = 10010201203102301023
# for a1 in range(1, 250):
#     for a2 in range(1, 250):
#         flag = 0
#         a = list(range(a1, a2))
#         for x in range(1, 500):
#             if ((x in a) or ((x in b) <= (x % 5 != 0))) == False:
#                 flag = 1
#                 break
#         if flag == 0:
#             mn = min(len(a)-1, mn)
# print(mn)


# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n >= 50000:
#         return 2
#     if n < 50000 and n % 2 == 0:
#         return f(n + 2) - n
#     if n < 50000 and n % 2 != 0:
#         return f(n+2) + 7
# print(f(12) - f(4))


# def f(s1, s2, m):
#     if s1 + s2 >= 169: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+4,s2, m-1), f(s1*2,s2,m-1), f(s1*3, s2, m-1), f(s1, s2+4, m-1), f(s1, s2*2, m-1), f(s1, s2*3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 153) if not f(15, s, 1) and f(15, s, 2)])
# print('19)', [s for s in range(1, 153) if not f(15, s, 1) and f(15, s, 3)])
# print('19)', [s for s in range(1, 153) if not f(15, s, 2) and not f(15, s, 4) and f(15, s, 6)])


from re import *
s = open('files/Задание_24__7ajcf.txt').readline()
exp = r'([CDF][AO])+'
m = 0
ans = []
t = finditer(exp , s)
for i in t:
    k = i.group()
    if len(k) > m:
        m = len(k)
        ans.append(m)
print(max(ans)/2)


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# ans = []
# for n in range(11111, 22223):
#     d = div(n)
#     k = [i for i in d if str(i) == str(i)[::-1] and len(str(i)) >= 2]
#     if len(d) > 0 and len(k) > 0:
#         ans.append(n)
# print(len(ans))


# def f(c, e):
#     if c < e: return 0
#     if c == e: return 1
#     if c > e: return f(c-2, e) + f(c-3, e) + f(c**0.5, e)
# print(f(25,3))


# a = [int(x) for x in open('files/17-2__7byhg.txt')]
# am = min([x for x in a if 100<=abs(x)<=999 and str(abs(x))[0] == '5'])
# print(am)
# ans = []
# for i in range(len(a) - 2):
#     if ((a[i]%10==4)+(a[i+1]%10==4)+(a[i+2]%10==4) == 1) and ((a[i]+a[i+1]+a[i+2])%am != 0):
#         ans.append(a[i] + a[i+1] + a[i+2])
# print(len(ans), max(ans))


# from math import *
# for kod in range(1, 200):
#     bit = ceil(log2(kod))
#     byte = ceil(7*bit/8)
#     if byte*350 <= 1750:
#         print(kod)

# from turtle import *
# tracer(0)
# screensize(3000, 3000)
# r = 50
# for i in range(3):
#     fd(7*r)
#     rt(120)
# up()
# for x in range(-50, 50):
#     for y in range(-50 ,50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()