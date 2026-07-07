# f = open('1.txt')
# s = f.readline()
# l = m = 0
# for i in range(len(s)):
#     if s[i] == 'V':
#         l += 1
#         if l > m:
#             m = l
#     else:
#         l = 0
# print(m)

#1)
#)самая длинная подцепочка,где нету d
# s = open('files/24-1.txt').readline()

# m = 0#макс длина,подходящая по усл

# for l in range(len(s)):#левая часть
#     for r in range(l+m, len(s)):#правая
#         c = s[l:r+1]
#         if 'D' not in c:
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#2)самая длинная подстрока,где нету рядом стоящих буков P и R
# s = open('1.txt').readline()

# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if 'PR' not in c and 'RP' not in c:
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#3)длинная строка,где ни одна буква не стоит рядом с буквой и ни одна цифра не стоит рядом с цифрой
# s = open('2.txt').readline()

# for c in 'QWERTYUIOPASDFGHJKLZXCVBNM':
#     s = s.replace(c, 'A')
# for c in '0123456789':
#     s = s.replace(c, 0)

# m = 0
# for l in range(len(s)):
#     for r in range(l + m, len(s)):
#         c = s[l:r+1]
#         if 'AA' not in c and '00' not in c:
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#4)самая длинная подстрока,где все различные символы
# s = open('4.txt').readline()

# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if all(c[i] != c[i+1] for i in range(len(c) - 1)):
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#5)макс подстрока,где числа расположены в неубывающем порядке
# s = open('5.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if all(c[i] <= c[i+1] for i in range(len(c) - 1)):
#             m = max(m, len(c))
#         else:
#             break 
# print(m)

#6)самая длинная строка,где ни одна тройка символов не записана 2 раза подряд
# s = open('6.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if all(c[i]+c[i+1]+c[i+2]!=c[i+3]+c[i+4]+c[i+5] for i in range(len(c)-5)):
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#7)определите макс кол-во идущих подряд пар ZX или ZY
# s = open('7.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if len(c) % 2 == 0:
#             if all(c[i] + c[i+1] in ['ZX', 'ZY'] for i in range(0, len(c), 2)):
#                 m = max(m, len(c))
#             else:
#                 break
# print(m//2)

#8)макс кол-во идущих пар символов АА и СС. 
# s = open('8.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if len(c) % 2 == 0:
#             if all(c[i] + c[i+1] in ['AA', 'CC'] for i in range(0, len(c), 2)):
#                 m = max(m, len(c))
#             else:
#                 break
# print(m//2)

#9)макс кол-во пар буква+цифра
# s = open('9.txt').readline()
# for c in 'ABC':
#     s = s.replace(c, 'A')
# for c in '123':
#     s = s.replace(c, '1')
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if len(c) % 2 == 0:
#             if all(c[i] + c[i+1] == 'A1' for i in range(0, len(c), 2)):
#                 m = max(m, len(c))
#             else:
#                 break
# print(m//2)

#10)макс кол-во троек цифра + буква + цифра
# s = open('10.txt').readline()
# s = s.replace('B', 'A').replace('C', 'A').replace('2', '1').replace('3', '1')
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if len(c) % 3 == 0:
#             if all(c[i]+c[i+1]+c[i+2] == '1A1' for i in range(0, len(c), 3)):
#                 m = max(m, len(c))
#             else:
#                 break
# print(m//3)

#ЗАДАЧИ НА 2 УКАЗАТЕЛЯ
#1)макс подстрока где А встречается не более 5 раз
# s = open('1.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if c.count('A')<=5:
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#2)макс подстрока ,где X Y Z  встречаются ровно по 5 раз
# s = open('2.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if c.count('X')==5 and c.count('Y')==5 and c.count('Z')==5:
#             m = max(m, len(c))
#         elif c.count('X')>5 or c.count('Y')>5 or c.count('Z')>5:
#             break
# print(m)

#3)макс подстрока,где AEIOUY встречаются не более 8 раз, а VXZ нету
# s = open('3.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m,len(s)):
#         c = s[l:r+1]
#         if 'V' not in c and 'X' not in c and 'Z' not in c:
#             if all(c.count(x) <= 8 for x in 'AEIOUY'):
#                 m = max(m, len(c))
#             else:
#                 break
#         else:
#             break
# print(m)
#4)определите МИНИМАЛЬНУЮ СТРОКУ,где точка встречается 7 раз
# s = open('4.txt').readline()
# m = 1000
# for l in range(len(s)):
#     for r in range(l, l+m):
#         c = s[l:r+1]
#         if c.count('.') == 7:
#             m = min(m, len(c))
#             break
# print(m)

#5)мин построка где Z встречается не менее 120 р
# s = open('5.txt').readline()
# m = 0
# for l in range(len(s)):
#     for r in range(l+m, l, -1):
#         c = s[l:r+1]
#         if c.count('Z')>=120:
#             m = min(m, len(c))
#         else:
#             break
# print(m)

#6)макс подстрока,которая является записью числа в 16 сс
# s = open('6.txt').readline()
# for c in 'QWRTYUIOPSGHJKLZXVNM':#убрали все буквы входящие в 16 сс
#     s = s.replace(c, ' ')

# m = 0
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r+1]
#         if c[0]!='0' and ' ' not in c:
#             m = max(m, len(c))
#         else:
#             break
# print(m)

#РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ
#1)строка состоит из ABCDE. надо найти макс подстроку из ABC(рандомный подярок)
# from re import *
# s = open('1.txt').readline()
# reg = r'[ABC]+'
# print(max([len(x.group()) for x in finditer(reg, s)]))

#2)макс кол-во пар, где идут ZX или ZY
# from re import *
# s = open('2.txt').readline()
# reg = r'(ZX|ZY)+'
# print(max([len(x.group())//2 for x in finditer(reg, s)]))

#3)макс кол-во пар(ABCDO), согласная+гласная
# from re import *
# s = open('3.txt').readline()
# reg = r'([BCD][AO])+'
# print(max([len(x.group())//2 for x in finditer(reg, s)]))

#4)макс кол-во пар ил символов АА или СС
# from re import *
# s = open('4.txt').readline()
# reg = r'(?=((AA|CC)+))'
# print(max([len(x.group())//2 for x in finditer(reg, s)]))

