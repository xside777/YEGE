for n in range(1,1000):
    k=n
    s=''
    while n>0:
        s=str(n%2)+s
        n//=2
    sm=sum(map(int,s.split()))
    if sm%2==0:
        s+='0'
        s='10'+s[2:]
    else:
        s+='1'
        s='11'+s[2:]
    print(k,int(s,2))
