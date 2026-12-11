#7
'''
from itertools import *
num = 0

for s in product('аекнтц', repeat = 5):
    s = ''.join(s)
    num+=1
    if num%2 == 0:
        if s[0] not in 'аек' and s.count('т') >= 1:
            print(num)
            break
'''
#13
'''
def f(x, stop):
    if x > stop: return 0
    if x == 0: return 1

    s = str(x)
    if s[1] < s[2]:
        s = s[0] + s[2] + s[1]
        return f(x+1, stop) + f(s, stop)
    else:
        return f(x+1, stop)
print f(100, 140)
'''
#14
'''
alf = sorted('0123456789qwertyuiopasdfghjklzxcvbnm')[:22]
for x in alf:
    n = int(f'27{x}98876', 22)+\
        int(f'26{x}51', 22)+\
        int(f'711{x}5', 22)
    if n % 21 == 0:
        print(n//21)
        break
'''
#14
'''
n = 3*3125**8 + 2*625**7 - 4*625**6 + 3*125**5 - 2*25**4 - 2025
cnt = 0
while n > 0:
    if n%25 == 0: cnt+=1
    n//=25
print(cnt)
'''
#14
'''
for x in range(2030, -1, -1):
    n = 7**170 + 7**100 - x
    cnt = 0
    while n > 0:
        if n%7==0:
            cnt+=1
        n//=7
    if cnt == 71:
        print(x)
        break
'''
#15