#5)макс кол-во троек цифра+буква+цифра
# from re import *
# s = open('5.txt').readline()
# reg = r'[123][ABC][123]+'
# ref = rf'(?=({reg}))'
# print(max([len(x.group(1))//3 for x in finditer(reg, s)]))

#макс подстрока ис символов XY YZ YZZ в произвольном порядке
# from re import *
# s = open('6.txt').readline()
# reg = r'(YZZ|XY|YZ)+'#от порядка зависит ответ,т ч надо проверять разные порядки
# reg = rf'(?=({reg}))'
# print(max([len(x.group(1)) for x in finditer(reg, s)]))

#7)символы: -*0789. макс подстрока где сначала идут число потом  - или * а потом числа(не начинается с 0)
# from re import *
# s = open('7.txt').readline()
# num = r'([1-9][0-9])*'
# reg = rf'{num}[-*]{num}'
# m = max([len(x.group()) for x in finditer(reg, s)], key = len)
# print(len(m, m))


# s = open('files/24-1.txt').readline()
# m = 1
# for l in range(len(s)):
#     for r in range(l+m+1, len(s)):
#         c = s[l:r]
#         if c.count('Y')>90:break
#         if c.count('Y') == 80 and s.count('2025') >= 90:
#             m = max(m, len(c))
# print(m)

# s = open('files/24-2.txt').readline()
# m = 2
# for c in '02468': s = s.replace(c, '0')
# for c in '13579': s = s.replace(c, '1')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c[0] != '0' or c.count('0') + c.count('1')>2 or len(set(c))>2: break
#         if c[0] == c[-1] == '0' and len(set(c)) == 2 and '1' not in set(c):
#             m = max(m, len(c))
# print(m)

# s = open('files/24-3.txt').readline()
# m = 2
# for c in '02468': s=s.replace(c, '0')
# for l in range(len(s)):
#     for r in range(l+m, len(s)):
#         c = s[l:r]
#         if c.count('0')>1:break
#         if c[0]=='0' and c.count('0') == 1 and c.count('S') == 35:
#             m = max(m, len(c))
# print(m)


# s = open('files/244.txt').readline()
# l = m = k1 = k2 = 0
# for r in range(len(s)):
#     if s[r:r+4] == '2025': k1 += 1
#     if s[r] == 'Y': k2 += 1
#     while k2 > 80:
#         if s[l] == 'Y': k2 -= 1
#         l += 1
#     if k1 >= 90 and k2 == 80:
#         m = max(m, r - l + 1)
# print(m)


# s = open('files/24_M3__42nfh.txt').readline()
# l = k1 = k2 = m = 0
# for c in 'AQEYUIO': s= s.replace(c, 'A')
# print(s)
# for r in range(len(s)):
#     if s[r] == '.': k1 += 1
#     if s[r] == 'A': k2 += 1
#     while k1 > 6:
#         if s[l] == '.': k1 -= 1
#         l += 1
#     if k1 <= 6 and k2 > 15:
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_2024__7aiiq.txt').readline()
# l = m = k = 0
# for r in range(len(s)):
#     if s[r] == 'T': k += 1
#     while k > 100:
#         if s[l] == 'T': k -= 1
#         l += 1
#     if k == 100:
#         m = max(m, r - l + 1)
# print(m)

# s = open('files/24_18__3b9tx.txt').readline()
# l = m = k1 = k2 = 0
# for r in range(len(s)):
#     if s[r] == 'F': k1 += 1
#     if s[r] == 'L': k2 += 1
#     while k1 > 3 or k2 > 3:
#         if s[l] == 'F': k1 -= 1
#         if s[l] == 'L': k2 -= 1
#         l += 1
#     m = max(m, r - l + 1)
# print(m)

# s = open('files/24_16__3b9u2.txt').readline()
# l = k = 0
# m = 1000
# for r in range(len(s)):
#     if s[r] == 'Y': k += 1
#     while k >= 100:
#         m = min(m, r-l+1)
#         if s[l] == 'Y': k -= 1
#         l += 1
# print(m)


# s = open('files/24_4__3b9tg.txt').readline()
# l = m = k = 0
# for r in range(len(s)):
#     if s[r] == 'D': k += 1
#     while k > 100:
#         if s[l] == 'D': k -= 1
#         l += 1
#     if k <= 100:
#         m = max(m, r - l + 1)
# print(m)

# s = open('files/24_19254.txt').readline()
# l = m = k = 0
# for r in range(4, len(s)):
#     if s[r-4:r] == 'FSRQ': k += 1
#     while k > 80:
#         if s[l:l+4] == 'FSRQ': k -= 1
#         l += 1
#     if k == 80:
#         m = max(m, r - l)
# print(m)


# from re import *
# f = open('files/24.txt')
# s = f.readline()

# exp = r'(?=([1-9]+(?:[+*][1-9]+){0,49}))'
# mx = 0
# fn = finditer(exp, s)
# for i in fn:
#     t = i.group(1)
#     if len(t) > mx:
#         mx = len(t)
# print(mx)



from re import *
# s = open('files/24__7.txt').readline()
# p = '[B][123456]+([-*][123456]+)+'
# reg = rf'(?=({p}))'
# mx = 0
# for i in finditer(reg, s):
#     t = i.group(1)
#     mx = max(mx, len(t))
# print(mx)


# s = open('files/24_8.txt').readline()
# p = '([6789][06789]*|0)([+-]([6789][06789]*|0))*'
# mx = 0
# for i in finditer(p, s):
#     t = i.group()
#     mx = max(mx, len(t))
# print(mx)


# s = open('files/24__9.txt').readline()
# p = '[123456789ABCD][0123456789ABCD]*[02468AC]'
# mx = 0
# for i in finditer(p, s):
#     t = i.group()
#     mx = max(mx, len(t))
# print(mx)

# s = open('files/24-10.txt').readline()
# p = '([6789][06789]*|0)([-*]([6789][06789]*|0))+'
# mx = 0
# for i in finditer(p, s):
#     t = i.group()
#     mx = max(mx, len(t))
# print(mx)

# s = open('files/24_10.txt').readline()
# p = '[789][0789]*([-*][789][0789]*)*'
# mx = 0
# for i in finditer(p, s):
#     t = i.group()
#     mx = max(mx, len(t))
#     if len(t) == mx:
#         print(eval(t), mx)



