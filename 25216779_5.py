for n in range(1000):
    k=n
    s=''
    while n>0:
        s=str(n%2)+s
        n//=2
    if k%2==0:
        s='10'+s+'0'
    else:
        s='1'+s+'11'
    print(k,int(s,2))
