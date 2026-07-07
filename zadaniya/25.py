# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d.add(i)
#             d.add(x//i)
#     return sorted(d)
# for x in range(193136, 193224):
#     d = div(x)
#     if len(d) == 6:
#         print(d)

#3 делителя не считая 1 и самого числа
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):#с двойки
#         if x % i == 0:
#             d.add(i)
#             d.add(x//i)
#     return sorted(d)
# for x in range(81234, 134690):
#     d = div(x)
#     if len(d) == 3:
#         print(d)

#пусть F - разность макс и мин делителей
# def div(x):
#     d =set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d.add(i)
#             d.add(x//i)
#     return sorted(d)
# for x in range(800001, 800100):
#     d= div(x)
#     if len(d) > 0:
#         F = max(d) - min(d)
#         if F != 0 and F % 10 == 4:
#             print(x, F)


#функция для поиск простых чисел
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

#все делители простые
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# for x in range(650001, 650500):
#     d = [i for i in div(x) if p(i)]
#     if sum(d) % 100 == 25:
#         print(x, sum(d))

#маски
# from fnmatch import *
# for x in range(0, 10**10, 18579):
#     if fnmatch(str(x), '54?1?3*7'):
#         print(x, x//18579)

#1)
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x // i}
#     return sorted(d)
# for x in range(1125001, 1125100):
#     d = [i for i in div(x) if i%10 == 7 and i != 7]
#     if len(d) > 0:
#         print(x, d[0])


#2)
# from fnmatch import *
# for x in range(0, 10**10, 7993):
#     if fnmatch(str(x), '4*4736*1'):
#         print(x, x//7993)

#3)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# for x in range(5_400_001, 5_600_000):
#     d = [i for i in div(x) if p(i)]
#     if len(d) > 0:
#         m = d[0] + d[-1]
#         if m != 0 and m > 60000 and m == int(str(m)[::-1]):
#             print(x, m)

# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

# for x in range(6086056, 6100000):
#     d = [i for i in div(x) if p(i)]
#     if len(d) == 2 and d[0]*d[1] == x and str(d[0]).count('6') == 1 and str(d[1]).count('6') == 1:
#         print(x, max(d))

#     if len(d) == 1 and d[0]**2 == x and str(d[0]).count('6') == 1:
#         print(x, max(d))


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2,int(x**0.5)+1))
# k = 0
# for x in range(7305678, 7306999):
#     d = [i for i in div(x) if p(i)]
#     if str(sum(d)) == str(sum(d))[::-1] and len(d) == 4:
#         print(x, sum(d))
#         k += 1
#         if k == 5:
#             break

# def div(n):
#     d = []
#     i = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n //= i
#         else:
#             i += 1
#     d.append(n)
#     return d
# k = 0
# for n in range(7305679, 10**9):
#     if k == 5: break
#     d = div(n)
#     if len(d) == 4 and str(sum(d))==str(sum(d))[::-1]:
#         print(n, sum(d))
#         k += 1

# from fnmatch import *
# for x in range(0, 10**10, 1917):
#     if fnmatch(str(x), '3?12?14*5'):
#         print(x, x//1917)

# def f(n):
#     d = []
#     i = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n //= i
#         else:
#             i += 1
#     d.append(n)
#     return d

# def easy(n):
#     for i in range(2, int(n**0.5)+1):
#         if n % i == 0:
#             return False
#     return True
    
# k = 0
# for n in range(12365267, 10**9):
#     if k == 5: break
#     d = f(n)
#     if len(d) == 5 and len(set(d)) == 5:
#         if  easy(sum(d)):
#             print(n, sum(d))
#             k += 1 
    

# def f(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(800001, 10**9):
#     if k == 5: break
#     d = f(n)
#     if len(d) > 0:
#         m = min(d) + max(d)
#         if m % 10 == 4:
#             print(n, m)
#             k += 1

# def f(n):
#     d = []
#     i = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n//=i
#         else:
#             i += 1
#     d.append(n)
#     return d
# k = 0
# for n in range(6086056, 10**9):
#     if k == 5: break
#     d = f(n)
#     if len(d) == 2 and str(d[0]).count('6')==1 and str(d[1]).count('6')==1:
#         print(n, max(d))
#         k += 1


# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(100011, 321342):
#     d = div(n)
#     if len(d) == 3:
#         k += 1
# print(k)


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             if i % 2 != 0:
#                 d |= {i}
#             if (x // i) % 2 != 0:
#                 d |= {x//i}
#     return sorted(d)
# for n in range(543211, 563356):
#     d = div(n)
#     if len(d) == 5:
#         print(n)


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(135793, 139449):
#     d = div(n)
#     am = [j for j in d if j % 2 == 0]
#     if len(am) == 6:
#         k += 1
# print(k)



# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# ans = []
# for n in range(856789, 1561024):
#     d = div(n)
#     if len(d) == 4:
#         ans.append(n)
# print(len(ans))


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(500001, 10**10):
#     if k == 5: break
#     d = div(n)
#     r = sum(d)
#     if r % 10 == 6:
#         print(n, r)
#         k += 1




# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(1324999, 1, -1):
#     if k == 5: break
#     d = [i for i in div(n) if p(i)]
#     if len(d) > 0:
#         s = sum(d)
#         if s <= 30000 and s % 5 == 0:
#             print(n)
#             k += 1


# def f(n):
#     d = []
#     i = 2
#     while i**2 <= n:
#         if n % i == 0:
#             d.append(i)
#             n//=i
#         else:
#             i += 1
#     d.append(n)
#     return d
# k = 0
# for n in range(15381264, 98381264):
#     if k == 5: break
#     d = f(n)
#     if len(d) == 3 and str(d[0]).count('1')==1 and str(d[1]).count('1')==1 and str(d[2]).count('1')==1:
#         print(n, max(d))
#         k += 1


# def f(n):
#     div = []
#     i = 2
#     while i**2 < n:
#         while n % i == 0:
#             div.append(i)
#             n //= i
#         i += 1
#     if n > 1:
#         div.append(n)
#     return div



# def f(n):
#     d = []
#     i = 2
#     while i**2 < n:
#         while n % i == 0:
#             d.append(i)
#             n //= i
#         i += 1
#     if n > 1:
#         d.append(n)
#     return d
# k = 0
# for n in range(1474999, 1, -1):
#     if k == 5: break
#     div = f(n)
#     if len(div) > 0:
#         s = sum(div)
#         if s <= 42000 and s != 0 and s % 6 == 0:
#             print(n, s)
#             k += 1




# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(1350051,1351051):
#     if k == 5: break
#     d = [i for i in div(n) if i % 100 == 11 and i != 11]
#     if len(d) > 0:
#         print(n, d[0])
#         k += 1



# def fact(x):
#     d = []
#     i = 2
#     while i**2 <= x:
#         if x % i == 0:
#             d.append(i)
#             x //= i
#         i += 1
#     if x > 1:
#         d.append(n)
#     return sorted(set(d))
# k = 0
# for n in range(1452027, 1453028):
#     if k == 6: break
#     d = fact(n)
#     if len(d) > 0:
#         m = d[0] + d[-1]
#         if m % 17 == 13:
#             print(n, m)
#             k += 1








# def fact(x):
#     d = []
#     i = 2
#     while i**2 <= x:
#         while x % i == 0:
#             d.append(i)
#             x //= i
#         i += 1
#     if x > 1:
#         d.append(x)
#     return sorted(set(d))

# k = 0
# for n in range(5400001, 5506000):
#     if k == 5: break
#     d = [i for i in fact(n) if i != n]
#     if len(d) > 0:
#         m = d[0] + d[-1]
#         if m > 60000 and str(m) == str(m)[::-1]:
#             print(n, m)
#             k += 1



# from fnmatch import *
# for x in range(0, 10**9, 169):
#     if fnmatch(str(x), '123*567?'):
#         print(x, x//169)



# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# for n in range(1204300, 1204381):
#     d = div(n)
#     d1 = [x for x in d if x % 2 == 0]
#     if len(d1) > 0:
#         s = sum(d1)
#         if s % 10 == 0:
#             print(n, s)


# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# for n in range(250201, 10**10):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         s = d[0] + d[-1]
#         if s % 123 == 17:
#             print(n, s)
#             k += 1



# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# for n in range(550001, 10**10):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         f = sum(d)//len(d)
#         if f % 31 == 13:
#             print(n, f)
#             k += 1


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# for n in range(500001, 10**10):
#     if k == 5: break
#     d = div(n)
#     d1 = sorted([x for x in d if x != 8 and x != n and x % 10 == 8])
#     if len(d1) > 0:
#         print(n, d1[0])
#         k += 1


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(300000001, 400000000):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         g = sorted([x for x in d if x != 1 and x != n])
#         if len(g) > 5:
#             f = g[-6]
#             print(n, f)
#             k += 1


# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(769999, 1, -1):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         g = sorted([x for x in d if x != n])
#         a = sum(g)//len(g)
#         if a % 100 == 12:
#             print(n, a)
#             k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# k = 0
# for n in range(10000001, 20000001):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 2:
#         pr = sorted([x for x in d if x != 1 and x != n])
#         if len(pr) > 2:
#             sn = pr[-1] + pr[-2] + pr[-3]
#             if sn**0.5 == int(sn**0.5):
#                 print(sn)
#                 k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(1000000, 10**10):
#     if k == 5: break
#     d = [i for i in div(n) if p(i)]
#     if len(d) == 3:
#         print(n, d[-1])
#         k += 1





# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i !=0 for i in range(2, int(x**0.5) + 1))

# k = 0
# for n in range(1200001, 10**10):
#     if k == 5: break
#     d = [i for i in div(n) if p(i) and i != n]
#     if len(d) >= 2:
#         m = d[-1] + d[0]
#         if m > 2000 and m % 10 == 8:
#             print(n, m)
#             k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i !=0 for i in range(2, int(x**0.5) + 1))