# s = open('files/24_13715__3kjzr.txt').readline()
# k = m = l = 0
# for r in range(len(s) - 1):
#     if s[r:r+2] == 'CD': k += 1
#     while k > 50:
#         if s[l:l+2] == 'CD': k -= 1
#         l += 1
#     if k == 50:
#         m = max(m, r-l+2)
# print(m)


# from re import *
# s = open('files/24_24895.txt').readline()
# nm = r'[1-9]+'
# reg = rf'{nm}([+*]{nm}){39}'
# m = 0
# for i in finditer(reg, s):
#     t = i.group()
#     m = max(m, len(t))
# print(m)


# s = open('files/24_23762.txt').readline()
# l = k1 = k2 = m = 0
# for r in range(len(s)):
#     if s[r-4: r] == '2025': k1 += 1
#     if s[r] == 'Y': k2 += 1
#     while k2 > 80:
#         if s[l: l+4] == '2025': k1 -= 1
#         if s[l] == 'Y': k2 -= 1
#         l += 1
#     if k1 >= 90 and k2 == 80:
#         m = max(m, r - l + 1)
# print(m)


# s = open('files/24_25361.txt').readline().strip()
# m = 0
# k1 = 0  # счетчик F
# k2 = 0  # счетчик четных цифр
# l = 0

# for r in range(len(s)):
#     if s[r] == 'F':
#         k1 += 1
#     elif s[r] in '02468':
#         k2 += 1
    
#     # Сдвигаем левую границу, пока нарушаются условия
#     while (k1 > 76) or (k2 > 1) or (k2 == 1 and s[l] not in '02468'):
#         # Последнее условие: если есть четная цифра, но не в начале
#         if s[l] == 'F':
#             k1 -= 1
#         elif s[l] in '02468':
#             k2 -= 1
#         l += 1
    
#     # Проверяем условия
#     if k1 == 76 and k2 == 1 and s[l] in '02468':
#         m = max(m, r - l + 1)

# print(m)



# from re import *
# s = open('files/24_24895.txt').readline()
# reg1 = '[1-9]+([+*][1-9]+){39}'
# reg = rf'(?=({reg1}))'
# m = 0
# for i in finditer(reg, s):
#     t = i.group(1)
#     m = max(m, len(t))
# print(m)



# s = open('files/24.txt').readline().strip()
# l = k1 = k2 = 0
# mn = 1293091293091230912
# for r in range(len(s)):
#     if s[r] == 'W': k1 += 1
#     elif s[r] in '02468': k2 += 1
#     while k1 > 36 or k2 > 1 or (k2 == 1 and s[l] not in '02468'):
#         if s[l] == 'W': k1 -= 1
#         elif s[l] in '02468': k2 -= 1
#         l += 1
#     if k1 == 36 and k2 == 1 and s[l] in '02468':
#         mn = min(mn, r - l +1)
#     if l % 10000 == 0:
#         print(l, mn)
# print(mn)


# s = open("files/24.txt").readline()

# mx = 10**9  # большое число

# for start in range(len(s)):
#     if s[start] in "02468":
#         count_W = 0
#         for end in range(start + 1, len(s)):
#             if s[end] in "02468":  # встретили вторую четную цифру — останавливаемся
#                 break
#             if s[end] == "W":
#                 count_W += 1
#             if count_W == 36:
#                 mx = min(mx, end - start + 1)
#                 break  # нашли для этого start минимальную длину, выходим
#             if count_W > 36:  # на случай, если перескочили (здесь не нужно, но для безопасности)
#                 break
# print(mx)





# from re import *
# s = open('files/24_17685.txt').readline().strip()
# t = '([1-9][0-9]*|0)([+*]([1-9][0-9]*|0))*'
# exp = rf'(?=({t}))'
# m = 0
# for i in finditer(exp, s):
#     g = i.group(1)
#     if eval(g) == 0:
#         m = max(m, len(g))
# print(m)



# s = open('files/24_16388.txt').readline().strip()
# m = l = k = 0
# for r in range(len(s)):
#     if s[r-3] + s[r-2] + s[r-1] + s[r] == 'KLMN': k += 1
#     if s[l] + s[l+1] + s[l+2] + s[l+3] == 'KLMN': k -= 1
#     m = max(m, r - l + 1)
# print(m)



# s = open('files/24-181.txt').readline()
# k1 = k2 = l = 0
# ans = []
# for r in range(len(s)):
#     if s[r] == '.': k1 += 1
#     if s[r] in 'AEIOUY': k2 += 1
#     while k2 > 0:
#         if s[l] == '.': k1 -= 1
#         if s[l] in 'AEIOUY': k2 -= 1
#         l += 1
#     if k1 >= 6 and k2 == 0:
#         ans.append(r-l+1)
# print(max(ans))


from re import *

# s = open('files/24_1040.txt').readline()
# reg = r'[0-9]+'
# m = max((x.group() for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_1230.txt').readline()
# rg = r'[^WRQ]+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_3021.txt').readline()
# rg = r'(ZXY|ZYX)+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//3)
# print(m)


# s = open('files/24_3760.txt').readline()
# rg = r'(X[XYZ]Y|Z[XYZ]Y)+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//3)
# print(m)

# s = open('files/24_4113.txt').readline()
# rg = r'[DD|BB]+'
# reg = rf'(?=({rg}))'
# m = max((x.group() for x in finditer(rg, s)), key = len)
# print(len(m)//2)
# print(m)


# s = open('files/24_5810.txt').readline()
# rg = r'([XY|YZ|XYZ])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_10105.txt').readline()
# rg = r'([^T]*T){100}[^T]*'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m.count('T'))
# print(m)



# s = open('files/24_952.txt').readline()
# rg = r'([^AE])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(m)
# print(len(m))


# s = open('files/24_1975.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'PP': k += 1
#     while k > 0:
#         if s[l] + s[l+1] == 'PP': k -= 1
#         l += 1
#     if k == 0:
#         m = max(m, r-l+1)
# print(m)



