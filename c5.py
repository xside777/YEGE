for n in range(1,1000):
    k=n
    s=''
    while n>0:
        s=str(n%2)+s
        n//=2
    if k%2==0:
        for i in s:
            if i=='0':
                s+='0'
    else:
        for z in s:
            if z=='1':
                s='1'+s
    print(k,int(s,2))
