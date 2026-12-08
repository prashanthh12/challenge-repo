import java.util.Arrays;
class Sol
{
    public int maxprofit(int[] prices)
    {
        int minprice=prices[0];
        int maxprofit=0;
        for(int i=1;i<prices.length;i++)
        {
            if(prices[i]<minprice)
            {
                minprice=prices[i];
            }
            int profit=prices[i]-minprice;
            if(profit>maxprofit)
            {
                maxprofit=profit;
            }

        }
        return maxprofit;
    }
}
class Stock
{
    public static void main(String[] args)
    {
        Sol sl=new Sol();
        int stck[]={8,1,4,6,3};
        System.out.println("Max profit:"+sl.maxprofit(stck));
    }
}