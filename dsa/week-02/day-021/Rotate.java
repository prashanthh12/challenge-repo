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
    public static void main(String [] args)
    {
        Sol sl=new Sol();
        int[] no={5,6,7,8,9};
        int n=2;
        System.out.println("Rotated Array:"+Arrays.toString(sl.rotate(no,n)));

    }
}