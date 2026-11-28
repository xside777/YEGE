for n in range(1,200):
    k=n
    s=''
    while n>0:
        s=str(n%4)+s
        n//=4
    if s[-3:]=='123':
        print(k,s)
