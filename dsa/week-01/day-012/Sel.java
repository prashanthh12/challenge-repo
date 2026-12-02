import java.util.Arrays;
class Sol
{
    public int [] selSort(int[] arr)
    {
        int n=arr.length;
        for(int i=0;i<n-1;i++)
        {
            int min=i;
            for(int j=i+1;j<n;j++)
            {
                if(arr[j]<arr[min])
                {
                    min=j;
                }
            }
            int temp=arr[i];
            arr[i]=arr[min];
            arr[min]=temp;
        }
        return arr;
    }
}
class Sel
{
    public static void main(String[] args)
    {
        Sol s=new Sol();
        int arr[]={3,6,7,1,2,5};
        int ans[]=s.selSort(arr);
        System.out.println("Sorted Array:"+Arrays.toString(ans));
    }
}