# s = open('files/24_1273.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-2] + s[r-1] + s[r] == 'XYZ': k += 1
#     while k > 0:
#         if s[l] + s[l+1] + s[l+2] == 'XYZ': k -= 1
#         l += 1
#     if k == 0:
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_5223.txt').readline()
# l = k1 = k2 = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'DD': k1 += 1
#     if s[r-1] + s[r] == 'FE': k2 += 1
#     while k1 > 0:
#         if s[l] + s[l+1] == 'DD': k1 -= 1
#         if s[l] + s[l+1] == 'FE': k2 -= 1
#         l += 1
#     if k1 == 0 and k2 > 0:
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_2428.txt').readline()
# print('YZ'+'XYZ'*22 + 'X' in s)
# print(len('YZ'+'XYZ'*22 + 'X'))


# s = open('files/24_1230.txt').readline()
# rg = r'([^WRQ])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_1077.txt').readline()
# for c in 'ABC': s = s.replace(c, 'A')
# l = k = m = 0
# for r in range(1, len(s)):
#     if s[r] == 'A': k += 1
#     while k > 0:
#         if s[l] == 'A': k -= 1
#         l += 1
#     if k == 0 and s[r-1] <= s[r]:
#         m = max(m, r - l + 1)
#     else:
#         l = r
# print(m)



# s = open('files/24_2422.txt').readline()
# m = 0
# l = 0
# for r in range(1, len(s)):
#     if s[r-1] <= s[r]:
#         m = max(m, r - l + 1)
#     else:
#         l = r
# print(m)


# s = open('files/24_2478.txt').readline()
# l = m = 0
# for r in range(len(s)-2):
#     if (s[r-2] != s[r-1] == s[r]) or (s[r-2] == s[r-1] != s[r]) or (s[r-2] != s[r-1] != s[r]):
#         m = max(m, r-l+2)
#     else:
#         l = r
# print(m)


# s = open('files/24_16333.txt').readline()
# for c in 'QRW': s = s.replace(c, 'q')
# for c in '124': s= s.replace(c, '1')
# l = m = 0
# for r in range(len(s)):
#     if (s[r-1] != s[r]):
#         m = max(m, r-l+1)
#     else:
#         l = r
# print(m)


# s = open('files/24_2942.txt').readline()
# rg = r'(AB|AC)+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//2)


# s = open('files/24_3021.txt').readline()
# rg = r'(ZXY|ZYX)+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//3)


# s = open('files/24_16269.txt').readline()
# rg = r'((XX(?!XX))|(YY(?!YY))|(ZZ(?!ZZ)))*(XX|YY|ZZ)'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))


# s = open('files/24_4642.txt').readline()
# rg = r'([AB][12])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//2)
# print(m)


# s = open('files/24_10105.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r] == 'T': k += 1
#     while k > 100:
#         if s[l] == 'T': k -= 1
#         l += 1
#     if k == 100:
#         m = max(m, r-l+1)
# print(m)


#s = open('files/24.5_19717.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r] == 'M': k += 1
#     while k > 278:
#         if s[l] == 'M': k -= 1
#         l += 1
#     if k <= 278:
#         m = max(m, r-l+1)
# print(m)

# s = open('files/24_13715.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'AB': k += 1
#     while k > 50:
#         if s[l] + s[l+1] == 'AB': k -= 1
#         l += 1
#     if k == 50:
#         m = max(m, r-l+1)
# print(m)


#s = open('files/24_7356.txt').readline()
# for c in 'AO': s = s.replace(c, 'A')
# for c in 'CDF': s = s.replace(c, 'C')
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'CA': k += 1
#     while k > 5:
#         if s[l] + s[l+1] == 'CA': k -= 1
#         l += 1
#     if k <= 5:
#         m = max(m, r-l+1)
# print(m) 

# rg = r'([CDF][AO]){0,5}'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))


# s = open('files/24_12476.txt').readline()
# l = k1 = k2 = k3 = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'RO': k1 += 1
#     if s[r-2] + s[r-1] + s[r] == 'ORO': k2 += 1
#     if s[r-2] + s[r-1] + s[r] == 'ROR': k3 += 1
#     while k1 > 21 or k2 > 0 or k3 > 0:
#         if s[l] + s[l+1] == 'RO': k1 -= 1
#         if s[l] + s[l+1] + s[l+2] == 'ORO': k2 -= 1
#         if s[l] + s[l+1] + s[l+2] == 'ROR': k3 -= 1
#         l += 1
#     if k1 == 21 and k2 == 0 and k3 == 0:
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_5381.txt').readline()
# for c in 'EU': s = s.replace(c, 'A')
# for c in 'CDF': s = s.replace(c, 'B')
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-2] + s[r-1] + s[r] == 'BAB': k += 1
#     while k > 2:
#         if s[l] + s[l+1] + s[l+2] == 'BAB': k -= 1
#         l += 1
#     if k == 2:
#         m = max(m, r-l+1)
# print(m)


# s = open('files/24_9169.txt').readline()
# l = k1 = k2 = 0
# m = 219391023910231023
# for r in range(2, len(s)):
#     if s[r-2] + s[r-1] + s[r] == 'BAD': k1 += 1
#     if s[r-2] + s[r-1] + s[r] == 'FAT': k2 += 1
#     while k1 + k2 > 3:
#         if s[l] + s[l+1] + s[l+2] == 'BAD': k1 -= 1
#         if s[l] + s[l+1] + s[l+2] == 'FAT': k2 -= 1
#         l += 1
#     if k1 + k2 == 3:
#         m = min(m, r-l+1)
# print(m)


# s = open('files/24_1144.txt').readline()
# rg = r'A[B-E]+F'
# reg = rf'(?=({rg}))'
# m = min((c.group() for c in finditer(rg, s)), key = len)
# print(len(m))
# print(m)

# s = open('files/24_1145.txt').readline()
# rg = r'D[ABCEF]+D'
# #reg = rf'(?=({rg}))'
# m = min((c.group() for c in finditer(rg, s)), key = len)
# print(len(m))
# print(m)

# s = open('files/24_14512.txt').readline()
# rg = r'[18][ABC]+[18]'
# reg = rf'(?=({rg}))'
# m = []
# for i in finditer(reg, s):
#     t = i.group(1)
#     if t[0] != t[-1] and t.count('B') == t.count('C'):
#         m.append(len(t))
# print(max(m))


