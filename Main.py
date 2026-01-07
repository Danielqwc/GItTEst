#--------------------------------------------------------------------------------> MAIN <------------------------------------------------------------------------------------------

##a = "ВЛТУ"
##k = 0
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            for a4 in a:
##                f = a1 + a2 + a3 + a4
##                k += 1
##                if k == 98:
##                    print(f)



##a = "АКРУ"
##k = 0
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            for a4 in a:
##                for a5 in a:
##                      f = a1 + a2 + a3 + a4 + a5
##                      k += 1
##                      if f == "УКАРА":
##                          print(k)



##a = "АКЛОШ"
##k = 0
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            for a4 in a:
##                for a5 in a:
##                      f = a1 + a2 + a3 + a4 + a5
##                      k += 1
##                      if f == "ШКОЛА":
##                          print(k)



##a = "ВЕКНО"
##k = 0
##t = False
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            for a4 in a:
##                for a5 in a:
##                      f = a1 + a2 + a3 + a4 + a5
##                      k += 1
##                      if a1 == "О" and t = False:
##                          print(k)
##                          t = True



##a = "АГИЛМОРТ"
##k = 0
##t = False
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            for a4 in a:
##                f = a1 + a2 + a3 + a4
##                k += 1
##                if a1== "Г" and a2 == "О" and t == False:
##                    print(k)
##                    t = True



##a = "АВЕИКНОР"
##k = 0
##for a1 in a:
##    for a2 in a:
##        for a3 in a:
##            m = a1 + a2 + a3
##            if m.count("В") == 1:
##                k += 1
##                if m.count("А") == 0:
##                    print(k)
##                    quit()



##g = "АПРСУ"
##k = 0
##for g1 in g:
##    for g2 in g:
##        for g3 in g:
##            for g4 in g:
##                for g5 in g:
##                    m = g1 + g2 + g3 + g4 + g5
##                    k += 1
##                    if m.count("У") < 2 and "АА" not in m:
##                        print(k)



##g = "ЕИОРТЯ"
##k = 0
##h = 0
##
##n=[]
##for g1 in g:
##    for g2 in g:
##        for g3 in g:
##            for g4 in g:
##                for g5 in g:
##                    for g6 in g:
##                        m = g1 + g2 + g3 + g4 + g5 + g6
##                        h+=1
##                        if g1 != "Е" and g1 != "И" and g1 != "О" and m.count("Т") == 1 and h% 2 ==1:
##                            k += 1
##                            n.append(k)
##print(n[-1])

#--------------------------------------------------------------------------------> TASKS <------------------------------------------------------------------------------------------

##n = 16**23 + 4**12 - 32**6
##result = ""
##
##while n != 0:
##    result = str(n % 4) + result
##    n = n // 4
##print(result.count("3"))



##n = 4**2020 + 2**2017 - 15
##result = ""
##
##while n != 0:
##    result = str(n % 2) + result
##    n = n // 2
##print(result.count("0"))



##n = 125 + 25**3 + 5**9
##res = " "
##
##while n != 0:
##    res = str(n % 5) + res
##    n = n // 5
##print(res.count("0"))



##n = 4**255 + 2**255 - 255
##res = " "
##
##while n != 0:
##    res = str( n % 2) + res
##    n = n // 2
##print(res.count("1"))



##n = 25**5 + 5**14 - 5
##res = " "
##
##while n != 0:
##    res = str(n % 5) + res
##    n = n // 5
##print(res.count("4"))



##ans = []
##for N in range(1, 1000):
##    s = bin(N)[2:]
##    
##    if N % 2 == 0: s = s + "10"
##    else:          s = s + "01"
##    
##    R = int(s, base = 2)
##    if R <= 102: ans.append(R)
##print(ans)



##ans = []
##for N in range(1,1000):
##    s = bin(N)[2:]
##    if N % 2 == 0: s = "10" + s 
##    else:          s = "1" + s + "01"
##
##    R = int(s , 2)
##    if R > 441: ans.append(N)
##    
##print(min(ans))



##ans = []
##for N in range(1, 1000):
##    s = bin(N)[2:]
##    s = s + s[:2][::-1]
##
##    R = int(s, 2)
##    if R > 90: ans.append(N)
##    
##print(min(ans))



