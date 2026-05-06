# from math import *
# for kod in range(1, 1000):
#     bit = ceil(log2(kod))
#     if bit*377*23155 >= 5536*2**13:
#         print(kod)
#         break


from ipaddress import *
# ip = ip_address('143.172.12.114')
# net = ip_address('143.172.8.0')
# for mask in range(33):
#    network = ip_network(f'{ip}/{mask}', 0)
#    if net == network.network_address:
#        mask = network.netmask
#        print(mask)



# net = ip_network('111.222.0.124/255.255.224.0', 0)
# ans = []
# for ip in net:
#     t = bin(int(ip)).zfill(32)[2:]
#     if t.count('0') * t.count('1') % 2 == 0:
#         ans.append(ip)
# print(max(ans))
# print(111+222+31+255)

# ans = []
# net = ip_network('202.71.92.91/255.255.192.0', 0)
# for ip in net.hosts():
#     b = [int(i) for i in str(ip).split('.')]
#     ab = [i for i in b if i % 2 != 0]
#     if len(ab) == 2:
#         ans.append(ip)
# print(max(ans))



# ip = ip_address('143.172.12.114')
# net = ip_address('143.172.8.0')
# print(bin(114).zfill(8)[2:])

from math import *
# for kod in range(1, 1000000):
#     bit = ceil(log2(kod))
#     if bit*12345678*1234 >= 12*2**33:
#         print(kod)
#         break


# for x in range(1000, 1, -1):
#     bit = ceil(log2(2051))
#     if bit*x*836<=639*2**13:
#         print(x)
#         break


# for kod in range(1, 1000000):
#     bit = ceil(log2(kod))
#     byte = ceil(bit*2783/8)
#     if bit*62784 >= 356*2**20:
#         print(kod)
#         break


# for x in range(1000, 1, -1):
#     bit = ceil(log2(10+70+52))
#     byte = ceil(18*bit/8)
#     if (byte+x)*2000 <= 100*2**10:
#         print(x)
#         break


# for x in range(10000000,1, -1):
#     bit = ceil(log2(52+10+20))
#     byte = ceil(bit*25/8)
#     if (byte+30)*x <= 2**20:
#         print(x)
#         break



# bit = ceil(log2(1030))
# byte = ceil(bit*110/8)
# print((byte*32768)//2**10)


# for x in range(1, 1000):
#     bit = ceil(log2(10+17))
#     byte = ceil(bit*x/8)
#     if byte*7564230 >= 31*2**20:
#         print(x)
#         break


for kod in range(1, 1000):
    bit = ceil(log2(kod))
    byte = ceil(bit*172/8)
    if byte*356984 >= 54*2**20:
        print(kod)
        break
    