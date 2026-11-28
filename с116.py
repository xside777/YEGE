from functools import *
@lru_cache
def f(n):
    if n==1:
        return 1
    if n>1:
        return 2*n*f(n-1)
for i in range(4029):
    f(i)
print((f(4028)-2*f(4027))//f(4026))
