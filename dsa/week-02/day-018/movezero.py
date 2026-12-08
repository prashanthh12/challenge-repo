class Sol: 
    def move(self,nums:list[int])->int :
        j=0
        for i in range(len(nums)): 
            if nums[i]!=0: 
                nums[i],nums[j]=nums[j],nums[i]
                j+=1
        return nums 
sol=Sol()
no=[0,1,0,3,12]
print("result:",sol.move(no))