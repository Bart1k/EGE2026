#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 2 == 0:
#         b = b.replace('0', '1')
#     else:
#         b = b[0] + b[1:].replace('1', '00')
#     r = int(b, 2)
#     if r <= 600:
#         ans.append([r, n])
# print(max(ans))


#8)
# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('ТВОРИЛКА'), repeat = 6):
#     s = ''.join(x)
#     k += 1
#     if s == 'ВИКТОР':
#         ans.append(k)
#     if s == 'КИРИЛЛ':
#         ans.append(k)
# print(sum(ans))


#16)
# def f(n):
#     if n > 400:
#         return n**n
#     return n + 6 + f(n+12)
# print(f(72) - f(108))

#14)
# for x in range(2030, 1, -1):
#     t = 6**260 + 6**160 + 6**60 - x
#     k = 0
#     while t > 0:
#         if t % 6 == 0:
#             k += 1
#         t //= 6
#     if k == 202:
#         print(x)
#         break

#13)
# from ipaddress import *
# k = 0
# ip = ip_address('192.214.116.184')
# for mask in range(33):
#     net = ip_network(f'192.214.116.184/{mask}', 0)
#     if f'{int(net[0]):032b}'.count('1') % 5 == 0:
#         if net[0] < ip < net[-1]:
#             k += 1
# print(k)

#19-21)
# def f(s, m):
#     if s >= 471: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+4, m-1), f(s+7, m-1), f(s*4, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 471) if not f(s, 1) and f(s, 2)])
# print('19)', [s for s in range(1, 471) if not f(s, 1) and f(s, 3)])
# print('19)', [s for s in range(1, 471) if not f(s, 2) and f(s, 4)])
# print(103+104+105+106)

#24)
# from re import *
# s = open('files/24_20909.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'AB': k += 1
#     while k > 100:
#         if s[l] + s[l+1] == 'AB': k -= 1
#         l += 1
#     if k == 100:
#         m = max(m, r - l + 1)
# print(m)


#25)
def div(x):
    d = set()
    for i in range(1, int(x**0.5)+1):
        if x % i == 0:
            d |= {i, x//i}
    return sorted(d)
k = 0
for n in range(770000-1, 1, -1):
    if k == 5: break
    d = [i for i in div(n) if i != n]
    if len(d) > 0:
        a = sum(d)//len(d)
        if a % 100 == 12:
            print(n, a)
            k += 1


# from itertools import *
# def f(x, y, z, w):
#     return ((w <= z) == (x <= (not y))) and (x or z)
# for a1, a2 in product([0, 1], repeat = 2):
#     table = [(1, 0, 0, 1), (1, 1, 1, 0), (0, a1, 0, a2)]
#     if len(table) == len(set(table)):
#         for p in permutations('xyzw'):
#             if [f(**dict(zip(p, r))) for r in table] == [1, 0, 1]:
#                 print(*p)


# a = [int(x) for x in open('files/17_21595.txt')]
# am = [x for x in a if 1000<=abs(x)<=9999 and abs(x)%10==3]
# ans = []
# for i in range(len(a) - 2):
#     if a[i+2] > a[i+1] > a[i]:
#         if a[i+2] + a[i+1] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
#     if a[i+2] > a[i] > a[i+1]:
#         if a[i+2] + a[i] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
#     if a[i] > a[i+1] > a[i+2]:
#         if a[i+1] + a[i] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
#     if a[i] > a[i+2] > a[i+1]:
#         if a[i+2] + a[i] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
#     if a[i+1] > a[i] > a[i+2]:
#         if a[i+1] + a[i] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
#     if a[i+1] > a[i+2] > a[i]:
#         if a[i+1] + a[i+2] > len(am)**2:
#             ans.append(abs(a[i] + a[i+1] + a[i+2]))
# print(len(ans), max(ans))


# from itertools import *
# pic = 'af ae de df db bh bg cf cg eh gh'.split()
# tab = '23 168 158 578 347 27 456 234'.split()
# for var in permutations('abcdefgh'):
#     if all(str(var.index(y)+1) in tab[var.index(x)] for x, y in pic):
#         print(*var)

# from math import *
# for l in range(1000, 1, -1):
#     bit = ceil(log2(2050))
#     byte = ceil(bit*l/8)
#     if byte * 718  < 369*2**10:
#         print(l)
#         break


# k = 0
# for s in open('files/09-34.txt'):
#     a = sorted([int(x) for x in s.split()])
#     a1 = [x for x in a if 10 <= x <= 99]
#     a2 = [x for x in a if x % 5 == 0]
#     if (len(a1) == 6 and len(a2) > 0) or (len(a1) < 6 and len(a2) == 0):
#         k += 1
# print(k)



# from turtle import *
# r = 15
# screensize(3000, 3000)
# tracer(0)
# fd(25*r)
# rt(45)
# fd(50*r)
# up()
# bk(50*r)
# rt(45)
# fd(15*r)
# lt(90)
# fd(30*r)
# down()
# rt(180)
# fd(60*r)
# bk(5*r)
# rt(90)
# fd(31*r)
# up()
# for x in range(-50, 50):
#     for y in range(-50, 50):
#         goto(x*r, y*r)
#         dot(3, 'red')
# update()
# mainloop()
