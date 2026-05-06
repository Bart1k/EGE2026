# def f(c, e):
#     if c > e or c == 15: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c*2, e) + f(c*3, e)
# print(f(1, 11)*f(11, 25))

# def div(x):
#     d = []
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d.append(i)
#             d.append(x//i)
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2,int(x**0.5)+1))
# ans = []
# k = 0
# for n in range(268312, 336493):
#     d = [i for i in div(n) if p(i)]
#     if len(d) == 2 and len(set(d)) == 2 and d[0]*d[-1] == n:
#         ans.append(n)
#         k += 1
# print(k, min(ans))


# s = open('files/24__7h51q.txt').readline()
# s= s.replace('2','1').replace('3','1').replace('4','1').replace('5','1').replace('6','1')
# s = s.replace('*', '-').replace('B', ' ').replace('C', ' ').replace('D', ' ')
# s = s.replace('1A', '1 A').replace('--', '- -').replace('AA', 'A A').replace('-A', '- A').replace('A-', 'A -')
# s = sorted(s.split(), key = len, reverse = 1)
# for i in s:
#     if i[-1] == '-':
#         i = i[:-1]
#     if i[0] == 'A' and i.count('A') == 1:
#         print(i, len(i))
#         break


# def f(s, m):
#     if s >= 80: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+2, m-1), f(s+3, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 80) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 80) if not f(s, 1) and f(s, 3)])
# print('21)', [s for s in range(1, 80) if not f(s, 2) and f(s, 4)])

# from sys import *
# setrecursionlimit(10**6)
# def f(n):
#     if n < 3: 
#         return n
#     if n >= 3:
#         return (n-1)*f(n-2)
# t = (f(2024)-f(2022))//f(2020)
# print(t)

# p = list(range(15, 40))
# q = list(range(44, 58))
# a = list(range(1, 200))
# for x in range(1, 200):
#     if (((x in a) <= (x in p)) or (x in q)) == False:
#         a.remove(x)
# print(a)
# print(39-15)
# print(57-44)


# from string import *
# for x in printable[:22]:
#     t = int(f'98{x}79641', 22) + int(f'25{x}49', 22) + int(f'63{x}5', 22)
#     if t % 21 == 0:
#         print(x, t // 21)

from ipaddress import *
net = ip_network('205.182.128.0/255.255.192.0', 0)
ans = []
for ip in net:
    i = bin(int(ip))[2:].zfill(32)
    if i[16:24].count('0') == i[16:24].count('1'):
        ans.append(ip)
print(len(ans))


# from math import *
# for kod in range(1, 100000):
#     bit = ceil(log2(kod))
#     byte = ceil(bit*6/8)
#     if byte*107 <= 1177:
#         print(kod)
#         break


# from itertools import *
# k = 0
# for x in product('0123456789', repeat = 8):
#     s = ''.join(x)
#     if s[0] != '0':
#         for c in '02468': s = s.replace(c, '2')
#         for c in '13579': s = s.replace(c, '1')
#         if '22' not in s and '11' not in s:
#             k += 1
# print(k)


# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 3 == 0 or n % 3 == 1:
#         b += b[:2]
#     if n % 3 == 2:
#         t = b.count('0')
#         b += bin(t)[2:]
#     r = int(b, 2)
#     if r > 122:
#         ans.append(n)
# print(min(ans))

# k = 0
# for s in open('files/09-29.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a1 = [x for x in a if a.count(x) == 1]
#     if len(a1) == 7 and (((a[0] + a[-1])*4) > ((a[1]+a[2]+a[3]+a[4]+a[5])*2)):
#         k += 1
# print(k)


# print((81*2**23//(4*36000*24))/60)


# from turtle import *
# tracer(0)
# r = 10
# screensize(2000, 2000)
# for i in range(2):
#     fd(10*r)
#     rt(90)
#     fd(20*r)
#     rt(90)
# up()
# fd(3*r)
# rt(90)
# fd(5*r)
# lt(90)
# down()
# for i in range(2):
#     fd(70*r)
#     rt(90)
#     fd(80*r)
#     rt(90)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# mainloop()
# update()


# from itertools import *
# pic = 'ac ag bd bc cd ce cf cg de ef fg'.split()
# tab = '234567 17 157 156 134 14 123'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(x)+1) in tab[var.index(y)] for x, y in pic):
#         print(*var)