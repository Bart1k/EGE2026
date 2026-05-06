# a = [x for x in range(1, 100) if x % 6 == 0]
# def f(c, e):
#     if c < e or c in a: return 0
#     if c == e: return 1
#     if c > e: return f(c-1,e)+f(c//3,e)+f(c//4,e)
# print(f(100,33)*f(33,1))

# def f1(n, d=2): #функция для простых множителей
#     for d in range(d, int(n**0.5)+1):
#         if n % d == 0:
#             return [d] + f1(n//d, d)
#     return [n]
# for x in range(24517512+1, 10**9):
#     if len(f1(x)) == 12:
#         print(x, max(f1(x)))
#функция для простых делителей
# def f1(n, d=2):
#     for d in range(d, int(n**0.5)+1):
#         if n % d == 0:
#             return [d] + f1(n//d, d)
#     return [n]
# for x in range(5400001, 10**9):
#     pr = set(f1(x))
#     m = 0
#     if len(pr) > 0:
#         m = min(pr) + max(pr)
#     if m > 60000 and str(m) == str(m)[::-1]:
#         print(x, m)
#------
# def f1(n, d=2):
#     for d in range(d, int(n**0.5)+1):
#         if n % d == 0:
#             return [d] + f1(n//d, d)
#     return [n]
# for x in range(1324728, 10**9):
#     if len(f1(x)) == 2:
#         pr = f1(x)
#         if str(pr[0]).count('5')==1 and str(pr[1]).count('5')==1:
#             print(x, max(pr))


# def f(s1, s2, m):
#     if s1+s2 >= 99: return m % 2 == 0
#     if m == 0: return 0
#     h = [f(s1+1, s2, m-1), f(s1*3, s2, m-1), f(s1, s2+1, m-1), f(s1, s2*3, m-1)]
#     return any(h) if (m-1)%2==0 else all(h)
# print('19)', [s for s in range(1, 99) if f(9, s, 2)])
# print('20)', [s for s in range(1, 99) if not f(9, s, 1) and f(9, s, 3)])
# print('21)', [s for s in range(1, 99) if not f(9, s, 2) and f(9, s, 4)])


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
