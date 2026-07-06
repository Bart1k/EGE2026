# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if b.count('1') % 2 == 0:
#         b += '0'
#     else:
#         b += '0'
#     if b.count('1') % 2 == 0:
#         b += '0'
#     else:
#         b += '0'
#     r = int(b, 2)
#     if r > 130:
#         ans.append(r)
# print(min(ans))

#для СС <= 10(например для 3)
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

#для СС <= 36(например для 12 сс)
# def cc(x):
#     s = ''
#     d = '0123456789abcdefghigklmnopqrstuvwxyz'
#     while x > 0:
#         s = d[x%12] + s
#         x //= 12
#     return s


#3)
# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# for n in range(1, 1000):
#     b = cc(n)
#     b3 = cc(n % 3 * 4)
#     if n % 3 == 0:
#         b = '1' + b + '02'
#     else:
#         b += b3
#     r = int(b, 3)
#     if r < 199:
#         ans.append(n)
# print(max(ans))

#4)
# ans = []
# def cc(x):
#     s = ''
#     d = '0123456789abcde'
#     while x > 0:
#         s = d[x%12] + s
#         x //= 12
#     return s

# for n in range(12, 1000):
#     b = cc(n)
#     if n % 12 == 0:
#         b += b[-2:]
#     else:
#         b += cc(n%12*9)
#     r = int(b, 12)
#     if r > 300:
#         ans.append(r)
# print(min(ans))

#сложные задачи:
#1)строится 8-битная двоичная запись
#2)0 - 1; 1 - 0
#3)к полученному двоичному числу добавляется единица
#4)переводится в 10 сс
# for n in range(1, 128):
#     b = bin(n)[2:].zfill(8)
#     b = b.replace('1', '2').replace('0', '1').replace('2', '0') #меняем сначала 1 на другое,т к данные утериваются и неправильно выводит
#     r = int(b, 2) #можно поменять местами 3 пункт и 4
#     r += 1
#     if r == 153:
#         print(n)

#5)если кол-во знаяащих цифр двоичного числа четная,то в середину дописываем 1
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if len(b) % 2 == 0:
#         b = b[:len(b)//2] + '1' + b[len(b)//2:]
#     r = int(b, 2)
#     if r <= 26:
#         ans.append(n)
# print(max(ans))

# ans = []
# for n in range(1000, 10000):
#     b = bin(n)[2:]
#     n13 = n // 1000 + n % 100 // 10
#     n24 = n // 100 % 10 + n % 10
#     if (n13 == 13 and n24 == 15) or (n13 == 15 and n24 == 13):
#         ans.append(n)
# print(max(ans))

#2способ
# ans = []
# for n in range(1000, 10000):
#     d = [int(d) for d in str(n)]
#     a = d[0] + d[2]
#     b = d[1] + d[3]
#     if a < b:
#         r = int(str(a) + str(b))
#     else:
#         r = int(str(b) + str(a))
#     if r == 1315:
#         ans.append(n)
# print(max(ans))

#ДЗ
#1)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     b1 = b[::-1]
#     r = int(b1, 2)
#     if r == 13 and n <= 100:
#         ans.append(n)
# print(max(ans))

#2)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     b += str((sum(map(int, b)) % 2))
#     b += str((sum(map(int, b)) % 2))
#     r = int(b, 2)
#     if r < 80:
#         ans.append(n)
# print(len(ans))

#3)
# ans = []
# for n in range(1, 10000):
#     n2 = 2*n
#     b = bin(n2)[2:]
#     b += str(sum(map(int, b)) % 2)
#     b += str(sum(map(int, b)) % 2)
#     r = int(b, 2)
#     if r > 1017:
#         ans.append(n)
# print(min(ans))


#4)
# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if n % 2 == 0:
#         b = '1' + b + '0'
#     else:
#         b = '11' + b + '11'
#     r = int(b , 2)
#     if r > 52:
#         ans.append(r)
# print(min(ans))

# ans = []
# for n in range(1, 1000):
#     b = bin(n)[2:]
#     if sum(map(int, b)) % 2 == 0:
#         b = '10' + b[2:] + '0'
#     else:
#         b = '11' + b[2:] + '1'
#     r = int(b, 2)
#     if r < 35:
#         ans.append(n)
# print(max(ans))

# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 3) + s
#         x //= 3
#     return s

# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b = '1' + b + '02'
#     else:
#         b += cc(n % 3 * 4)
#     r = int(b, 3)
#     if r < 199:
#         ans.append(n)
# print(max(ans))

# ans = []
# def cc(x):
#     s = ''
#     while x > 0:
#         s = str(x % 6) + s
#         x //= 6
#     return s

# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b += b[:2]
#     else:
#         b += cc(n % 3 * 10)
#     r = int(b, 6)
#     if r > 680:
#         ans.append(r)
# print(min(ans))


# ans = []
# for n in range(2, 10000):
#     b = bin(n)[2:]
#     k1 = 0
#     k0 = 0
#     for i in range(len(b)):
#         if (i + 1) % 2 == 0 and b[i] == '1':
#             k1 += 1
#         if (i + 1) % 2 != 0 and b[i] == '0':
#             k0 += 1
#     r = abs(k1 - k0)
#     if r == 5:
#         ans.append(n)
# print(min(ans))

# ans = []
# for n in range(1000, 10000):
#     b = [int(d) for d in str(n)]
#     d1 = b[0] * b[1]
#     d2 = b[2] * b[3]
#     if d1 < d2:
#         r = int(str(d1) + str(d2))
#     else:
#         r = int(str(d2) + str(d1))
#         if r == 1214:
#             ans.append(n)
# print(max(ans))


# ans = []
# for n in range(100, 1000):
#     b = [int(d) for d in str(n)]
#     d1 = b[0] * b[1]
#     d2 = b[1] * b[2]
#     if d1 > d2:
#         r = int(str(d1) + str(d2))
#     else:
#         r = int(str(d2) + str(d1))
#     if r == 240:
#         ans.append(n)
# print(max(ans))


# ans = []
# for n in range(100, 1000):
#     b = [int(d) for d in str(n)]
#     d1 = b[0]**2 + b[1]**2
#     d2 = b[1]**2 + b[2]**2
#     if d1 > d2:
#         r = int(str(d1) + str(d2))
#     else:
#         r = int(str(d2) + str(d1))
#     if r == 9010:
#         ans.append(n)
# print(min(ans))    

# ans = []
# for n in range(100, 1000):
#     d = str(n)
#     a = [d[0] + d[1], d[0] + d[2], d[1] + d[0], d[1] + d[2], d[2] + d[0], d[2] + d[1]]
#     a = [int(x) for x in a if x[0] != '0']
#     r = max(a) - min(a)
#     if r == 5:
#         ans.append(n)
# print(min(ans))

# k = 0
# for n in range(100, 1000):
#     d = str(n)
#     a = [d[0] + d[1], d[0] + d[2] , d[1] + d[0] , d[1] + d[2] , d[2] + d[1] , d[2] + d[0]]
#     b = [int(x) for x in a if x[0] != '0']
#     r = max(b) - min(b)
#     if n >= 300 and n <= 400 and r == 20:
#         k += 1
# print(k)


# ans = []
# for n in range(10, 1000):
#     d = str(n)
#     a = []
#     for i in range(len(d) - 1):
#         a += [int(d[i] + d[i+1])]
#     r = max(a) - min(a)
#     if r == 44:
#         ans.append(n)
# print(min(ans))

# ans = []
# for n in range(2, 1000):
#     k1, k2 = 0, 0
#     d = str(n)
#     d = [int(c) for c in d]
#     k1 = sum(c for c in d if c % 2 == 0)
#     for i in range(len(d)):
#         if (i+1) % 2 == 0: k2+=d[i]
#     r = abs(k2 - k1)
#     if r == 9:
#         ans.append(n)
# print(min(ans))



def cc(x):
    if x == 0:
        return '0'
    digits = '0123456789abcdef'
    s = ''
    while x > 0:
        s = digits[x % 16] + s
        x //= 16
    return s

# Теперь оба вызова дадут одинаковый результат
print(len(hex(672622180843133398960527930293647425079729001498762297465106514728343521795421003848459610919417539811247343276394863001850752996350653247167805644595777481895424394129125944503357141931558754669741378302663414440246337819950502019782901921742469139792795106257904031994760268949911316111705385341748029824851500077392472179021627553860865100774031362224396707137173509274339670116503011036373913235029050705952060702964323730014)[2:]))

print(len(cc(672622180843133398960527930293647425079729001498762297465106514728343521795421003848459610919417539811247343276394863001850752996350653247167805644595777481895424394129125944503357141931558754669741378302663414440246337819950502019782901921742469139792795106257904031994760268949911316111705385341748029824851500077392472179021627553860865100774031362224396707137173509274339670116503011036373913235029050705952060702964323730014)))
# for n in range(1, 1000):
#     b = cc(n)
#     if n % 3 == 0:
#         b = '1' + b + '02'
#     else:
#         b += cc(n%3*4)
#     r = int(b, 3)
#     if r < 1234:
#         print(n)

