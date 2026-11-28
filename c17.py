f=open('17.txt')
s=[int(num) for num in f]
a=max([num for num in s if len(str(abs(num)))==3])**3
r=[]
for num1,num2 in zip(s,s[1:]):
    if ((sum(map(int,str(abs(num1)).split()))%5==0)+(sum(map(int,str(abs(num2)).split()))%5==0)==1)and(abs(num1**2-num2**2)>=a):
        r.append(num1+num2)
print(len(r),max(r))
