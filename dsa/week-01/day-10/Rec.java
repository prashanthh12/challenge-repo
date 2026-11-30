class Sol
{
    public void rec(int num)
    {
        if(num==0)
        {
            return;
        }
        rec(num-1);
        System.out.println(num);
    }
}
class Rec
{
    public static void main(String[] args)
    {
        Sol sl=new Sol();
        int no=7;
        sl.rec(no);
    }
}