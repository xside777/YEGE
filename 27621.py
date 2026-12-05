f=open('9_27621.ods')
l=[list(map(int,nums.split())) for nums in f]
count=0
for nums in l:
    count+=1
    nums1=[num for num in nums in nums.count(num)==1]
    if len(nums1)==6:
        nums.sort
        a=nums[4]-nums[0]
        b=nums[1]+nums[2]+nums[3]
        if a==b:
            print(count)
            break
