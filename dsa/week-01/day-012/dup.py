class Sol:
    def isDup(self,num:list[int])->bool:
        return len(num)!=len(set(num))
sl=Sol()
no=[4,6,1,3,8,2,4]
print(sl.isDup(no))