#1
'''
def f(x):
    return (x%a!=0)<=((x%6==0)<=(x%9!=0))
for a in range(1000, 0, -1):
    if all([f(x) for x in range(1,1000)]):
        print(a)
        break
'''
#2
'''
def f(x):
    return ((x%a==0) and (x%24 == 0) and(x%16!=0)) <= (x%a!=0)
for a in range(1, 1000):
    if all([f(x) for x in range(1, 1000)]):
        print(a)
        break
'''
#3
'''
def f(x):
    b = (70<=x<=90)
    return (x%a == 0) or ((b) <= (x%22!=0))
for a in range(1000, 1, -1):
    if all ([f(x) for x in range(1,1000)]):
        print(a)
        break
'''
#4
'''
def f(x):
    return(x%128==0) <= ((x%a!=0) <= (x%80!=0))
for a in range(3000,0,-1):
    if all([f(x) for x in range(1,3000)]):
        print(a)
        break
'''
#5
'''
def f(x):
    return ((x%a== 0)<= ((x%54 == 0) or (x%130 == 0))) and (a>60)
for a in range(1,1000):
    if all([f(x)for x in range(1, 1000)]):
        print(a)
        break
'''
#6 поразрядная конъюнкция
'''
def f (x):
    return ((x&26!=0) or (x&13!=0)) <= ((x&29==0)<=(x&a!=0))
for a in range(1, 500):
    if all([f(x) for x in range(1,500)]):
        print(a)
        break
'''
#7
'''
def f(x):
    return (x&30!=4) or ((x&35==1)<=(x&a==0))
for a in range(500,0,-1):
    if all([f(x) for x in range(1, 500)]):
        print(a)
        break
'''
#8 поразрядная дизъюнкция
'''
def f(x):
    return (not((x|15<=20) and (x|55>60))) or (x|a>=100)
for a in range(0,500):
    if all([f(x) for x in range(0,500)]):
        print(a)
        break
'''
#9
'''
for y in range(1, 10**10):
    if (581_628 - 17*y) % 11 == 0:
        x_max = (581_628 - 17*y)//11
        break
for x in range(1,10**10):
    if (581_628 - 11*x)%17 == 0:
        y_max = (581_628 - 11*x)//17
        break
a = max(3*x_max, y_max) +1
print(a)
'''
#10
'''
for y in range(1, 10**10):
    if (581_625 - 29*y) % 31 == 0:
        x_max = (581_625 - 29*y)//31
        break
    
for x in range(1, 10**10):
    if (581_625 - 31*x)%29 == 0:
        y_max = (581_625 - 31*x) // 29
        break

a = max(5*x_max, 4*y_max) + 1
print(a)
'''
#11
'''
for y in range(1, 10**10):
    if (1_163_249 - 85*y)%73 == 0:
        x_max = (1_163_249 - 85*y)//73
        break
for x in range(1, 10**10):
    if (1_163_249 - 73*x)%85 == 0:
        y_max = (1_163_249 - 73*x)//85 
        break

a = max(7*x_max, 8*y_max) +1
print(a)
'''
#12
'''
#а среднее при x == y (приблизительно)
x = 1224//8
a = x-1
print(a)
'''
#13
'''
x = 15940//10
a = x - 1
print(a)
'''
#14
'''
a_min = 3*212_404 + 124_150 + 1
print(a_min)
'''
#15  
#x_max при y_min = 1
#а среднее тк или
x_max = 212_560//3
a = x_max+1
print(a)






        












