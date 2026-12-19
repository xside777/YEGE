f=open('25216779_9.txt')
l=[list(map(int,nums.split())) for nums in f]
count=0
for nums in l:
    n2=[num for num in nums if nums.count(num)==2]
    n1=[num for num in nums if nums.count(num)==1]
    if len(n2)==4 and len(n1)==1:
        n2.sort()
        a=n1[0]
        b=(n2[0]+n2[2])/2
        if a>b:
            count+=1
print(count)
        
