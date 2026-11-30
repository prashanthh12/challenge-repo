class Sol: 
    def fibNo(self,n:int)->int:
        if n==0 or n==1:
            return n
        return self.fibNo(n-1)+self.fibNo(n-2)
sl=Sol()
no=8
print("Fibonacci Numbers:",sl.fibNo(no))