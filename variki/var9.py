# def f(c, e, c7=False, c10=False):
#     if c > e:
#         return 0
#     if c == e:
#         if (c7 and not c10) or (not c7 and c10):
#             return 1
#         else:
#             return 0
    
#     new_c7 = c7 or (c == 7)
#     new_c10 = c10 or (c == 10)
    
#     return f(c+1, e, new_c7, new_c10) + f(c+2, e, new_c7, new_c10) + f(c*3, e, new_c7, new_c10)

# print(f(1, 25))
    
# def f(c, e, c7, c10):
#     if c > e: return 0
#     if c == 7: 
#         c7 = True
#     if c == 10: 
#         c10 = True
#     if c == e: 
#         return c7 != c10  
#     return f(c+1, e, c7, c10) + f(c+2, e, c7, c10) + f(c*3, e, c7, c10)

# print(f(1, 25, False, False))


# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# for n in range(300000, 300100):
#     d = div(n)
#     if len(d) > 0:
#         p = [x for x in d if x % 2 != 0]
#         if sum(p) % 10 == 7:
#             print(n, sum(p))


# def f(s, m):
#     if s <= 20: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s-5, m-1), f(s-7, m-1), f(s//4, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)',[s for s in range(20 ,100) if not f(s, 1) and f(s, 2)])
# print('20)',[s for s in range(20 ,100) if not f(s, 1) and f(s, 3)])
# print('19)',[s for s in range(20 ,100) if not f(s, 2) and f(s, 4)])


# a = [int(x) for x in open('files/17шш.txt')]
# am = max([x for x in a if 1000<=x<=9999])
# ans = []
# for i in range(len(a) - 1):
#     if ((1000<=a[i]<=9999) + (1000<=a[i + 1]<=9999) == 1) and ((a[i]*a[i+1]) % am == 0):
#         ans.append(abs(a[i]*a[i+1]))
# print(len(ans),max(ans))

# from sys import *
# setrecursionlimit(10**7)
# def g(n):
#     if n < 15:
#         return n
#     if n >= 15:
#         return (n-8)*g(n-6)
# b = (g(40200) - 240*g(40194))//g(40188)
# print(b)

# def f(x, y):
#     return (3*x + y != 96) or (x <= y) or (a <= x)
# for a in range(1000, 0, -1):
#     if all(f(x, y) == 1 for x in range(0, 1000) for y in range(0, 1000)):
#         print(a)
#         break

# a = 2*16**2020 + 9*16**2021 - 2*4**2022 + 8**2023 -2*2**2024 - 65536
# k = 0
# while a > 0:
#     if a % 16 > 9:
#         k += 1
#     a //= 16
# print(k)

# from ipaddress import *
# net = ip_network('116.192.155.16/255.255.255.0', 0)
# k = 0
# for i in net:
#     t = str(bin(int(i))[2:])
#     if t[-1] == t[-2]:
#         k += 1
# print(k)
    

# from math import *
# for kod in range(1, 100000):
#     bit = ceil(log2(kod))
#     byte = ceil(120*bit/8)
#     if byte * 50000 >= 10*2**20:
#         print(kod)
#         break

# ans = []
# k = 0
# for s in open('files/09-24.txt'):
#     a = sorted([int(x) for x in s.split()])
#     k += 1
#     a1 = [x for x in a if a.count(x) == 1]
#     a2 = [x for x in a if x % 2 == 0]
#     if len(a1) == 5 and len(a2) == 3 and ((sum(a2)/len(a2)) == a[0]*2) and k == 1376:
#         print(sum(a))
# #         ans.append(k)
# # print(min(ans))

# from itertools import *
# k = 0
# ans = []
# for x in product(sorted('КОТА'), repeat = 5):
#     s = ''.join(x)
#     k += 1
#     if s.count('А') == 2 and 'КК' not in s and 'ОО' not in s and 'ТТ' not in s and 'АА' not in s:
#         ans.append(k)
# print(max(ans))

# a = (1920*1080*24*65*100) / 100
# b = a // 67108864
# print(b)