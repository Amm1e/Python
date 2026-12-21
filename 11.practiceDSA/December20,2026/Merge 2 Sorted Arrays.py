#Leet code 88


a1 = [1,2,3,0,0,0]
sa1= 3
a2=[4,5,6]
sa2=3
m = sa1-1
n= sa2-1
idx= len(a1)-1

while n>=0:
    if a1[m] >= a2[n]:
        a1[idx] = a[m]
        m-=1
        idx-=1
    else:
        a1[idx] = a2[n]
        n-=1
        idx-=1
print(a1)

