# from itertools import *
# def f(x):
#     P = 25<=x<=64
#     Q = 40<=x<=115
#     A = a1<=x<=a2
#     return P <= (((Q and (not A))) <= (not P))

# ox = [i/4 for i in range(24*4, 116*4)]
# m = []
# for a1, a2 in combinations(ox, 2):
#     if all(f(x)==1 for x in ox):
#         m.append(a2-a1)
# print(min(m))

# def f(x, y): return (x - 3*y < a) or (y > 400) or (x > 56)

# for a in range(1, 200):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)


# for a in range(1, 1000):
#     for x in range(1, 100000):
#         f = (a%9==0) and ((280%x==0)<=((a%x!=0)<=(730%x!=0)))
#         if f == 0:
#             break
#     else:
#         print(a)

# def f(x):
#     return (a%9==0) and ((280%x==0)<=((a%x!=0)<=(730%x!=0)))
# for a in range(1, 20000):
#     if all(f(x)==1 for x in range(1, 10000)):
#         print(a)
        

#ДЕЛ
# for a in range(1, 1000):
#     c = 0
#     for x in range(1, 10000):
#         if ((x%19!=0) or (x%13!=0)) <= (x%a!=0):
#             c += 1
#     if c == 9999:
#         print(a)

#конъюкция
# for a in range(0,1000):
#     flag = True
#     for x in range(0, 1000):
#         if ((x&105==0) <= ((x&58!=0) <= (x&a!=0))) == False:
#             flag = False
#             break
#     if flag == True:
#         print(a)
#         break


# for a in range(500, 1, -1):
#     flag = True
#     for x in range(0, 1000):
#         for y in range(0, 1000):
#             if ((2*x+y!=70) or (x < y) or (a < x)) == False:
#                 flag = False
#                 break
#         if flag == False:
#             break
#     if flag == True:
#         print(a)
#         break


# def f(x):
#     p = 25<=x<=64
#     q = 40<=x<=115
#     a = a1<=x<=a2
#     return p <= ((q and (not a)) <= (not q))
# ox = [dx for x in (25, 40, 64, 115) for dx in (x, x+0.1, x-0.1)]
# m = []
# for a1 in ox:
#     for a2 in ox:
#         if a2 > a1 and all(f(x)==1 for x in ox):
#             m.append(a2-a1)
# print(min(m))

# def f(x):
#     return (x&45!=0) <= ((x&32==0)<=(x&a!=0))
# for a in range(1, 10000):
#     if all(f(x)==1 for x in range(1, 10000)):
#         print(a)
#         break

# def f(x, y):
#     return (6*y-x<a) or (x>56) or (y>91)
# for a in range(1, 1000):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
#         break

# b = list(range(36, 76))
# c = list(range(60, 111))
# a = []
# for x in range(200):
#     if ((x not in a) <= ((x in b) == (x in c))) == False:
#         a.append(x)
# print(a)
# print(110-36)


# ans = []
# def f(x):
#     return (x % a != 0) <= ((x % 6 == 0) <= (x % 9 != 0))
# for a in range(1, 1000):
#     if all(f(x) == 1 for x in range(1, 1000)):
#         ans.append(a)
# print(max(ans))

# p = list(range(3, 39))
# q = list(range(21, 58))
# a = list(range(1, 200))
# for x in range(1, 200):
#     if (((x in p) <= (x not in q)) <= (x not in a)) == False:
#         a.remove(x)
# print(a)
# print(a[-1] - a[0])


# p = list(range(15, 51))
# q = list(range(35, 61))
# a = list(range(1, 200))
# for x in range(1, 200):
#     if (((x not in a) <= (x in p)) <= ((x in a) <= (x in q))) == False:
#         a.remove(x)
# print(a)
# print(a[-1] - a[0])


# def f(x, y):
#     A = 4 <= x <= 82
#     B = 211 % x == 0 and x not in [1, 211]
#     C = y % x == 0 and x not in [1, y]
#     return (B or not A) <= (not C)
# res = []
# for y in range(1, 10000):
#     D = [e for e in range(2, y) if y % e == 0]
#     if D and all(f(x, y) for x in range(1, 10000)):
#         res.append([len(D), y])
# print(max(res))




