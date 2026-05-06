# from math import log2, ceil
# for kod in range(2, 1000):
#     char = ceil(log2(kod) )
#     num = ceil(377*char/8)
#     if num*23155 > 5536*1024:
#         print(kod)
#         break

# from math import log2, ceil
# ans = []
# for kod in range(2, 1000):
#     char = ceil( log2(kod) )
#     num = ceil(257*char/8)
#     if 295740*num <= 33*1024*1024:
#         ans.append(kod)
# print(max(ans))

# from math import log2, ceil
# for kod in range(2, 100000):
#     char = ceil( log2(kod) )
#     num = ceil(119*char/8)
#     if 125300*num > 23*1024*1024:
#         print(kod)
#         break

# from math import log2, ceil
# for kod in range(2, 1000):
#     char = ceil( log2(kod) )
#     num = ceil(172*char/8)
#     if num*356984 >= 54*1024*1024:
#         print(kod)
#         break


# from math import *
# for kod in range(1, 10000):
#     bit = ceil( log2(kod) )
#     byte = ceil(12*bit/8)
#     if byte*200000>=4*2**20:
#         print(kod)
#         break

from math import *
# for x in range(1, 1000):
#     kod = 31
#     bit = ceil( log2(kod) )
#     byte = ceil(x*bit/8)
#     if byte*7654321>36*2**20:
#         print(x)
#         break

# bit = ceil(log2(810))
# print(bit)
# byte = ceil(50*bit/8)
# print(byte*70)



# for x in range(1, 10000):
#     bit = ceil(log2(2040))
#     if bit*x*318 > 67*2**13:
#         print(x)
#         break


# bit = ceil(log2(1030))
# byte = ceil(bit*110/8)
# a = byte*32768
# print(a//2**10)


# bit = ceil(log2(52))
# byte = ceil(bit*10/8)
# k = (byte*65536)//2**10
# print(k)



# for dp in range(1, 10000):
#     bit = ceil(log2(12))
#     byte = ceil(15*bit/8)
#     if (byte+dp)*20 == 300:
#         print(dp)
#         break



def f(c, e, s):
    if c > e or s > 14: return 0
    if c == e: return s == 14
    return f(c+1, e, s+1)+f(c+2, e, s+1)+f(c*3, e, s+1)
ans = []
for x in range(1, 1000):
    ans.append(f(1, x, 0))
print(len(ans))