# s = open('files/24_18619.txt').readline()
# nm = r'[1-6]+'
# rg = rf'[B]{nm}([*-]{nm})+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_19967.txt').readline()
# nm = r'([1-9][0-9]*|0)'
# rg = rf'[A][F][D]{nm}([+*]{nm})+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_19970.txt').readline()
# nm = r'([1-9][0-9]*[05]|0|5)'
# rg = rf'{nm}([+*]{nm})+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_18147.txt').readline()
# nm = r'[789]+'
# rg = rf'{nm}([+]{nm})+'
# reg = rf'(?=({rg}))'
# m = 0
# for i in finditer(reg, s):
#     t = i.group(1)
#     if eval(t) > m:
#         m = eval(t)
# print(m)


# s = open('files/24_18597.txt').readline()
# nm = r'([1-9][0-9]{3}[.][0-9]+)'
# rg = rf'{nm}([&]{nm})+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_19751.txt').readline()
# nm = r'[1-9]+'
# rg = rf'A{nm}([+]{nm})*'
# reg = rf'(?=({rg}))'
# m = 0
# for i in finditer(reg, s):
#     t = i.group(1)
#     if eval(t[1:]) > m:
#         m = eval(t[1:])
# print(m)


# s = open('files/24_21161.txt').readline()
# wd1 = r'([ABC]{1}[abc]*)'
# wd = r'([ABC]{1}[abc]*|[abc]+)'
# rg = rf'{wd1}([ ]{wd})+[.]'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))
# print(m)


# s = open('files/24_2425.txt').readline()
# print('DBAC'*23 + 'DBA' in s)
# print(len('DBAC'*23 + 'DBA'))
    

# s = open('files/24_1077.txt').readline()
# m = k = l = 0
# for r in range(1, len(s)):
#     if s[r-1] <= s[r]: 
#         m = max(m, r-l+1)
#     else: 
#         l = r
# print(m)


# s = open('files/24_28943.txt').readline()
# for c in 'AEIOUY': s = s.replace(c, 'A')
# m = 10**6
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A':
#         while c.count('A') > 1 or c.count('20') >= 26:
#             if c.count('20') == 26: m = min(m, len(c))
#             c = c[1:]
#         c = ''
# print(m)

# s = open('files/24_1205.txt').readline()
# m = 0
# c = ''
# for z in 'GWP': s = s.replace(z, 'G')
# for r in range(len(s)):
#     c += s[r]
#     while c.count('G') > 0:c = c[1:]
#     m = max(m, len(c))
        
# print(m)

# s = open('files/24_1302.txt').readline()
# m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     while 'XZZY' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)

# s = open('files/24_3163.txt').readline()
# print(len(s))
# m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     while c.count('PR') > 0 and c.count('ST') > 0: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24.23_19887.txt').readline()
# m = 0
# for z in '02468': s = s.replace(z, '0')
# for z in '13579': s = s.replace(z, '1')
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     while '11' in c or '00' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24__a5mjz.txt').readline()
# rg = rf'([02468]{{1}}[A-Z]+[02469]{{1}})'
# m = 0
# for i in finditer(rg, s):
#     t = i.group(1)
#     start_index = i.start()
#     for c in 'AEIOUY': t = t.replace(c, 'A')
#     for c in 'QWRTPSDFGHJKLZXCVBNM': t = t.replace(c, 'B')
#     if t.count('A') == t.count('B') and t[0] == t[-1]:
#         m = max(m, len(t))
#         if len(t) == 8:
#             print(t, start_index)
# print(m)


# s = open('files/24__8wpa1.txt').readline()
# nm = r'(0|[1-7][0-7]*)'
# rg = rf'{nm}(([*]{nm})+([-]{nm})+)'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m))


# s = open('files/24__8rakh.txt').readline()
# rg = r'([AO][CDF][AO])+'
# reg = rf'(?=({rg}))'
# m = max((x.group(1) for x in finditer(reg, s)), key = len)
# print(len(m)//3)
# print(m)


# s = open('files/24-7__8ag28.txt').readline()
# rg = r'[K9][K-Z0-9]+'
# reg = rf'(?=({rg}))'
# m = 102030123013
# for i in finditer(reg, s):
#     t = i.group(1)
#     if t.count('Z') == 28:
#         m = min(m, len(t))
#         if m == 994:
#             print(t, t.count('Z'))
# print(m)


# s = open('files/1_24_23169.txt').readline()

# for k in '0123456789': s = s.replace(k, '1')
# m = z = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == '1': z += 1
#     if c[-1] == 'D': c = 'D'; z = 0
#     if c[0] == 'D' and z == 50: m = max(m, len(c))
# print(m)


# s = open('files/24_2(1)_23182.txt').readline()

# for k in '02468': s = s.replace(k, '2')
# c = ''
# m = z = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == '2': z += 1
#     if c[-1] == 'R': c = 'R'; z = 0
#     if c[0] == 'R' and z == 45: m = max(m, len(c))
# print(m)


# s = open('files/24_7824.txt').readline()
# c = ''
# m = 0
# for k in 'ABC': s = s.replace(k, 'A')
# for r in range(len(s)):
#     c += s[r]
#     while 'AAA' in  c: c = c[1:]
#     m = max(m, len(c))
# print(m)

# from re import *
# s = open('files/24_16269.txt').readline()
# s = s.replace('XXXX', 'XX XX').replace('ZZZZ', 'ZZ ZZ').replace('YYYY', 'YY YY')
# rg = r'(XX|YY|ZZ)+'
# reg = rf'(?=({rg}))'
# m = max(((x.group(1)) for x in finditer(reg, s)), key = len)
# print(len(m))

# s = open('files/24_4479.txt').readline()
# rg = r'(AB|CAC)+'
# reg = rf'(?=({rg}))'
# m = max(((x.group(1)) for x in finditer(reg, s)), key = len)
# print(len(m))


# s = open('files/24_13715.txt').readline()
# l = k = m = 0
# for r in range(len(s)):
#     if s[r-1] + s[r] == 'AB': k += 1
#     while k > 50:
#         if s[l] + s[l+1] == 'AB': k -= 1
#         l += 1
#     if k == 50:
#         m = max(m, r - l + 1)
# print(m)


