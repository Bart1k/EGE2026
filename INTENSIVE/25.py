# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5) + 1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))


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


# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return [1] + sorted(d)

# for n in range(1204300, 1204381):
#     d = div(n)
#     d1 = [i for i in d if i % 2 == 0]
#     if len(d1) > 0:
#         s = sum(d1)
#         if s % 10 == 0:
#             print(n, s)



# def div(x):
#     d = set()
#     for i in range(1, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)

# def p(x):
#     return x > 1 and all(x%i!=0 for i in range(2, int(x**0.5)+1))

# k = 0
# for n in range(1000001, 2000000):
#     if k == 5: break
#     d = [i for i in div(n) if p(i)]
#     if len(d) == 3:
#         print(n, d[-1])
#         k += 1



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


