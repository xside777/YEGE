
def f(a,b):
    if a>b:
        return 0
    if a==b:
        return 1
    s=str(a)
    if s.count('1')>=1:
        s.replace('1','3')
        return f(int(s),b)+f(a+1,b)
    else:
        return f(a+1,b)
print(f(13,35)*f(35,72))
        