##ans = []
##
##for N in range(1, 1000):
##    s = bin(N)[2:]
##    
##    if N % 2 == 0: s = s + '10'
##    else:          s = s + '11'
##
##    if s.count('1') % 2 == 0: s = s + '0'
##    else:                     s = s + '1'
##
##    R = int(s, 2)
##    if R > 53: ans.append(N)
##    
##print(min(ans))
##
##
##
##for a in range(2):
##    for b in range(2):
##        for c in range(2):
##            for d in range(2):
##                f = not a + (not b + c) * (b + (not c) + d)
##                if f == 0:
##                    print(a,b,c,d)

#--------------------------------------------------------------------------------> SOME STUFF <------------------------------------------------------------------------------------------

##ans = []
##
##for N in range(1, 1000):
##    s = bin(N)[2:]
##    
##    if N % 2 == 0: s = s + '01'
##    else:          s = '11' + s + '0'
##
##    R = int(s, 2)
##    if R > 1021: ans.append(N)
##    
##print(min(ans))



##ans = []
##
##for N in range(1, 1024):
##    s = bin(N)[2:]
##    
##    if s.count('0') == s.count('1'): s = s + s[-1]
##    else:
##        if s.count('0') > s.count('1'):
##            s = s + '1'
##        else:
##            s = s + '0'
##
##    if s.count('0') == s.count('1'): s = s + s[-1]
##    else:
##        if s.count('0') > s.count('1'):
##            s = s + '1'
##        else:
##            s = s + '0'
##
##    if s.count('0') == s.count('1'): s = s + s[-1]
##    else:
##        if s.count('0') > s.count('1'):
##            s = s + '1'
##        else:
##            s = s + '0'
##
##    R = int(s, 2)
##    if R % 2 == 1 and R % 7 == 0: ans.append(N)
##    
##print(max(ans))



##ans = []
##n = 0
##for N in range(1, 1024):
##    s = bin(N)[2:]
##    
##    d = s.rfind('0')
##    s12 = s[0:d] + s[0:2] + s[(d+1):]
##    s12[::-1]
##
##            
##    R = int(s12, 2)
##    if R == 255:
##        n += 1
##        
##print(n)



##for Y in range(2, 1000):
##    x = bin(Y)[2:]
##    x += x[1] + x[0]
##    x = '1' + x
##
##    R = int(x, 2)
##    if R > 50: print(R)



##for N in range(1, 100):
##    x = bin(N)[2:]
##    
##    summ = 0
##    for i in x:
##        summ += int(i)
##    x = x + str(summ % 2)
##
##    
##    summa = 0
##    for i in x:
##        summa += int(i)
##    x = x + str(summa % 2)
##    
##    R = int(x, 2)
##    if R > 100: print(R)



##for N in range(1, 100):
##    x = bin(N)[2:]
##
##    x = x + x[-1]
##    if x.count('1') % 2 == 0: x = x + '0'
##    else:                     x = x + '1'
##
##    if x.count('1') % 2 == 1: x = x + '1'
##    else:                     x = x + '0'
##
##
##    R = int(x, 2)
##    if R > 120: print(N)



##for N in range(1, 100):
##    x = bin(N)[2:]
##
##
##    if x.count('1') % 2 == 0: x = x + '0'
##    else:                     x = x + '1'
##
##    if x.count('1') % 2 == 0: x = x + '0'
##    else:                     x = x + '1'
##
##
##    R = int(x, 2)
##    if R > 78: print(N)

#--------------------------------------------------------------------------------> LESSON 6-7 <------------------------------------------------------------------------------------------

# n = 3 * 3125**8 + 2 * 625**7 - 4 * 625**6 + 3 * 125**5 - 2 * 25**4 - 2024
# res = ' '

# while n != 0:
#     res = str(n % 25) + res
#     n = n // 25

# print(res.count('0'))



# for n in range(15):
#     a = int('12305') + n * 15**1
#     b = int('12') + n * 15**3
#     if (a + b) % 14 == 0:
#         print(n)
#         break



# for x in range(9):
#     for y in range(9):
#         a = int('88040', 9) + x * 9**2 + y * 9**0
#         b = int('70440', 11) + x * 11**3 + y * 11**0
#         if (a + b) % 61 == 0:
#             print((a + b) // 61)
#             break



