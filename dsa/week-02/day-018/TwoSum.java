import java.util.HashMap;
import java.util.Arrays;
class Sol
{
    public int[] sum(int[] nums,int target)
    {
        HashMap<Integer,Integer>map=new HashMap<>();
        for(int i=0;i<nums.length;i++)
        {
            int comp=target-nums[i];
            if(map.containsKey(comp))
            {
                return new int[]{map.get(comp),i};
            }
            map.put(nums[i],i);
        }
        return new int[]{};

    }
}
class TwoSum
{
    public static void main(String[] args)
    {
        Sol sl=new Sol();
        int [] num={1,2,9,7,6};
        int target=9;
        System.out.println("Result:"+Arrays.toString(sl.sum(num,target)));
    }
}