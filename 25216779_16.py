from functools import *
@lru_cache
def f(n):
    if n==1:
        return 1
    if n>1:
        return n*f(n-1)
for i in range(2029):
    f(i)
print((f(2028)+7*f(2027))/f(2026))
