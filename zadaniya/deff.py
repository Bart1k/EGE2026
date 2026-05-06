#ПРОСТЫЕ ЧИСЛА
# def prime(x):
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             return False
#         return x != 0
# print(prime(53))

#1)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x%7) + s
#         x //= 7
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     b = str(n%5)+b+str(n%3)
#     r = int(b, 7)
#     if r > 99 and r < 1000:
#         ans.append(r)
# print(max(ans))

#2)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if (b.count('1') + b.count('2')) % 2 == 0:
#         b += '0'
#     else:
#         b += '1'
#     if (b.count('1') + b.count('2')) % 2 == 0:
#         b += '0'
#     else:
#         b += '1'
#     r = int(b, 3)
#     if r > 337:
#         ans.append(r)
# print(min(ans))


# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# for n in range(1, 1000):
#     b = cc(n)
#     if n % 5 == 0:
#         b += '02'
#     else:
#         b += cc(n%5*3)[-2:]
#     r = int(b, 3)
#     if r == 192:
#         print(n)


# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 5) + s
#         x //= 5
#     return s

# ans = []
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 5 == 0 or n % 5 == 2 or n % 5 == 4:
#         b += cc(sum(map(int, b)))
#     else:
#         b = '21' + b
#     r = int(b, 5)
#     if r <= 320:
#         ans.append(n)
# print(max(ans))


# def f(n):
#     if n == 0:
#         return 0
#     if n > 0 and n % 2 == 0:
#         return f(n/2)
#     if n % 2 != 0:
#         return 1 + f(n-1)

# ans = []
# for i in range(1, 10000):
#     if f(i) == 12:
#         ans.append(i)
# print(min(ans))


# def f(n):
#     if n == 1 or n == 2:
#         return 1
#     else:
#         return f(n-1)*n**2 - f(n-2)

# print(f(6))


# def f(n):
#     if n > 15:
#         return n*n + n*2
#     return f(n+2) + 2*f(n+1)

# c = 0
# for i in range(1, 1001):
#     if f(i) % 5 == 0:
#         c += 1
# print(c)

def f(n):
    if n < 6:
        return 2 * n + 1
    elif n > 5 and n % 3 == 0:
        return 2 * f(n-1) + f(n//2) + n
    elif n > 5 and n % 3 != 0:
        return 2*n*n + f(n-1) + f(n//2)
    
t = f(99)
b = map(int, str(t))
b2 = sum([int(i) for i in b if i % 2 == 0])
print(b2)