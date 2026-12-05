class Sol: 
    def merge(self,nums1:int[list],m:int,nums2:int[list],n:int)->int[list]: 
        i=m-1
        j=n-1
        k=m+n-1
        while j>=0: 
            if i>=0 and nums1[i]>nums2[j]: 
                nums1[k]=nums1[i]
                i-=1
            else:
                nums1[k]=nums2[j]
                j-=1
            k-=1
        return nums1
s=Sol()
num1=[1,2,3,0,0,0]
num2=[2,5,6]
m=3
n=3
print(s.merge(num1,m,num2,n))