# def f(x, y):
#     a = 6 <= x <= 52
#     b = 153 % x == 0 and x != 1 and x != 153
#     c = y % x == 0 and x != 1 and x != y
#     return c and (a <= b)
# ans = []
# for y in range(1, 10000):
#     d = [e for e in range(2, y) if y % e == 0]
#     if d and all(f(x, y)==0 for x in range(1, 10000)):
#         ans.append(y)
# print(max(ans))


# def f(x):
#     a = a1 <= x <= a2
#     p = 25 <= x <= 64
#     q = 40 <= x <= 115
#     return p <= ((q and not a) <= (not p))
# ox = [y for x in (25, 40, 64, 115) for y in (x, x+0.01, x-0.01)]
# m = []
# for a1 in ox:
#     for a2 in ox:
#         if a2>a1 and all(f(x) == 1 for x in range(1, 1000)):
#             m.append(a2-a1)
# print(min(m))

# def f(x, y):
#     return (x + y <= 28) or (y <=  x+2) or (y >= a)
# for a in range(2000,1, -1):
#     if all(f(x, y) == 1 for x in range(1, 1000) for y in range(1, 1000)):
#         print(a)
        





# def f(x):
#     a = 100 <= x <= 200
#     b = 121 % x == 0 and x != 1 and x != 121
#     c = y % x == 0 and x != 1 and x != y
#     return c <= (a and (not b))
# for y in range(1, 100000):
#     if any(y%x==0 for x in range(2, y)):
#         if all(f(x) == 1 for x in range(1, 1000)):
#             print(y)
#             break


# def f(x):
#     p = 17 <= x <= 64
#     q = 40 <= x <= 115
#     a = a1 <= x <= a2
#     return p <= ((q and (not a)) <= (not p))
# ox = [y for x in (25, 64, 40, 115) for y in (x, x+0.01, x-0.01)]
# m = []
# for a1 in ox:
#     for a2 in ox:
#         if a2 > a1 and all(f(x) == 1 for x in range(1, 1000)):
#             m.append(a2 - a1)
# print(min(m))
#17 - 64    40 115    

# def f(x, y):
#     return (78125!=y + 4*x) or (a>x) and (a>y)
# pair = []
# for x in range(1, 100000):
#     y = 78125 - 4*x
#     if y > 0:
#         pair.append([x, y])
# for a in range(1, 100000):
#     if all(f(x, y) == 1 for x, y in pair):
#         print(a)
#         break



# def f(x, y):
#     return (x < a) and (y < 3*a) or (2*x + y > 128)
# pairs = []
# for x in range(1, 100000):
#     y = 128 - 2*x
#     if y > 0:
#         pairs.append([x, y])
# for a in range(1, 100000):
#     if all(f(x, y) for x, y in pairs):
#         print(a)
#         break


# def f(x, y, A):
#     return (x < 5 * y) or (y - x < A) or (x > 680)

# pairs = []
# for x in range(0, 100000):        
#     for y in range(0, x // 5 + 1):  
#         pairs.append((x, y))

# for A in range(0, 100000):
#     if all(f(x, y, A) for x, y in pairs):
#         print(A)
#         break



# for x in range(1, 1000):
#     if x % 18 == 0 and x % 42 == 0:
#         print(x)

# for x in range(2, 127):
#     if 126 % x == 0 and 70 % x == 0:
#         print(x)

# for x in range(1, 100):
#     if x >= 60 and x <= 80 and x % 22 == 0:
#         print(x)


# for x in range(2, 67):
#     if 66 % x == 0:
#         print(x)
 

# for x in range(1, 10000):
#     if x % 90 == 0 and x % 84 == 0:
#         print(x)
# print('----------------------')
# for c in range(2, 1261):
#     if 1260 % c == 0:
#         print(c)


# for x in range(1, 100000):
#     if x % 263 == 0 and x % 71 == 0:
#         print(x)




# for i in range(1, 100):
#     if (1280*960*i)*24 <= 1392640*180:
#         print(2**i)



# for i in range(1, 1000000):
#     if (4*192000*16*i) <= 967*2**23:
#         print(i, i/60)




for x in range(70, 91):
    if x % 16 == 0:
        print(x)