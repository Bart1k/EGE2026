# from ipaddress import *
# net = ip_network('45.172.106.203/255.255.252.0', 0)
# print(net[-2])

# from ipaddress import *
# net = ip_network(f'192.168.12.207/255.192.0.0', 0)
# res = []
# for ip in net:
#     dv = bin(int(ip))[2:].zfill(32)
#     if dv.count('1') == dv.count('0'):
#         res.append(ip)

# print(res[-1])

# from ipaddress import *
# net = ip_network(f'172.95.116.174/255.255.192.0', 0)
# res = []
# for ip in net:
#     x =  bin(int(ip))[2:].zfill(32)
#     if x.count('1') % 5 == 0:
#         res.append(ip)
# print(res[0])
# print(172+95+64+15)

# from ipaddress import *
# net = ip_network(f'45.172.106.203/255.255.252.0', 0)
# print(net[1])
# print(45+172+104+1)



# from ipaddress import *
# net = ip_network('192.168.12.207/255.192.0.0', 0)
# ans = []
# for ip in net:
#     dv = bin(int(ip))[2:].zfill(32)
#     if dv.count('1') == dv.count('0'):
#         ans.append(ip)
# print(max(ans))

# from ipaddress import *
# net = ip_network('172.95.116.174/255.255.192.0', 0)
# ans = []
# for ip in net:
#     dv = bin(int(ip))[2:].zfill(32)
#     if dv.count('1') % 5 == 0:
#         ans.append(ip)
# print(ans[0])
# print(172+95+64+15)

# from ipaddress import *
# net = ip_network('172.95.116.174/255.255.192.0',0)
# print(net[1])
# print(172+95+64+1)


# from ipaddress import *
# for mask in range(33):
#     net = ip_network(f'84.23.84.23/{mask}',0)
#     print(net, net.netmask)
#     print(255+224)

# from ipaddress import *
# ans = []
# for mask in range(33):
#     net = ip_network(f'84.32.84.32/{mask}', 0)
#     if bin(int(net[-2]))[2:].zfill(32).count('1') == 19:
#         print(mask)
#         break


# from ipaddress import *
# ans = []
# for mask in range(33):
#     net1 = ip_network(f'95.24.2.9/{mask}', 0)
#     net2 = ip_network(f'95.24.3.10/{mask}', 0)
#     fr = int(net1[0])
#     end = int(net1[-1])
#     c = 0
#     for ip in range(fr+1, end):
#         if ip % 2 == 0:
#             c += 1
#     ans.append(c)
# print(max(ans))


# from ipaddress import ip_network

# ans = []
# for mask in range(33):
#     net1 = ip_network(f'95.24.2.9/{mask}', 0)
#     net2 = ip_network(f'95.24.3.10/{mask}', 0)
#     if net1 != net2:
#         # Получаем диапазон адресов в подсети net1
#         start_ip = int(net1.network_address)
#         end_ip = int(net1.broadcast_address)
        
#         # Считаем, сколько узлов (не сеть и не широковещание) оканчиваются на 0 (чётные)
#         count_even = 0
#         for ip_int in range(start_ip + 1, end_ip):  # пропускаем сеть и широковещание
#             if ip_int % 2 == 0:  # двоичная запись оканчивается на 0
#                 count_even += 1
#         ans.append(count_even)
#   # Check if ans is not empty
# result = max(ans)
# print(result)


# from ipaddress import *

# for mask in range(32, 0, -1):
#     net1 = ip_network(f'95.24.2.9/{mask}', 0)
#     net2 = ip_network(f'95.24.3.10/{mask}', 0)
#     if net1.network_address == net2.network_address:
#         print(sum(1 for ip in net1 if f'{ip:b}'.count('0') % 2 == 0))
#         break

# from ipaddress import *

# for mask in range(33):
#     net1 = ip_network(f'95.24.2.9/{mask}', 0)
#     net2 = ip_network(f'95.24.3.10/{mask}', 0)
#     if net1 != net2:
#         print(sum(1 for ip in net1.hosts() if f'{ip:b}'[-1] == '0'))
#         print(sum(1 for ip in net2.hosts() if f'{ip:b}'[-1] == '0'))


# from ipaddress import *
# ans = []
# net = ip_network('95.24.20.25/255.255.252.0', 0)
# for ip in net:
#     ans.append(ip)
# print(len(ans) - 2 - 3 - 4 - 2 - 1 - 1)

# from ipaddress import *
# ans = []
# net = ip_network('95.24.16.0/255.255.240.0', 0)
# for ip in net.hosts():
#     dv = bin(int(ip))[2:].zfill(32)
#     if dv.count('1') == 20:
#         print(ip)
# #     ans.append(dv.count('1'))
# # print(max(ans))

# from ipaddress import *
# for mask in range(33):
#     net = ip_network(f'111.233.75.16/{mask}', 0)
#     print(net, mask)
#     print(2**8)

# from ipaddress import *
# ans = []
# net = ip_network('192.168.32.48/255.255.255.240', 0)
# for ip in net:
#     dv = bin(int(ip))[2:].zfill(32)
#     if dv.count('1') % 2 != 0:
#         ans.append(ip)
# print(len(ans))


# from ipaddress import *
# ans = []
# for mask in range(33):
#     net1 = ip_network(f'112.117.107.70/{mask}', 0)
#     net2 = ip_network(f'112.117.121.80/{mask}', 0)
#     if net1 == net2:
#         print(net1, 2**(32-mask))



# from ipaddress import *
# net = ip_network('172.16.96.0/255.255.224.0', 0)
# k = 0
# for ip in net:
#     t = f'{ip:b}'
#     if t.count('1') % 2 == 0:
#         k += 1
# print(k)


from ipaddress import *
# net = ip_network('98.71.254.171/255.248.0.0', 0)
# for ip in net.hosts():
#     b = f'{ip:b}'
#     if b.count('1') % 7 == 0:
#         print(ip)
#         break 


# for mask in range(0, 33):
#     net = ip_network(f'111.233.75.16/{mask}', 0)
#     print(net, 2**(32-mask))

# k = 0
# net = ip_network('10.22.44.0/255.255.252.0', 0)
# for ip in net.hosts():
#     b = f'{ip:b}'
#     if b.count('1') % 2 == 0:
#         k += 1
# print(k)


# for mask in range(0, 33):
#     net = ip_network(f'142.198.113.106/{mask}', 0)
#     print(net)


# for mask in range(0, 33):
#     net1 = ip_network(f'157.220.185.237/{mask}', 0)
#     net2 = ip_network(f'157.220.184.230/{mask}', 0)
#     if net1 == net2:
#         for ip in net1:
#             b = f'{ip:b}'
#             if b.count('1') == 15:
#                 print(mask)


from ipaddress import *
m = []
net = ip_network('192.168.12.207/255.192.0.0', 0)
for ip in net:
    b = f'{ip:b}'
    if b.count('1') == b.count('0'):
        m.append(ip)
print(max(m))

# net = ip_network('192.168.12.207/255.192.0.0', 0)
# for i in range(-1, -100000, -1):
#     ip = net[i]
#     b = f'{ip:b}'
#     if b.count('1') == b.count('0'):
#         print(ip)
#         break #192 191 254 0

