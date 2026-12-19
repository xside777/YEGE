r=[]
for x in range(2500):
    count=0
    n=8**160+8**90-x
    while n>0:
        if n%8==0:
            count+=1
        n//=8
    if count==72:
        r.append(x)
print(max(r))
            
