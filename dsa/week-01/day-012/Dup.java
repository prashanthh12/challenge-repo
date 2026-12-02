import java.util.HashSet;
class Sol
{
    public boolean isDup(int [] arr)
    {
        HashSet<Integer>set =new HashSet<>();
        for(int i=0;i<arr.length;i++)
        {
            if(set.contains(arr[i]))
            {
                return true;
            }
            set.add(arr[i]);
        }
        return false;
    }
}
class Dup
{
    public static void main(String[] args)
    {
        Sol s=new Sol();
        int [] no={1,5,7,3,5,9};
        System.out.println("Contains Duplicate:"+s.isDup(no));
    }
}