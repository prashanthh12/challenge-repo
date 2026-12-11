class Sol: 
    def second(self,nums:list[int])->int: 
        first=None
        second=None
        for num in nums: 
            if num==first or num==second:
                continue
            elif first is None or num>first:
                second=first
                first=num
            elif second is None or num>second:
                second=num
        return first if second is None else second
sol=Sol()
no=[4,6,2,3]
print("Second Max:",sol.second(no))