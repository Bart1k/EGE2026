#5)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if sum(map(int, b)) % 2 == 0:
#         b = '10' + b[2:] + '0'
#     else:
#         b = '11' + b[2:] + '1'
#     r = int(b, 2)
#     if r > 480:
#         ans.append(n)
# print(min(ans))

#8)
# from itertools import *
# k = 0
# for x in product('012345678', repeat = 7):
#     s = ''.join(x)
#     if s[0] != '0':
#         if s[0] != '1' and s[0] != '3' and s[0] != '5' and s[0] != '7' and int(s[-1]) % 3 != 0 and s.count('6') > 0:
#             k += 1
# print(k)

#13)
# from ipaddress import *
# k = 0
# net = ip_network('211.46.0.0/255.255.128.0', 0)
# for ip in net:
#     t = bin(int(ip))[2:].zfill(32)
#     if t.count('1') % 4 == 0 and t[-2] + t[-1] == '11':
#         k += 1
# print(k)

#14)
# from string import *
# for x in printable[:18]:
#     t = int(f'11h{x}05', 18) + int(f'3f{x}54{x}8', 18) + int(f'g{x}{x}{x}9', 18)
#     if t % 14 == 0:
#         print(x, t//14)

#15)
# for x in range(2, 196):
#     if 196 % x == 0:
#         print(x)

# def f(x):
#     return (x%a!=0) <= ((x%28==0)<=(x%49!=0))
# for a in range(1000, 1, -1):
#     if all(f(x)== 1 for x in range(1, 1000)):
#         print(a)
#         break


#16)
# from functools import *
# @lru_cache(None)
# def f(n):
#     return g(n-1)
# @lru_cache(None)
# def g(n):
#     if n<= 9: return 3*n
#     return g(n-2) + 1
# for i in range(10, 100): g(i)
# for i in range(10, 50000): f(i)
# print(f(47955))

#24)
# from re import *
# s = open('files/24 (3).txt').readline()
# rm = r'([0-9]+[A-Z]+){80}[0-9]+'
# reg = rf'(?=({rm}))'
# m = max([i.group(1) for i in finditer(reg, s)], key=len)
# print(s.index(m))


#25)
# from fnmatch import *
# for x in range(0, 10**12, 84318):
#     s = str(x)
#     if fnmatch(s, '5*7?') and len(s) == len(set(s)):
#         print(x, x//84318)

#23)
def f(c, e):
    if c > e or c == 56: return 0
    if c == e: return 1
    if c < e: return f(c+3, e) + f(c+7, e) + f(c*3, e)
print(f(12, 40)*f(40,72)*f(72,89))