import java.util.Arrays;
class Sol{
    public int[] move(int [] nums)
    {
        int j=0;
        for(int i=0;i<nums.length;i++)
        {

            if(nums[i]!=0)
            {
                int temp=nums[i];
                nums[i]=nums[j];
                nums[j]=temp;
                j++;
            }

        }
        return nums;
    }
}
class Move
{
    public static void main(String[] args)
    {
        Sol s=new Sol();
        int[] num={0,1,0,3,12};
        int r[]=s.move(num);
        System.out.println("Result:"+Arrays.toString(r));
    }
}