# s = open('files/24_1144 (1).txt').readline()
# c = ''
# m = 2103912903012039123
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     if c[-1] == 'F' and c[0] == 'A' and len(c) > 2: m = min(m, len(c))
# print(m)


# s = open('files/24_1145.txt').readline()
# c = ''
# m = 1209390109239019023
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D': 
#         if c[-1] == c[0] == 'D' and len(c) > 2: m = min(m, len(c))
#         c = 'D'
# print(m)


# s = open('files/24_28943.txt').readline()
# c = ''
# m =  1231230912093091239012
# for k in 'AEIOUY': s = s.replace(k, 'A')
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A':
#         while c.count('20') >= 26:
#             if c.count('20') == 26: m = min(m, len(c))
#             c = c[1:]
#         c = ''
# print(m)


# s = open('files/24_14512 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '18':
#         if c[-1] != c[0] and c.count('B') == c.count('C'):
#             m = max(m, len(c))
#         c = c[-1]
# print(m)        



# s = open('files/24_23381.txt').readline()
# c = ''
# m = 0
# for k in '02468': s = s.replace(k, '2')
# for r in range(len(s)):
#     c += s[r]
#     if c[-1]  == '2':
#         if len(set(c)) == 2 and len(c) > 2: 
#             m = max(m, len(c))
#         c = c[-1]
# print(m)


# s = open('files/24_21981.txt').readline()
# c = ''
# for k in 'GHIJKLMNOPQRSTUVWXYZ': s = s.replace(k, 'G')
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while c.count('G') > 0 or len(c) > 0 and c[0] == '0' or c.count('B') > 10: c = c[1:]
#     if c.count('B') == 10: m = max(m, len(c))
# print(m)

# from re import *
# s = open('files/24_22358.txt').readline()
# rg = r'[1-9AB][0-9AB]+[0369]'
# reg = rf'(?=({rg}))'
# m = max(((x.group(1)) for x in finditer(reg, s)), key = lambda x: int(x, 12))
# print(s.find(m))



# from re import *
# s = open('files/24_1__7boxw.txt').readline()
# nm = r'([1234][01234]*|0)'
# rg = rf'{nm}([-+]{nm})+'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(m, len(m))



# s = open('files/24_31230.txt').readline()
# m = 213901203991023
# c = ''
# k = 0
# for r in range(len(s)): 
#     c += s[r]
#     if c[-3:] == 'ABC': k += 1
#     if c[-1] == 'C': 
#         while k >= 110: 
#             if k == 110:
#                 m = min(m, len(c))
#             if c[:3] == 'ABC' : k -= 1
#             c = c[1:]
# print(m)




# s = open('files/24_26549 (1).txt').readline()

# m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025':
#         while c.count('2025') > 50: c = c[1:]
#         if c.count('Y') >= 140 and c.count('2025') == 50: m = max(m, len(c))
# print(m)



# s = open('files/24_9169 (1).txt').readline()

# c = ''
# m = 219391298389123
# for r in range(len(s)):
#     c += s[r]
#     while c.count('BAD') + c.count('FAT') == 3: 
#         m = min(m, len(c))
#         c = c[1:]
# print(m)



# s = open('files/24_1144 (1).txt').readline()
# c = ''
# m = 291392193912
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     if c[-1] == 'F' and c[0] == 'A' and len(c) > 2: 
#         m = min(m, len(c))
# print(m)



# s = open('files/24_1145 (1).txt').readline()
# c = ''
# m = 21039021903
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D':
#         if c[0] == c[-1] and len(c) > 2:
#             m = min(m, len(c))
#         c = 'D'
# print(m)



# s = open('files/24_21717.txt').readline()
# c = ''
# m =  1231239123
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] != 'Q':
#         while c.count('RSQ') >= 130:
#             m = min(m, len(c))
#             c = c[1:]
# print(m)



# s = open('files/24_28943.txt').readline()
# c = ''
# for j in 'EIOUY': s = s.replace(j, 'A')
# m = 291391293012
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A':
#         while c.count('20') >= 26:
#             if c.count('20') == 26:
#                 m = min(m, len(c))
#             c = c[1:]
#         c = ''
# print(m)    



# s = open('files/24_14512 (1).txt').readline()

# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '0123456789':
#         if c[0] != c[-1] and c.count('B') == c.count('C') and c.count('0') + c.count('1') + c.count('2') + c.count('3') + c.count('4') + c.count('5') + c.count('6') + c.count('7') + c.count('8') + c.count('9') == 2:
#             m = max(m, len(c))
#         c = c[-1]
# print(m) 



# s = open('files/24_23381.txt').readline()
# for j in '02468': s = s.replace(j, '2')
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == '2':
#         if c[0] == c[-1] and len(set(c)) == 2:
#             m = max(m, len(c))
#         c = c[-1]
# print(m)




# s = open('files/24_31230.txt').readline()
# c = ''
# k = 0
# m = 129391923912
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'ABC': k += 1
#     if c[-1] == 'C':
#         while k >= 110: 
#             if k == 110: m = min(m, len(c))
#             if c[:3] == 'ABC': k -= 1
#             c = c[1:]
# print(m)



# s = open('files/1_24_23169 (1).txt').readline()
# for j in '0123456789': s = s.replace(j, '0')
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D': c = 'D'
#     if c.count('0') == 50: m = max(m, len(c))
# print(m)



# s = open('files/24 (2)_23213.txt').readline()
# for j in '02468': s = s.replace(j, '0')
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == '0': c = '0'
#     if c.count('0') == 1 and c.count('S') == 35: m = max(m, len(c))
# print(m)


# from re import *
# s = open('files/24_21421.txt').readline()
# rg = r'([1-9AB][0-9AB]+[02468A])'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(m, len(m))



# s = open('files/24_21717.txt').readline()
# c = ''
# m = 192391293123
# k = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'RSQ': k += 1
#     if c[-1] != 'Q':
#         while k >= 130:
#             if k == 130: m = min(m, len(c))
#             if c[:3] == 'RSQ': k -= 1
#             c = c[1:]
# print(m)



# from re import *
# s = open('files/24_21908.txt').readline()
# rg = r'[1-9ABCD][0-9ABCD]*[02468AC]'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = lambda x : int(x, 14))
# print(len(m))




