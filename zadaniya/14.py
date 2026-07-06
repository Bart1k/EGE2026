#1)
# for x in range(1, 3001):
#     t = 9**150 + 9**30 - x
#     a = []
#     while t > 0:
#         a = [t % 9] + a
#         t //= 9
#     if a.count(0) == 122:
#         print(x)

#2)
# def cc(a, n):
#     a = a[::-1]
#     s = 0
#     for i in range(len(a)):
#         s += a[i]*n**i
#     return s
# for x in range(29):
#     a = cc([4, 6, 3, x, 7, 9, 2, 1], 29) + cc([8, 2, 4, 1, x, 1, 5, 3], 29)
#     if a % 28 == 0:
#         print(x, a // 28)


# for x in '0123456789abcdefghigklmnopqrs':
#     a = int(f'463{x}7921', 29) + int(f'8241{x}153', 29)
#     if a % 28 == 0:
#         print(a//28)

#3)
# for x in '0123456789abcdefghijklmno':
#     a = int(f'11353{x}12', 25) + int(f'135{x}21', 25)
#     if a % 24 == 0:
#         print(a//24)

#4)
# for x in range(1, 2401):
#     t = 7*9**210 + 6*9**110 - x
#     a = []
#     while t > 0:
#         a = [t % 9] + a
#         t //= 9
#     if a.count(0) == 100:
#         print(x)

#5)
# x = 2*2401**525 + 3*343**524 - 4*49**523 + 5*49**522 - 6*7**521 - 35
# k = 0
# while x > 0:
#     if x % 49 <= 9:
#         k+= 1
#     x //= 49
# print(k)

#6)
# for x in '0123456789abcdefghijklmnopqrst':
#     a = int(f'7{x}a9f', 30) + int(f'1b3{x}', 30)
#     if a % 29 == 0:
#         print(x, a // 29)

#7)
# x = 6*2401**1525 + 5*343**1524 - 4*49**1523 + 3*49**1522 - 2*7**1521 - 21
# k = 0
# while x > 0:
#     if x % 49 > 9:
#         k += 1
#     x //= 49
# print(k)

# for x in '0123456789abcdefghigklmno':
#     a = int(f'11353{x}12', 25) + int(f'135{x}21', 25)
#     if a % 24 == 0:
#         print(x, a//24)

# for x in range(1, 3001):
#     t = 9**150 + 9**30 - x
#     a = []
#     while t != 0:
#         a = [t%9]+a
#         t//=9
#     if a.count(0) == 122:
#         print(x)
#         break


# from string import *
# for x in printable[:29]:
#     a = int(f'463{x}7921', 29) + int(f'8241{x}153', 29)
#     if a%28==0:
#         print(x, a//28)

# m = []
# for x in range(1, 2031):
#     a = 7**170 + 7**100 - x
#     k = 0
#     while a > 0:
#         if a % 7 == 0:
#             k += 1
#         a //= 7
#     if k == 73:
#         print(x)
#     #m.append(k)
# #print(max(m))

# for x in range(1, 2031):
#     t = 3**100 - x
#     k = 0
#     while t > 0:
#         if t % 3 == 0:
#             k += 1
#         t //= 3
#     if k == 5:
#         print(x)

# for x in range(5000,1, -1):
#     t = 7*13**180 + 5*13**120 - x
#     c = 0
#     while t > 0:
#         if t % 13 == 0:
#             c += 1
#     if c == 60:
#         print(x)
#         break

# for p in range(18, 37):
#     f = int(f'22a12e', p) + int(f'2f1391', p) - int(f'1h05d0', p)
#     if f % 19 == 0:
#         print(f//19)

# for x in range(3000, 1, -1):
#     f = 9*11**210 + 8*11**150 - x
#     k = 0
#     while f:
#         if f % 11 == 0:
#             k += 1
#         f //= 11
#     if k == 60:
#         print(x)
#         break


# from string import *
# for x in printable[:29]:
#     f = int(f'923{x}874', 29) + int(f'524{x}6152', 29)
#     if f % 28 == 0:
#         print(f//28)

# f = 2*2187**2020 + 729**2021 - 2*243**2022 + 81**2023 - 2*27**2024 - 6561
# k = 0
# while f:
#     if f % 27 > 9:
#         k += 1
#     f //= 27
# print(k)

# for x in range(2005, 1, -1):
#     t = 4**163 * 5 + 12**62 - x
#     k = c = 0
#     while t > 0:
#         if t % 5 == 1:
#             k += 1
#         elif t % 5 == 4:  
#             c += 1
#         t //= 5 
#     if k < c:
#         print(x)
#         break


# m = 0
# for x in range(1, 7291):
#     t = 27**298 + 27**269 - x
#     k = 0
#     while t > 0:
#         if t % 27 == 0:
#             k += 1
#         t //= 27
#     m = max(m, k)
# print(m)



# t = 14**1402 + 28**501 - 14**51 - 1400
# k = 0
# while t > 0:
#     if t % 14 == 12:
#         k += 1
#     t //= 14
# print(k)




# from string import *
# def int(s, n):
#     s = s[::-1]
#     sm = 0
#     for i in range(len(s)):
#         sm += printable.index(s[i])*n**i
#     return sm

# for x in printable[:37]:
#     a = int(f'98{x}31', 37) + int(f'1{x}924', 37)
#     if a % 21 == 0:
#         print(x, a//21)



# for x in range(1000000, 1, -1):
#     if x % 37 == 0 and x % 3737 == 0:
#         print(x)


from string import *

def f(s, n):
    s = s[::-1]
    sm = 0
    for i in range(len(s)):
        sm += printable.index(s[i])*n**i
    return sm

for x in printable[:37]:
    a = f(f'98{x}31', 37) + f(f'1{x}924', 37)
    if a % 21 == 0:
        print(x, a//21)


