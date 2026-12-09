class Sol: 
    def two(self,nums:list[int],target:int)->list[int]: 
        seen={}
        for i in range(len(nums)): 
            comp=target-nums[i]
            if comp in seen: 
                return [seen[comp],i]
            seen[nums[i]]=i
        return[]
sl=Sol()
no=[1,2,9,7,3]
target=9
print("REsult:",sl.two(no,target))