# k = 0
# for n in range(55000001, 10**10):
#     if k == 4: break
#     d = [i for i in div(n) if p(i) and i != n]
#     if len(d) > 0:
#         dn = sorted([x for x in d if x % 1000 == 777])
#         if len(dn) > 0:
#             print(n, dn[0])
#             k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(5400001, 10**10):
#     if k == 5: break
#     d = [i for i in div(n) if p(i) and i != n]
#     if len(d) >= 2:
#         m = d[0] + d[-1]
#         if m > 60000 and str(m) == str(m)[::-1]:
#             print(n, m)
#             k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(5700001, 10**10):
#     if k == 5: break
#     d = [i for i in div(n) if p(i) and i != n]
#     if len(d) >= 2:
#         m = d[0] + d[-1]
#         if m > 70000 and m**0.5==int(m**0.5):
#             print(n, m)
#             k += 1



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))
# k = 0
# for n in range(125697, 125722):
#     if k == 5: break
#     d = [i for i in div(n) if p(i)]
#     if len(d) == 2 and d[0]*d[-1]==n:
#         print(d[0], d[-1])



# def fact(x):
#     d = []
#     i = 2
#     while i**2 < x:
#         while x % i == 0:
#             d.append(i)
#             x //= i    
#         i += 1
#     if x > 1:
#         d.append(x)
#     return sorted(d)
# k = 0
# for n in range(7305679, 10**10):
#     if k == 5: break
#     d = fact(n)
#     if len(d) == 4:
#         s = sum(d)
#         if str(s) == str(s)[::-1]:
#             print(n, s)
#             k += 1





# def fact(x):
#     d = []
#     i = 2
#     while i**2 < x:
#         while x % i == 0:
#             d.append(i)
#             x //= i
#         i += 1
#     if x > 1:
#         d.append(x)
#     return sorted(d)
# k = 0
# for n in range(3502101, 10**10):
#     if k == 5: break
#     d = fact(n)
#     if len(d) == 4:
#         d1 = [x for x in d if 10 <= x <= 99 and str(x)[0] == str(x)[-1]]
#         if len(d1) > 0:
#             print(n, d[-1])
#             k += 1



# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# for x in range(8007494155, 8008494155):
#     d = [i for i in div(x) if len(div(i))==0]
#     if len(d) > 1:
#         m = max(d) + min(d)
#         if m < 80000 or len(div(m)) > 0 or str(m).count('567')==0: continue
#         if m > 80000 and len(div(m)) == 0 and str(m).count('567')==1:
#             print(x, m)


# def p(x):
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]

# for x in range(8007494155, 8008494155):
#     d = sorted( set(p(x)) )
#     if len(d) > 1:
#         m = max(d) + min(d)
#         if m < 80000 or len(p(m)) != 1 or str(m).count('567')==0: continue
#         if m > 80000 and len(p(m)) == 1 and str(m).count('567')==1:
#             print(x, m) 




# def p(x):
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]

# for x in range(2626695892, 2636695892):
#     d = p(x)
#     if len(d) == 2 and str(d[0]).count('67')==1 and str(d[1]).count('67')==1:
#         print(x, min(d))






# def p(x):
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0: 
#             return [i] + p(x//i)
#     return [x]

# for x in range(8117600757, 8127600757):
#     d = sorted( set(p(x)) )
#     if len(d) > 1 and d[-1] != x:
#         m = max(d) - min(d)
#         if len(p(m)) != 1 or str(m).count('1') < 4: continue
#         if len(p(m)) == 1 and str(m).count('1')>=4:
#             print(x, m)         




# def p(x):
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]

# k = 0
# for x in range(1000001, 2000001):
#     if k == 5: break
#     d = sorted( set(p(x)) )
#     if len(d) == 3:
#         print(x, max(d))
#         k += 1




# def p(x):
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]

# k = 0
# for x in range(1200001, 2300001):
#     if k == 5: break
#     if len(p(x)) > 1:
#         d = sorted(set(p(x)))
#         if len(d)>1:
#             m = max(d)+min(d)
#             if m > 2000 and m % 10 == 8:
#                 print(x, m)
#                 k += 1




# def p(x):
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]

# k = 0
# for x in range(8007494155, 8300000000):
#     if k == 5: break
#     if len(p(x)) > 1:
#         d = sorted(set(p(x)))
#         m = min(d) + max(d)
#         if m <= 80000 or str(m).count('567') == 0 or len(p(m))!=1: continue
#         if m > 80000 and str(m).count('567') == 1 and len(p(m))==1:
#             print(x, m)
#             k += 1




# def p(x):
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             return [i] + p(x//i)
#     return [x]
# k = 0
# for x in range(8235235478, 8335235478):
#     if k == 5: break
#     d = p(x)
#     if len(d) > 1:
#         m = max(d)+min(d)
#         if m > 80000 and str(m).count('567')==1 and len(p(m))==1:
#             print(x, m)
#             k += 1



