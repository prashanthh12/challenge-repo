class Sol:
    def rotate(self,nums:list[int],k:int)->list[int]:
        n=len(nums)
        k=k%n
        def reverse(left,right):
            while left<right: 
                nums[left],nums[right]=nums[right],nums[left]
                left+=1
                right-=1
        reverse(0,n-1)
        reverse(0,k-1)
        reverse(k,n-1)
        return nums
sol=Sol()
num=[5,6,7,8,9]
t=2
print("Rotated Array:",sol.rotate(num,2))


    