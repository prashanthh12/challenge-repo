class Sol:
    def third(self,nums:int)->int:
        first=None
        second=None
        third=None
        for num in nums: 
            if first is None and num==first or second is None and num==second or third is None and num==third: 
                continue
            elif first is None or num>first:
                third=second
                second=first
                first=num
            elif