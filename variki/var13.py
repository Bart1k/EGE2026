# def f(a, prev_command, count, b):
#     if a > b:
#         return 0  
#     if a == b:
#         return 1  

#     result = 0  
#     if prev_command != 1 or count < 2:
#         if prev_command == 1:
#             new_count = count + 1
#         else:
#             new_count = 1
#         result += f(a + 1, 1, new_count, b)

#     if prev_command != 2 or count < 2:

#         if prev_command == 2:
#             new_count = count + 1
#         else:                                                                                                                                                                                                 
#             new_count = 1

#         result += f(a * 2, 2, new_count, b)

#     return result  


# print(f(1, 0, 0, 16))


# s = open('files/24-5.txt').readline()
# m = 0
# for c in '123456789': s = s.replace(c, '1')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if len(c)>0 and c[0] == '1' and c[-1] == '1' and c.count('+') == 0 and c.count('*')==1 and '**' not in c and c[0]!='0':
#             m = max(m, len(c))
# print(m)


# def f(s, m):
#     if s >= 67: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s+3, m-1), f(s+5, m-1), f(s*2, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 67) if not f(s, 1) and f(s, 2)])
# print('19)', [s for s in range(1, 67) if not f(s, 1) and f(s, 3)])
# print('19)', [s for s in range(1, 67) if not f(s, 2) and f(s, 4)])

# from fnmatch import *
# for x in range(0, 10**9, 1975):
#     if fnmatch(str(x), '1*3577?0'):
#         print(x, x//1975)

# from sys import *
# setrecursionlimit(10**9)
# def f(n):
#     if n > 2024:
#         return n
#     if n <= 2024:
#         return n*f(n+1)
# print(f(2022)/f(2024))

# def f(x, y):
#     return (x+2*y<a) or (y > x) or (x > 60)
# for a in range(0, 500):
#     if all(f(x, y) == 1 for x in range(0, 500) for y in range(0, 500)):
#         print(a)
#         break

# k = 0
# for x in range(1, 2030):
#     t = 7**170 + 7**100 - x
#     if t % 7 == 0:
#         k += 1
#     t //= 7
#     if k == 71:
#         print(x)

# from ipaddress import *
# net = ip_network("162.115.138.246/255.255.252.0", strict=False)
# host_number = int(ip_address("162.115.138.246")) - int(net.network_address)
# print(host_number)
