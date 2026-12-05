import java.util.Arrays;
class Sol
{
    public int[] merge(int[]nums1,int m,int[]num2,int n)
    {
        int i=m-1;
        int j=n-1;
        int k=m+n-1;
        while(j>=0)
        {
            if(i>=0&&nums1[i]>num2[j])
            {
                nums1[k]=nums1[i];
                i--;
            }
            else
            {
                nums1[k]=num2[j];
                j--;
            }
            k--;
        }
        return nums1;
    }
}
class MergeSort
{
    public static void main(String[] args)
    {
        Sol s=new Sol();
        int[]n1={1,2,3,0,0,0};
        int[]n2={2,5,6};
        int m1=3;
        int m2=3;
        System.out.println("Result="+Arrays.toString(s.merge(n1,m1,n2,m2)));
    }
}