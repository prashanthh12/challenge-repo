import java.util.Arrays;
class Sol
{
    public int[] rotate(int[] nums,int k)
    {
        int n=nums.length;
        k=k%n;
        reverse(nums,0,n-1);
        reverse(nums,0,k-1);
        reverse(nums,k,n-1);
        return nums;
    }
    public int[] reverse(int[] nums,int left,int right)
    {
        while(left<right)
        {
            int temp=nums[left];
            nums[left]=nums[right];
            nums[right]=temp;
            left++;
            right--;
        }
        return nums;
    }
}
class Rotate
{
    public static void main(String[] args)
    {
        Sol s=new Sol();
        int [] num={1,2,3,4,5,6,7};
        int k=3;
        System.out.println("Result:"+Arrays.toString(s.rotate(num,k)));

    }
}