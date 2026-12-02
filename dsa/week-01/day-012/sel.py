class Sol:
    def sel(self,arr:list[int])->list[int]:
        for i in range(len(arr)):
            min=i
            for j in range(i+1,len(arr)):
                if arr[j]<arr[min]:
                    min=j
            temp=arr[i]
            arr[i]=arr[min]
            arr[min]=temp
        return arr
sl=Sol()
no=[4,6,1,3,8,2]
print(sl.sel(no))