# s = open('files/24_31230.txt').readline()
# c = ''
# m = 2913921939123
# k = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'ABC': k += 1
#     if c[-1] == 'C':
#         while k >= 110: 
#             if k == 110: m = min(m, len(c))
#             if c[:3] == 'ABC': k -= 1
#             c = c[1:]
# print(m)



# s = open('files/24_2942.txt').readline()
# from re import *
# reg = r'(AC|AB)+'
# m = max((x.group() for x in finditer(reg, s)), key = len)
# print(len(m)//2)



# s = open("files/24_26549 (1).txt").readline()

# k = m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025':
#         while c.count('2025') > 50: c = c[1:] 
#         if c.count('2025') == 50 and c.count('Y') >= 140: m = max(m, len(c))
# print(m)



# s = open('files/24_9169 (1).txt').readline()
# c = ''
# m = 129391293
# for r in range(len(s)):
#     c += s[r]
#     while c.count('BAD') + c.count('FAT') == 3: 
#         m = min(m, len(c))
#         c = c[1:]
# print(m)



# s = open('files/24_1144 (1).txt').readline()
# c = ''
# m = 291391293
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     if c[-1] == 'F' and len(c) > 2:
#         if c[0] == 'A': m = min(m, len(c))
# print(m)



# s = open('files/24_1145 (1).txt').readline()
# c = ''
# m = 201301023
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D':
#         if c[0] == c[-1] and len(c) > 2: m = min(m, len(c))
#         c = 'D'
# print(m)



# s = open('files/24_21717.txt').readline()
# c = ''
# m = 1238123
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] != 'Q':
#         while c.count('RSQ') == 130:
#             m = min(m, len(c))
#             c = c[1:]
# print(m)



# s = open('files/24_28943.txt').readline()
# c = ''
# for z in 'AEIOUY': s = s.replace(z, 'A')
# m = 213992139213
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A':
#         while c.count('20') >= 26:
#             if c.count('20') == 26 and c.count('A') == 1: m = min(m, len(c))
#             c = c[1:]
# print(m)




# s = open('files/24_14512 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '0123456789':
#         if c[0] != c[-1] and c.count('B') == c.count('C'): 
#             m = max(m, len(c))
#         c = c[-1]
# print(m)




# from re import *
# s = open('files/24_21981.txt').readline()
# reg = r'([1-9A-F][0-9A-F]*)'
# reg = rf'(?=({reg}))'
# mx = 0
# for i in finditer(reg, s):
#     t = i.group(1)
#     if t.count('B') == 10:
#         mx = max(mx, int(t, 16))
#     if int(t, 16) == mx:
#         print(len(t))



# from re import *
# s = open('files/24_22358.txt').readline()
# reg = r'([1-9AB][0-9AB]*[0369])'
# reg = rf'(?=({reg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = lambda x: int(x, 12))
# print(s.find(m))



# from re import *
# s = open('files/24_24895.txt').readline()
# nm = r'[1-9]+'
# rg = rf'{nm}([*+]{nm}){{39}}'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(m, len(m))


# from re import *
# s = open('files/24_19970.txt').readline()
# nm = r'([1-9][0-9]*[05]|0)'
# rg = rf'{nm}([*+]{nm})+'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(len(m))



# from re import *
# s = open('files/24_31129.txt').readline()
# nm = r'([1234][01234]*|0)'
# rg = rf'{nm}([*-]{nm})+'
# reg = rf'(?=({rg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(len(m))


# rim = dict()
# for s in open('files/rim.txt'):
#     d, r = s.split()
#     rim[int(d)] = r

# s = open('files/24_31160.txt').readline()
# mn = 0
# for i in range(1, 4000):
#     if rim[i] in s:
#         if len(rim[i]) == 13:
#             print(i, rim[i])
#         mn = max(mn, len(rim[i]))
# #print(mn)




# def fib(n):
#     x, y = 0, 1
#     while y < n:
#         x, y = y, x+y
#     return y == n

# c = 0
# for i in range(1000, 10**7+1):
#     if fib(i) == True:
#         j = [int(x) for x in str(i)]
#         mx = max(j)
#         mn = min(j)
#         nw = int(str(mx)+str(mn))
#         if nw >= 90:
#             c += 1
#     else:
#         reversed_str = str(i)[::-1]
#         if len(reversed_str) >= 2:
#             nw = int(reversed_str[0] + reversed_str[1])
#             if nw >= 90:
#                 c += 1
# print(c)





# s = open('files/24_1077 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while 'A' in c or 'B' in c or 'C' in c: c = c[1:]
#     if all(c[i]<=c[i+1] for i in range(len(c)-1)): m = max(m, len(c))
# print(m)


# s = open('files/24_1144 (1).txt').readline()
# c = ''
# m = 324923492394
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     if c[-1] == 'F' and len(c) > 2: m = min(m, len(c))
# print(m)



# s = open('files/24_1145 (1).txt').readline()
# c = ''
# m = 912300123
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D':
#         if c[0] == c[-1] and len(c)> 2: 
#             m = min(m, len(c))
#         c = 'D'
# print(m)



# s = open('files/24_21717.txt').readline()
# c = ''
# k = 0
# m = 32940923094
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'RSQ': k += 1
#     if c[-1] != 'Q':
#         while k == 130: 
#             if c[:3] == 'RSQ': k -= 1
#             m = min(m, len(c))
#             c = c[1:]

# print(m)


# s = open('files/24_28943.txt').readline()
# for z in 'AEIOUY': s = s.replace(z, 'A')
# c = ''
# k = 0
# m = 2394929342
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A':
#         while c.count('20') >= 26:
#             if c.count('20') == 26: m = min(m, len(c))
#             c = c[1:]
#         c = ''
# print(m)



# s = open('files/24_14512 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '12345678':
#         if c.count('B') == c.count('C') and c[0] != c[-1]: 
#             m = max(m, len(c))
#         c = c[-1]
# print(m)



# s = open('files/24_23381.txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '02468':
#         if len(set(c)) <= 3:
#             m = max(m, len(c))
#         c = c[-1]
# print(m)


# from re import *
# s = open('files/24_21981.txt').readline()
# reg = r'([1-9A-F][0-9A-F]+)'
# reg  = rf'(?=({reg}))'
# m = 0
# c = []
# for i in finditer(reg, s):
#     t = i.group(1)
#     if t.count('B') == 10:
#         m = max(m, int(t, 16))
# #print(m)


