#1
'''
from fnmatch import fnmatch
for n in range(0, 10**8, 171):
    if fnmatch(str(n), '1*23??56'):
        print(n, n//171)
'''
#2
'''
from fnmatch import fnmatch
for n in range(0,10**9, 451):
    if fnmatch(str(n), '10?451*3'):
        print(n, n//451)
'''
#3
#способ 1
'''
from fnmatch import fnmatch
for n in range(0, 10**9, 151):
    if fnmatch(str(n), '2?34?56?8'):
        print(n, n//151)
'''
#способ 2
'''
for x1 in range(10):
    for x2 in range(10):
        for x3 in range(10):
            n = int(f'2{x1}34{x2}56{x3}8')
            if n%151 == 0:
                print(n, n//151)
'''
#4
#способ 1
'''
from fnmatch import fnmatch
for n in range(0,10**12, 4013):
    if fnmatch(str(n), '123?4*5679'):
        print(n, n//4013)
'''
#способ 2
'''
from itertools import product
res = set()
for x1 in range(10):
    for k in range(1,4):
        for x2 in product( '_0123456789', repeat = k):
            x2 = ''.join(x2)
            n = f'123{x1}4{x2}5679'.replace('_', '')
            n = int(n)
            if n%4013 == 0:
                res.add(n)
for n in sorted(res):
    print(n, n//4013)
'''
#5
#способ 1
'''
from fnmatch import fnmatch
for n in range(0,10**9, 10980):
    if fnmatch(str(n), '20[13579][13579]22[02468]*'):
        print(n, n//10980)
'''
#способ 2
'''
from itertools import product
res = set()
for x1 in '13579':
    for x2 in '13579':       
        for k in range(1, 4):
            for x3 in product('_02468', repeat = k):
                x3 = ''.join(x3).replace('_','')
                n = int(f'20{x1}{x2}22{x3}')
                if n%10980 == 0:
                    res.add(n)

for n in sorted(res):
    print(n, n//10980)
'''
#6
'''
from itertools import product

res = set()
for x1 in '02468':
    for b in range(1, 4):
        for x2 in product('_13579', repeat = b):
            x2 = ''.join(x2).replace('_', '')
            n = int(f'1{x1}2157{x2}4')
            if n%133 == 0:
                res.add(n)
for n in sorted(res):
    print(n, n//133)
'''
#7
from itertools import product
res = set()
for x1 in '123456':
    for k in range(1, 4):
        for x2 in product('_0123456', repeat = k):
            x2 = ''.join(x2).replace('_','')
            n = int(f'{x1}213{x2}5664', 7)
            if n < 10**9 and n%333 == 0:
                res.add(n)
for n in sorted(res):
    print(n, n//333)
