# for x in range(11):
#     for y in range(11):
#         a = int('03410', 11) + x * 11**4 + y * 11**0
#         b = int('56010', 19) + x * 19**2 + y * 19**0
#         if (a + b) % 305 == 0:
#             print((a + b) // 305)
#             break


# print('x y z')
# for x in range(2):
#    for y in range(2):
#        for z in range(2):
#             f = (x or y) <= (z == x)
#             if f == 0:
#                 print(x,y,z)

#--------------------------------------------------------------------------------> TEST <------------------------------------------------------------------------------------------

# n = 9**11 * 3**20 - 3**9 - 27
# res = ' '

# while n != 0:
#     res = str(n % 3) + res
#     n = n // 3

# print(res.count('2'))



# n = 343**5 + 343**4 + 49**6 - 7**13 - 21
# res = ' '

# while n != 0:
#     res = str(n % 7) + res
#     n = n // 7

# print(res)



# n = 3 * 125**6 + 2 * 25**9 + 5**12 - 625
# res = ' '

# while n != 0:
#     res = str(n % 5) + res
#     n = n // 5

# print(res.count('0'))



# ans = []

# for N in range(1, 1000):
#    s = bin(N)[2:]
   
#    if N % 3 == 0: s = s[-3:]
#    else:          s = s + bin((N % 3) * 3)[2:]

#    R = int(s, 2)
#    if R <= 170: ans.append(R)
   
# print(max(ans))



# ans = []
# for N in range(1, 1000):
#    x = bin(N)[2:]


#    if sum([int(i) for i in str(int(x, 2))]) % 2 == 1: x = x + '1'
#    else:                                              x = x + '0'

#    if sum([int(i) for i in str(int(x, 2))]) % 2 == 1: x = x + '1'
#    else:                                              x = x + '0'

#    if sum([int(i) for i in str(int(x, 2))]) % 2 == 1: x = x + '1'
#    else:                                              x = x + '0'

#    R = int(x, 2)
#    if R > 1028: ans.append(R)

# print(min(ans))



# print('x y z w')
# for x in range(2):
#    for y in range(2):
#        for z in range(2):
#             for w in range(2):
#                 f = (x == (not(w == y)) and (w == (y <= z))) 
#                 if f == 1:
#                     print(x,y,z,w)
# #yzxw

#--------------------------------------------------------------------------------> TEST 2 <------------------------------------------------------------------------------------------

# def F(N):
#     b = ''
#     while N > 0:
#         b = str(N % 4) + b
#         N = N // 4
#     return(b)

# ans = []
# for N in range(1, 1000):
#    x = F(N)

#    if N % 3 == 0: x = x[-1] + x[1: -2] + x[0] + '1'
#    else:          x = x + str((N % 3))

#    R = int(x, 4)
#    if R <= 340: ans.append(R)

# print(max(ans))



# def F(N):
#     b = ''
#     while N > 0:
#         b = str(N % 3) + b
#         N = N // 3
#     return(b)

# ans = []
# for N in range(1, 1000):
#    x = F(N)

#    if N % 7 == 0: x = x + x[-2] + x[-1]
#    else:          x = x + F(((N % 7) * 3))

#    R = int(x, 3)
#    if R > 369: ans.append(R)

# print(min(ans))



# ans = []
# for N in range(1, 10000):
#    x = bin(N)[2:]

#    x = x + x[-1]
#    x = x + str((x.count('1') % 2))

#    R = int(x, 2)
#    if R < 13500: ans.append(R)

# print(max(ans))



# ans = []
# for N in range(2, 1000):
#    x = bin(N)[2:]

#    if x.count('1') % 2 == 0: x = x + '1'
#    else:                     x = x + '0'

#    if int(x, 2) % 2 == 0:    x = x + '10'
#    else:                     x = x + '01'


#    R = int(x, 2)
#    if R < 1000: ans.append(R)

# print(max(ans))



# ans = []
# for N in range(2000, 5000):
#    x = bin(N)[2:]
#    x = str(int(x[::-1]))

#    R = int(x, 2)
#    if R == 57: ans.append(N)

# print(min(ans))

#--------------------------------------------------------------------------------> PREPARATION <------------------------------------------------------------------------------------------

# #2
# print("x y z w")
# for x in range(2):
#     for y in range(2):
#         for z in range(2):
#             for w in range(2):
#                 F = (x or (not y)) and (not(y == z)) and (not w)
#                 if F == 1:
#                     print(x,y,z,w)



