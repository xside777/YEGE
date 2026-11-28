from functools import lru_cache
r=[]
@lru_cache
def f(n):
    if n>=2024:
        return 1
    else:
        return f(n+2)+f(n+4)
for i in range(1,2025):
    r.append(f(i))
ur=list(dict.fromkeys(r))
print(len(ur))
    
    
