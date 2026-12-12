class Subarray
{
    public static void main(String[] args)
    {
        int arr[]={1,2,3,4,5};
        int max=Integer.MIN_VALUE;
        int cursum=0;
        for(int nums:arr)
        {
                cursum+=nums;
                max=Math.max(cursum,max); 
                if(cursum<0)
                {
                    cursum=0;
                }
        }
        System.out.println("Max:"+max);
            
    }
    
    
}