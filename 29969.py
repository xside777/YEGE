def f(a,x,y):
    return (x>a)or(y>a)or(x+2*y<80)
for a in range(5000,0,-1):
    for x in range(5000):
        for y in range(5000):
            if all(f(a,x,y)):
                print(a)
                exit()
