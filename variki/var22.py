# def div(x):
#     d = set()
#     for i in range(2, int(x**0.5)+1):
#         if x % i == 0:
#             d |= {i, x//i}
#     return sorted(d)
# k = 0
# for n in range(666667, 10**9):
#     if k == 5: break
#     d = div(n)
#     if len(d) > 0:
#         m = d[0] + d[-1]
#         if m % 100000 == 66666:
#             print(n, m)
#             k += 1


# s = open('files/24_2.txt').readline()
# k1 = k2 = l = m = 0
# for r in range(len(s)):
#     if s[r] == 'Y': k1 += 1
#     if s[r] == 'X': k2 += 1
#     while (k1 > 150) or (l < r and k2 / len(s[l:r]) > 0.05):
#         if s[l] == 'Y': k1 -= 1
#         if s[l] == 'X': k2 -= 1
#         l += 1
#     if k1 <= 150:
#         m = max(m, r - l + 1)
# print(m)


