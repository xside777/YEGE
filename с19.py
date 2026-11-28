f=open('с19.txt')
s=[list(map(int,nums.split())) for nums in f]
for nums in s:
    n1=[num for num in nums if nums.count(num)==1]
    if len(n1)==5:
        nums.sort
        a=(nums[0]+nums[-1])*2
        b=nums[1]+nums[2]+nums[3]
        if a>b:
            print(sum(nums))
            exit()
            
        
