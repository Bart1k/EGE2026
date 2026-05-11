n = int(input())

matrix = []
for i in range(n):
    row = list(map(int, input().split())) 
    matrix.append(row)

ln = []
for i in matrix:
    ln.append(sum(i))

k = 0
for i in ln:
    if i >= 2:
        k += 1
print(k)