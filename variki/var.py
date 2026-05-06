# from itertools import *
# pic = 'ag ae bf bc bd ce cg de fg'.split()
# tab = '237 156 15 56 234 247 16'.split()
# for var in permutations('abcdefg'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from itertools import *
# def f(x, y, z, w):
#     return ((y <= x) or ((not z) and w)) == (w == x)
# for a1, a2, a3 in product([0,1], repeat = 3):
#     table = [(a1, 1, 0, 0), (0, 0, 0, 1), (0, 1, a2, a3)]
#     for p in permutations('xyzw'):
#         if len(table) == len(set(table)):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 1, 1]:
#                 print(*p)

ans = []
for n in range(2, 1000):
    b = bin(n)[2:]
    for i in range(2):
        if b.count('0') == b.count('1'):
            b += b[-1]
        elif b.count('1') > b.count('0'):
            b += '0'
        else:
            b += '1'
    r = int(b, 2)
    if n < 300 and r % 3 == 0 and r % 6 != 0:
        ans.append(n)
print(max(ans))
         
# from itertools import *
# k = 0
# for x in permutations('01234567', 7):
#     s = ''.join(x)
#     if s[0] != '0':
#         s = s.replace('3', '1').replace('5', '1').replace('7', '1').replace('0', '2').replace('4', '2').replace('6', '2')
#         if '11' not in s and '22' not in s:
#             k += 1
# print(k)

# k = 0
# for s in open('files/09-21.txt'):
#     a = [int(x) for x in s.split()]
#     a2 = [x for x in a if a.count(x) > 1]
#     a1 = [x for x in a if a.count(x) == 1]
#     if sum(a2) < sum(a1) and len(a2) > len(a1):
#         k += 1
# print(k)
        
# def f(n):
#     if n >= 2025:
#         return n
#     return n + f(n+2)
# print(f(2022) - f(2023))


# def f(s, m):
#     if s >= 55: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+2, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 55) if not f(s, 1) and f(s, 2)])
# print('20)', [s for s in range(1, 55) if not f(s, 1) and f(s, 3)])
# print('19)', [s for s in range(1, 55) if not f(s, 2) and f(s, 4)])

# a = set()
# def f(n, c): #n - текущее число на доске c - кол-во выполненных команд
#     if c == 6:
#         a.add(n)
#     else:
#         f(n+1, c+1)
#         f(n+10, c+1)
#         f(n*3, c+1)
# print(len(a))


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# for n in range(100812, 100924):
#     d = div(n)
#     if len(d) == 6:
#         print(d[-2], d[-1])

# a = [int(x) for x in open('files/17-100.txt')]
# ans = []

# for i in range(len(a) - 1):
#     if (a[i] + a[i+1]) % 134 == 0:
#         ans.append(a[i] + a[i+1])
# print(len(ans), max(ans))

# x = 6*3**1520 + 9**321 + 3**407 -2022
# k = 0
# while x > 0:
#     if x % 27 == 0:
#         k += 1
#     x //= 27
# print(k)

# from ipaddress import *
# for mask in range(33):
#     net = ip_network(f'230.5.60.68/{mask}', 0)
#     print(net, mask)
#     print(2**6)

from turtle import *
tracer(0)
screensize(1000, 1000)
r = 20
for i in range(12):
    for i in range(15):
        fd(2*r)
        rt(90)
    fd(5*r)
up()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x*r,y*r)
        dot(3, 'red')
mainloop()
update()