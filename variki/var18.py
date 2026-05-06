# from ipaddress import *
# net = ip_network('202.71.92.91/255.255.192.0', 0)
# for ip in net.hosts():
#     print(ip)
    

k = 0
ans = []
for s in open('files/9.txt'):
    a = sorted([int(x) for x in s.split()])
    k = 0
    a1 = [x for x in a if a.count(x) == 1]
    a3 = [x for x in a if a.count(x) == 3]
    if len(a3) == 3 and len(a1) == 4 and ((sum(a1)/len(a1)) <= a3[0]):
        ans.append(k)
print(max(ans))