class Sol: 
    def contains(self,nums:list[int])->bool: 
        return len(nums)!=len(set(nums))
sol=Sol()
no=[3,6,1,5,3]
print("Result:",sol.contains(no))