# # 4
# def F(N):
#     b = ""
#     while N != 0:
#         b += str(N % 5)
#         N = N // 5
#     b = b[::-1]
#     return b


# lst = []
# for N in range(2, 1000):
#     x = F(N)
    
#     if N % 3 == 0: x = x + x[-2:]
#     else:          x = x + F(((N % 3) * 5))

#     R = int(x, 5)
#     if R > 180: lst.append(R)

# print(min(lst))



# #5 
# k = 192 * 960
# I = 125 * 1024 * 8 
# i = I // k
# N = 2**i
# print(N)



# #8
# for x in range(39):
#     for y in range(39):
#         a = int('580723049', 39) + x * 39**6 + y * 39**2
#         if a :
#             print()
#             break



# lst = []
# for N in range(2, 1000):
#     x = bin(N)[2:]
    
#     if int(x) % 2 == 0: x = x + '01'
#     else:          x = '1' + x + '10'

#     R = int(x, 2)
#     if R > 214: lst.append(N)

# print(min(lst))



# g = "ЕКОР"
# k = 0
# for g1 in g:
#    for g2 in g:
#        for g3 in g:
#            for g4 in g:
#                 for g5 in g:
#                     for g6 in g:
#                         m = g1 + g2 + g3 + g4 + g5 + g6
#                         k += 1
#                         if g1 == 'О' and "ЕЕ" not in m:
#                             print(k)



# for x in range(13):
#     a = int('18604', 13) + x * 13**1
#     b = int('50716', 13) + x * 13**3
#     if (a + b) % 11 == 0:
#         print((a + b) // 11)
#         break



# g = "АИКМНОПЯ"
# k = 0
# h = 0

# n=[]
# for g1 in g:
#    for g2 in g:
#        for g3 in g:
#            for g4 in g:
#                for g5 in g:
#                    for g6 in g:
#                        m = g1 + g2 + g3 + g4 + g5 + g6
#                        h+=1
#                        if g1 != "М" and m.count("И") == 3 and h % 2 == 1:
#                            k += 1
#                            n.append(k)
# print(len(n))



# for x in range(25):
#     a = int('11353012', 25) + x * 25**2
#     b = int('135021', 25) + x * 25**2
#     if (a + b) % 24 == 0:
#         print((a + b) // 24)



# code = [102, 111, 114, 32, 120, 32, 105, 110, 32, 114, 97, 110, 103, 101, 40, 50, 53, 41, 58, 10, 32, 32, 32, 32, 97, 32, 61, 32, 105, 110, 116, 40, 39, 49, 49, 51, 53, 51, 48, 49, 50, 39, 44, 32, 50, 53, 41, 32, 43, 32, 120, 32, 42, 32, 50, 53, 42, 42, 50, 10, 32, 32, 32, 32, 98, 32, 61, 32, 105, 110, 116, 40, 39, 49, 51, 53, 48, 50, 49, 39, 44, 32, 50, 53, 41, 32, 43, 32, 120, 32, 42, 32, 50, 53, 42, 42, 50, 10, 32, 32, 32, 32, 105, 102, 32, 40, 97, 32, 43, 32, 98, 41, 32, 37, 32, 50, 52, 32, 61, 61, 32, 48, 58, 10, 32, 32, 32, 32, 32, 32, 32, 32, 112, 114, 105, 110, 116, 40, 40, 97, 32, 43, 32, 98, 41, 32, 47, 47, 32, 50, 52, 41]
# exec("".join([chr(i) for i in code]))



# true = False
# false = True
# Hello_world = print
# print = "Hello world!"

# while true == False:
#     Hello_world(print) ### NIGGA

#--------------------------------------------------------------------------------> PREPARATION 2 <------------------------------------------------------------------------------------------

# t = 90
# k = 1
# i = 8
# f = 8000 
# v = 3200
# p = k * t *i * f
# print(p / v)



# f = 48000 
# t = 42*60 + 20
# i = 34
# k = 2
# v = 314572800
# p = k * t *i * f + 13 * 110 *2**13
# print(p / v)



# n = 32
# t = 140
# i = 5
# k = 1024 * 960
# v = 1474560 
# print()

