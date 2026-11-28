f=open('с9.txt')
s=[list(map(int,nums.split())) for nums in f]
r=[]
for nums in s:
    nums.sort
    nums=nums[1:-1]
    summ=sum(nums)/3
    if summ>=8:
        r.append(summ)
print(len(r))
