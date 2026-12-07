class Sol:
    def move(slef,nums:int[list])->int: 
        j=0
        for i in range(len(nums)): 
            if nums[i]!=0:
                nums[i],nums[j]=nums[j],nums[i]
                j+=1
        return nums
sol=Sol()
num=[0,1,0,3,12]
print(sol.move(num))