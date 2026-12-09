class Sol: 
    def single(slef,nums:list[int])->int: 
        result=0
        for num in nums: 
            result=result^num
        return result
sol=Sol()
no=[2,1,5,2,5]
print(sol.single(no))