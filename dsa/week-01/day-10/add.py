class Sol: 
    def addDig(self,num:int)->int: 
        if num==0: 
            return 0
        return 1+(num-1)%9
sl=Sol()
no=38
print(sl.addDig(no))