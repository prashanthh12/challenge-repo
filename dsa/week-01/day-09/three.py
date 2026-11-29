class Sol:
    def ThreeDiv(self,num:int)->bool:
        count=0
        for i in range(1,num+1):
            if num%i==0:
                count+=1
        return count==3
sl=Sol()
no=15
print(sl.ThreeDiv(no))
