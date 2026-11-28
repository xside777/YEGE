def f(a,b):
    if a<b:
        return 0
    if a==b:
        return 1
    a2=str(a**2)
    stra=str(a)
    s=sum(map(int,stra.split()))
    return f(a-int(a2[0]),b)+f(a-s,b)
print(f(32,1))
