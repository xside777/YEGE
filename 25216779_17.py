f=open('17_31900_31900.txt')
l=[int(x) for x in f]
a=min([x for x in l if x>0 and len(str(x))==3 and x%100==41])
r=[]
for num1,num2 in zip(l,l[1:]):
    if ((num1>0)+(num2>0)==1)and(((num1+num2)%a)==0):
        r.append(num1+num2)
print(len(r),max(r))
