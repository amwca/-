#2983 Поляков
'''
c = 0
for s in open('9_4983.txt'):
    s = sorted([int(x) for x in s.split()])
    if (s[0]+s[-1])**2 > s[1]**2+s[2]**2+s[3]**2:
        c+=1
print(c)
'''
#5337 Поляков
'''
cnt = 0

for s in open('9_5337.txt'):
    s = sorted([int(x) for x in s.split()])
    if s[-1] < sum(s[:-1]):
        if s[0]+s[-1] == s[1]+s[2]:
            cnt += 1
print(cnt)
'''
#5522 Поляков
'''
cnt = 0
for s in open('9_5522.txt'):
    s = sorted([int(x) for x in s.split()])
    s3 = [x for x in s if s.count(x) == 3]
    s1 = [x for x in s if s.count(x) == 1]

    if len(s3) == 3 and len(s1) == 3:
        if sum(s1)*3 <= s3[0]**3:
            cnt+=1
print(cnt)
'''
#5030 Поляков
'''
cnt = 0
for s in open('9_5030.txt'):
    s = sorted([int(x) for x in s.split()])
    if s[0] == s[1] and s[2]==s[3] and s[4] == s[5]:
        cnt+=1
print(cnt)
'''
#6106 Поляков
'''
cnt = 0
for s in open('9_6106.txt'):
    s = [int(x) for x in s.split()]
    nech = [x for x in s if x%2 != 0]
    if (len(set(s)) < 6) + (len(nech) == 3) == 1:
        cnt+=1
print(cnt)
'''
#6141 Поляков
'''
cnt = 0
for s in open('9_6141.txt'):
    s = [int(x) for x in s.split()]
    chet = [x for x in s if x%2 == 0]
    nech = [x for x in s if x%2!= 0]
    
    if len(set(s)) == len(s):
        if len(chet) < len(nech):
            if sum(chet) > sum(nech):
                cnt+=1
print(cnt)
'''
#6453 Поляков
'''
cnt = 0
for s in open('9_6453.txt'):
    s = sorted([int(x) for x in s.split()])
    if s.count(s[0]) == 1:
        if len(set(s)) < len(s):
            if s[0] + s[-1]< (s[1]+s[2]+s[3]+s[4])/2:
                cnt+=1
print(cnt)
'''
#6725 Поляков
'''
cnt = 0

for s in open('9_6725.txt'):
    s = sorted([int(x) for x in s.split()])
    #s2 = [x for x in s if s.count(x) == 2]
    if len(s) - len(set(s)) == 1:
        if (s[0] + s[-1])**2 < s[1]**2 + s[2]**2 + s[3]**2:
            cnt+=1
print(cnt)
'''
#6722
'''
num = 0
for s in open('9_6722.txt'):
    num+=1
    s = sorted([int(x) for x in s.split()])
    s1 = [x for x in s if s.count(x) == 1]
    s2 = [x for x in s if s.count(x) == 2]
    if len(s1) == 4 and len(s2) == 2:
        if s2[0] > sum(s1)/len(s1):
            print(num)
            break
'''
#6818
'''
for s in open('9_6818.txt'):
    s = sorted([int(x) for x in s.split()])
    s1 = [x for x in s if s.count(x) == 1]
    s2 = [x for x in s if s.count(x) == 2]
    if len(s2) == 4 and len(s1) == 3:
        if max(s) in s1:
            print(s1, s2)
            print(sum(s))
            break
'''
#6723
'''
cnt = 0
for s in open('9_6723.txt'):
    s = sorted([int(x) for x in s.split()])
    s1 = [x for x in s if s.count(x) == 1]
    s2 = [x for x in s if s.count(x) == 3]
    if len(s2) == 3 and len(s1) == 4:
        if sum(s1)/len(s1)  <= s2[0]:
            cnt+=1
print(cnt)
'''
#7416
'''
summ = 0
for s in open('9_7416.txt'):
    s = sorted([int(x) for x in s.split()])
    if len(set(s)) == 2:
        if (s[0]+s[-1]) == (s[1]+s[-2]):
            if (s[0]+s[-1]+s[1]+s[-2]) < (s[2]+s[3]+s[4]):
                summ = sum(s)
print(summ)                
'''
#7465
'''
cnt = 0
for s in open('9_7465.txt'):
    s = sorted([int(x) for x in s.split()])
    if s[-1] < sum(s[:-1]):
        if len(s) - len(set(s)) == 1:
            cnt+=1
print(cnt)
'''
#7518
cnt = 0
for s in open('9_7518.txt'):
    s = sorted([int(x) for x in s.split()])
    s3 = [x for x in s if s.count(x) == 3]
    s1 = [x for x in s if s.count(x) == 1]
    if len(s3) == 3 and len(s1) == 3:
        if (3*s3[0])**2 > sum(s1)**2:
            cnt+=1
print(cnt)












