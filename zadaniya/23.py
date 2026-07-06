# def f(c, e):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c*2,e)
# print(f(2, 10))


#динамикой
# a = [0]*100
# a[2] = 1
# for i in range(2, 10):
#     if i+1 <= 10: a[i+1]+=a[i]
#     if 2*i <= 10: a[i*2]+=a[i]
# print(a)

#3) не содержит какое-то число , и включает какое-то число
# def f(c, e):
#     if c > e or c == 14: return 0
#     if c == e: return 1
#     if c < e: return f(c+1,e) + f(c+3, e)
# print(f(2, 9)*f(9,18))

#4)предпоследняя команда 2
# def f(c, e):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c+2, e)
# print(f(3, 15)+f(3,14))#складываем #ищем числа чтобы в предпоследний ход был 2 - это 15 и 14

#5)из числа 1 получается 175 программ
# def f(c, e):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e: return f(c+1, e) + f(c+5, e) + f(c*3, e)
# for i in range(2, 100):
#     if f(1, i) == 175:
#         print(i)

#6)не содержит команду +2 2 раза подряд
# def f(c, e, p):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e and p == '+2': return f(c+1,e, '+1') + f(c*2, e,'*2')
#     if c < e and p != '+2': return f(c+1,e, '+1') + f(c*2, e,'*2') + f(c+2,e,'+2')
# print(f(1,12,''))


#7)каждая команда не повторяется больше 2 раз подряд
# def f(c, e, p1, p2):
#     if c > e: return 0
#     if c == e: return 1
#     if c < e and p1==p2=='+1': return f(c*2,e,'*2',p1)
#     if c < e and p1==p2=='*2': return f(c+1,e,'+1', p1)
#     if c < e: return f(c+1,e,'+1',p1) + f(c*2,e,'*2',p1)
# print(f(1,16,'',''))

#8)счетчик команд:не более 2 раз умножение
# def f(c, e, k):
#     if c > e: return 0
#     if c == e: return k <= 2
#     if c < e: return f(c+1, e, k) + f(c*2, e, k+1) + f(c*3, e, k+1)
# print(f(1, 100, 0))

#9)траектория не более 6 нечетных (не считая первое и последнее число)
# def f(c, e, k):
#     if c % 2 != 0: k += 1
#     if c > e: return 0
#     if c == e: return k <= 7 #+ стартовая единица
#     if c < e: return f(c+2, e,k) + f(c*2,e,k) + f(c*3,e,k)
# print(f(1, 214, 0))

#10)
# def f(c, e):
#     if c < e or c == 8: return 0
#     if c == e: return 1
#     if c > e: return f(c-1,e) + f(c-4,e) + f(c//3,e)
# print(f(19,14)*f(14,2))



# def f(c, e):
#     p = str(c)
#     if c > e: return 0
#     if c == e: return 1
#     if p.count('1')>0: return f(c+1, e) + f(int(p.replace('1', '2')), e)
#     return f(c+1, e)

# print(f(11, 92))




