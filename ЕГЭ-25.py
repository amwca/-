#1
'''
def dels(n):
    D = set()
    for d in range(2, int(n**0.5)+1):
        if n%d == 0:
            D.add(d)
            D.add(n//d)
    return sorted(D)

summ = 0
for n in range(4986, 32599+1):
    D = dels(n) #список делителей числа n
    if len(D) == 2:
        summ+=n
print(summ)
'''
#2
'''
def dels(n):
    D = set()
    for d in range(1, int(n**0.5)+1):
        if n%d == 0:
            D.add(d)
            D.add(n//d)
    return sorted(D)

for n in range(333555, 777999+1):
    D = [d for d in dels(n) if 10<=d<=99]
    if len(D) == 35:
        print(n, D[0], D[-1])
'''
#3
'''
def dels(n):
    return sorted({x for d in range(1, int(n**0.5)+1)
                   if n%d == 0 for x in [d, n//d]})

for n in range(326496, 649632+1):
    D = dels(n)
    d0 = [x for x in D if x%2 == 0]
    d1 = [x for x in D if x%2 == 1]
    if len(d0) == len (d1):
        if len(d0) >= 70:
            mi = min([x for x in D if x > 1000])
            print(n, mi)
'''
#31519
'''
def is_prime(n):
    if n<=1: return False
    for d in range(2, int(n**0.5)+1):
        if n%d == 0: return False
    return True

def dels(n):
    D = set()
    for d in range(2, int(n**0.5)+1):
        if n%d == 0:
            D.add(d)
            D.add(n//d)
            if len(D) > 2: return []
    return sorted (D)

for n in range(1_103_285_717+1, 5_000_000_000):
    D = dels(n)
    if len(D) == 2 and n == D[0] * D[1]: # Исправлена опечатка D[1]
        if str(D[0]).count('16') == 1 and str(D[1]).count('16') == 1:
            if is_prime(D[0]) and is_prime(D[1]):
                print(n, D[0])
    if len(D) == 1 and n == D[0]**2:
        if str(D[0]).count('16') == 1:
            if is_prime(D[0]):
                print(n, D[0])
                
'''
#УРОК
'''
def fact(n):
    mult = []
    d = 2
    while d*d <= n:
        if n%d == 0:
            mult.append(d)
            n//=d
        else: d+=1
    if n!= 1: mult.append(n)
    return mult
            
cnt = 0
for n in range(6_651_221, 10_000_000):
    D = fact(n)
    if len(D) == 2:
        if str(D[0]).count('2') == 1 and str(D[1]).count('2') == 1:
            print(n, D[1])
            cnt+=1
            if cnt == 5: break
'''
#кегэ
'''
def fact(n):
    mult = []
    d = 2
    while d*d <= n:
        if n%d == 0:
            mult.append(d)
            n//=d
        else: d+=1
    if n>0: mult.append(n)
    return mult

cnt = 0
for n in range(2_626_695_891, 10_000_000_000):
    D = fact(n)
    if len(D) == 2:
        if str(D[0]).count('67') == 1 and str(D[1]).count('67') == 1:
            print(n, min(D))
            cnt+=1
            if cnt==5: break
'''
#кегэ
'''
def dels(n):
    D = set()
    for d in range(2, int(n**0.5)+1):
        if n%d == 0:
            if sum(map(int, str(d))) == 13:
                D.add(d)
            if sum(map(int, str(n//d))) == 13:
                D.add(n//d)
    return sorted(D)

cnt = 0
for n in range(700_001, 1_000_000):
    D = dels(n)
    if len(D) > 0:
        print(n, D[0])
        cnt+=1
        if cnt == 5: break
'''
#3
def fact(n):
    mult = []
    d = 2
    while d*d <= n:
        if n%d == 0:
            mult.append(d)
            n//=d
        else: d+=1
    if n>0: mult.append(n)
    return mult

cnt = 0
for n in range(3_909_601, 10_000_000):
    D = fact(n)
    if len(D) == 7:
        if D[-1] > sum(x for x in D if x!= D[-1]):
            print(n, D[-1])
            cnt+=1
            if cnt == 5: break



























