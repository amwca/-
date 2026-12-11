#25132
'''
from itertools import product
num = 0
summ = 0
for s in product('агдейсэ', repeat = 6):
    s = ''.join(s)
    num+=1
    if 'егэ' in s:
        summ+=num
print(summ)
'''
#24984
'''
from itertools import product
kv = [x**2 for x in range(1,16)]
cnt=0
for s in product('0123456789abcdef', repeat = 5):
    s = ''.join(s)
    if s[0] != '0':
        check1 = [x for x in s if s.count(x)>2]
        check2 = [x for x in s if int(x,16) in kv]
        if len(check1) == 0 and len(check2)>0:
            cnt+=1
print(cnt)
'''
#23
'''
def f(x, stop, p):
    if x == stop: return 1
    if x > stop: return 0
    s = 0
    if p!= '+1': s += f(x+1, stop, '+1')
    if p!= '+3': s += f(x+3, stop, '+3')
    if p!= '*' and str(x).count('1')>0:
        x = int(str(x).replace('1', '3'))
        s+=f(x,stop,'*')
    return s
print(f(11,94,''))
'''
#29977
def f(x, stop):
    if x == stop: return 1
    if x < stop: return 0
    if x == 9: return 0
    return f(x-1, stop)+f(x-3, stop)+f(x//2, stop)
print(f(19,12)*f(12,3))



            