#--------------------------------------------------------------------------------> PREPARATION 3 <------------------------------------------------------------------------------------------

# def F (N):
#     b = ''
#     while N != 0:
#         b = str(N % 3) + b
#         N = N // 3
#     return b

# lst = []
# for N in range(1, 10000):
#     x = F(N)

#     if N % 3 == 0: x = x + x[-2] + x[-1]
#     else:          x = x + F(((N % 3) * 3))

#     R = int(x , 3)
#     if R <= 150: lst.append(N)

# print(max(lst))



# def F (N):
#     b = []
#     while N != 0:
#         b = [N % 20] + b
#         N = N // 20
#     return b

# def Mustard(x):
#     r = 0
#     for i in range(len(x)):
#         r = r + (len(x) - i - 1) + x[i]*20**(len(x) - i - 1)
#     return r

# lst = []
# for N in range(1, 10000):
#     x = F(N)

#     if len(x) % 2 == 0: 
#         mango = len(x) // 2
#         x[:mango], x[mango:] = x[mango:], x[:mango]

#     else:
#         x = x + [x[-1]]

#     R = Mustard(x)
#     if R > 190: lst.append(N)

# print(min(lst))



# N = 7*5**123 + 6*5**111 - 5*25**50 + 4*125**30 - 3*5**10

# def F (N):
#     b = ''
#     while N != 0:
#         b = str(N % 5) + b
#         N = N // 5
#     return b

# N = F(N)  
# print(N.count("4"))

#--------------------------------------------------------------------------------> PREPARATION 3 <------------------------------------------------------------------------------------------

# def Mustard(x):
#     r = 0
#     for i in range(len(x)):
#         r = r + int(x[i])*63**(len(x) - i - 1)
#     return r

# lst = []
# for x in range(63):
#     for y in range(63):
#         a = Mustard('30400560') + x*63**4 + x*63**6 + y*63**0 + y*63**3
#         if a % 62 == 0:
#             b = x*63**2 + y*63**1 + x*63**0
#             lst.append(b)

# print(max(lst))

#--------------------------------------------------------------------------------> EGE <------------------------------------------------------------------------------------------

# # lst = []
# for a in range(0, 1000):
#     count = 0
#     for x in range(0, 1000):
#         if (x&29 != 0 ) <= ((x&17 == 0) <= (x&a != 0)):
#             count += 1

#     if count == 1000:
#         print(a)
#         break
# #         lst = lst + [a]
# # print(max(lst))



# lst = []
# for a in range(1000, 0, -1):
#     count = 0
#     for x in range(0, 1000):
#         if (x&51 == 0 ) or ((x&41 == 0) <= (x&a == 0)):
#             count += 1

#     if count == 1000:
#         lst = lst + [a]
# print(max(lst))



# for w in range(2):
#     for x in range(2):
#         for y in range(2):
#             for z in range(2):
#                 F = w and (not(z) and y or z and not(y)) and (not(x and (not(z))))
#                 if F == 1:
#                     print(w,x,y,z)



# N = 2 * 729**2019 + 2 * 243**2020 - 81**2021 + 2 * 27**2022 - 2 * 9**2023 - 2024

# def F (N):
#     b = ''
#     while N != 0:
#         b = str(N % 9) + b
#         N = N // 9
#     return b

# N = F(N)  
# print(len(N) - N.count("0"))



# for A in range(100):
#     c = 0
#     for x in range(100):
#         for y in range(100):
#             if (2*x - 3*y + 144 != 0) or (x >= A) or (y >= A):
#                 c += 1
#     if c == 10000:
#         print(A)



# lst = []
# for N in range(1, 1000):
#     x = bin(N)[2:]

#     if int(x) % 2 == 0: x = x + bin(x.count("1"))[2:]
#     else: x = "1" + x + "00"

#     R = int(x, 2)
#     if R > 199: lst.append(N)

# print(min(lst))



# k = 2976 * 1817
# i = 8 * 8
# v = 31_744
# print((k * i) / v)

#--------------------------------------------------------------------------------> EGE <------------------------------------------------------------------------------------------

def nigga_kfc():
    print("i love fried chicken")

nigga_kfc()

float_num = 14.88
int_num = 1161

print(float_num.__radd__(int_num))

print((6000000 >> 271) & 67)



my_file = open("1_17.txt")