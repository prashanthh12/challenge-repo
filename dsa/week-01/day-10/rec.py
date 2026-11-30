class Sol:
    def fun(self,n:int)->int: 
        if n==0: 
            return 0
        return n+self.fun(n-1)
sl=Sol()
no=7
print(sl.fun(no))

 
