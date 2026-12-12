class Sol
{
    public int maj(int[]nums)
    {
        int ans=0;
        int frq=0;
        for(int num:nums)
        {
            if(frq==0)
            {
                ans=num;
            }
            if(ans==num)
            {
                frq++;
            }
            else{
                frq--;
            }
        }
        return ans;
    }
}
class Majority
{
    public static void main(String[] args)
    {
        Sol sl=new Sol();

        int arr[]={2,2,3,1,2,3,2};
        System.out.println("Majority element:"+sl.maj(arr));
        
    }
} 