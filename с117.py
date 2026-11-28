f=open('17 (1).txt')
s=[int(num) for num in f]
a=min([num for num in s if num>0 and num%35==0])
r=[]
for num1,num2 in zip(s,s[1:]):
    if (num1!=num2)and((abs(num1-num2)%a==0)):
        r.append(num1+num2)
print(len(r),max(r))
