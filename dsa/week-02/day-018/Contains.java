import java.util.HashSet;
class Sol
{
    public boolean contain(int[] nums)
    {
        HashSet<Integer> set=new HashSet<>();
        for(int i=0;i<nums.length;i++)
        {
            if(set.contains(nums[i]))
            {
                return true;
            }
            set.add(nums[i]);
        }
        return false;
    }
}
class Contains
{
    public static void main(String[] args)
    {
        Sol sl=new Sol();
        int[]no={1,3,1,5,9};
        System.out.println("Result:"+sl.contain(no));
    }
}