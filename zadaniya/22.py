#определить мин мил-ду когда выполняется ровно 54 процесса
f = open('file')
proc = [0]*20300
for i in f.readlines():
    st, end = map(int, i.split())
    for i in range(st, end+1):
        proc[i] += 1
print(proc.index(54))
