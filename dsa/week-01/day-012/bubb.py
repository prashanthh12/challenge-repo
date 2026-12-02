class Sol:
    def bubb(self,arr:list[int])->list[int]:
        for i in range(len(arr)):
            for j in range(0,len(arr)-i-1):
                if arr[j]>arr[j+1]:
                    temp=arr[j]
                    arr[j]=arr[j+1]
                    arr[j+1]=temp
        return arr
sl=Sol()
no=[4,6,1,3,8,2]
print(sl.bubb(no))