#print(len(hex(672622180843133398960527930293647425079729001498762297465106514728343521795421003848459610919417539811247343276394863001850752996350653247167805644595777481895424394129125944503357141931558754669741378302663414440246337819950502019782901921742469139792795106257904031994760268949911316111705385341748029824851500077392472179021627553860865100774031362224396707137173509274339670116503011036373913235029050705952060702964323730014)[2:]))


# s = open('files/24_2422 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while 'QW' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24_31230.txt').readline()
# c = ''
# k = 0
# m = 2934929342
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'ABC': k += 1
#     if c[-1] == 'C':
#         while k >= 110:
#             if k == 110: m = min(m, len(c))
#             if c[:3] == 'ABC': k -= 1
#             c = c[1:]
#     if r % 100000 == 0: print(r, len(c), m)
# print(m)



# s = open('files/1_24_23169 (1).txt').readline()
# m = 0
# for z in '0123456789': s = s.replace(z, '0')
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D': c= 'D'
#     if c.count('0') == 50: m = max(m, len(c))
# print(m)


# s = open('files/24_2478.txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while len(c) >= 3 and c[-3] == c[-2] == c[-1]: c = c[-2:]
#     m = max(m, len(c))
# print(m)

# from re import *
# s = open('files/24_16269.txt').readline()
# s = s.replace('XXXX', 'XX XX').replace('YYYY', 'YY YY').replace('ZZZZ', 'ZZ ZZ')
# reg = r'(XX|YY|ZZ)+'
# reg = rf'(?=({reg}))'
# m = max([x.group(1) for x in finditer(reg, s)], key = len)
# print(len(m))


# s = open('files/24_19489.txt').readline()
# l = m = k1 = k2 = 0
# for r in range(len(s)):
#     if s[r-2] + s[r-1] + s[r] == 'WWF': k1 += 1
#     if s[r-4] + s[r-3] + s[r-2] + s[r-1] + s[r] == 'WSFWW': k2 += 1
#     while k2 > 0:
#         if s[l] + s[l+1] + s[l+2] == 'WWF': k1 -= 1
#         if s[l] + s[l+1] + s[l+2] + s[l+3] + s[l+4] == 'WSFWW': k2 -= 1
#         l += 1
#     if k1 <= 120 and k2 == 0:
#         m = max(m, r - l + 1)
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)



# s = open('files/24_26549 (1).txt').readline()
# m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025':
#         while c.count('2025') > 50: c = c[1:]
#         if c.count('2025') == 50 and c.count('Y') >= 140: m = max(m, len(c))
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)


# s = open('files/24_1144 (1).txt').readline()
# m = 324234234
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'A': c = 'A'
#     if len(c)>2 and c[-1] == 'F': m = min(m, len(c))
# print(m) 


# s = open('files/24_1145 (1).txt').readline()
# c = ''
# m = 923492934
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == 'D':
#         if c[0] == c[-1] and len(c) > 2: m = min(m, len(c))
#         c = 'D'
# print(m)

# s = open('files/24_21717.txt').readline()
# m = 923492394
# c = ''
# k = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'RSQ': k += 1
#     if c[-1] != 'Q':
#         while k >= 130:
#             if k == 130: m = min(m, len(c))
#             if c[:3] == 'RSQ': k -= 1
#             c = c[1:]
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)


# s = open('files/24_28943.txt').readline()
# c = ''
# for z in 'AEIOUY': s = s.replace(z, 'A')
# m = 23402034032
# k = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-2:] == '20': k += 1
#     if c[-1] == 'A':
#         while k >= 26:
#             if k == 26 and c.count('A') == 1: m = min(m, len(c))
#             if c[:2] == '20': k -= 1
#             c = c[1:]
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)



# s = open('files/24_14512 (2).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] in '0123456789':
#         if c[-1] != c[0] and c.count('B') == c.count('C'): m = max(m ,len(c))
#         c = c[-1]
# print(m)


# s = open('files/24_23381.txt').readline()
# c = ''
# for z in '02468': s = s.replace(z, '0')
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-1] == '0':
#         if c[0] == c[-1] and len(set(c)) == 2: m = max(m, len(c))
#         c = c[-1]
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)


# s = open('files/24_1205 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while 'G' in c or 'W' in c or 'P' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)



# s = open('files/24_1302.txt').readline()
# m = 0
# c = ''
# for r in range(len(s)):
#     c += s[r]
#     while 'XZZY' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24_3163.txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while 'PR' in c and 'ST' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24.23_19887.txt').readline()
# c = ''
# for z in '2468': s = s.replace(z, '0')
# for z in '3579': s = s.replace(z, '1')
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while '00' in c or '11' in c: c = c[1:]
#     m = max(m, len(c))
# print(m)


# s = open('files/24_13085.txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     while c.count('X') > 1 or c.count('Y') > 1: c = c[1:]
#     if c.count('X') == 1 and c.count('Y') == 1: m = max(m, len(c))
# print(m)


# s = open('files/24_26549 (1).txt').readline()
# c = ''
# m = 0
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025':
#         while c.count('2025') > 50: c = c[1:]
#         if c.count('Y')>=140 and c.count('2025') == 50: m = max(m, len(c))
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)


# s = open('files/24_26078.txt').readline()
# c = ''
# k1 = k2 = 0
# m = 329492349324
# for r in range(len(s)):
#     c += s[r]
#     if c[-4:] == '2025': k1 += 1
#     if c[-1] == 'W': k2 += 1
#     while k2 >= 90:
#         if k1>=110 and k2 == 90: m =min(m, len(c))
#         if c[:4] == '2025': k1 -= 1
#         if c[0] == 'W': k2 -= 1
#         c = c[1:]
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)



# s = open('files/24_21717.txt').readline()
# c = ''
# k = 0
# m = 932492934
# for r in range(len(s)):
#     c += s[r]
#     if c[-3:] == 'RSQ': k += 1
#     if c[-1] != 'Q':
#         while k >= 130:
#             if k == 130: m = min(m, len(c))
#             if c[:3] == 'RSQ': k -= 1
#             c = c[1:]
#     if r % 100000 == 0: print(r, len(s), m)
# print(m)




