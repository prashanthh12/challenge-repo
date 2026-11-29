class Sol:
    def addDig(slef,num:int)->int: 
        if num==0: 
            return 0
        return 1+(num-1)%9
sl=Sol()
no=38
print(sl.addDig(no))