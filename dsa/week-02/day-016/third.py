class Sol: 
    def third(self,nums:list[int])->int: 
        first=None
        second=None
        third=None
        for num in nums: 
            if num==first or num==second or num==third: 
                continue
            elif first is None or num>first: 
                third=second
                second=first
                first=num
            elif second is None or num>second: 
                third=second
                second=num
            elif third is None or num>third: 
                third=num
        return first if third is None else third
sol=Sol()
no=[2,5,7,1,8,4]
print("Third Max:",sol.third(no))