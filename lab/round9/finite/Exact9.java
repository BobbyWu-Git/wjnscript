/* Independent exhaustive optimizer over all public event words. Java 17.
   Count feasible ordered dispatch plans with a sliding prefix convolution.
   Does not use the greedy solution in the recurrence. */
import java.math.BigInteger;
public final class Exact9 {
    static final int INF=100000;
    final int n,d;
    final long[][] ways;
    final int[][] cost;
    final int[] born,tail;
    final long[] traces,gap,old,now,best,warning,lo,hi,max,example;
    final long start=System.nanoTime();
    static final long BLOCK=1000000000000000000L;
    Exact9(int k,int delay){
        n=k;d=delay;
        if(k<1||k>14||delay<0||delay>5)throw new IllegalArgumentException();
        ways=new long[n+1][2*n+1];cost=new int[n+1][2*n+1];
        born=new int[2*n+1];tail=new int[n+1];ways[0][0]=1;
        traces=new long[n+1];gap=new long[n+1];old=new long[n+1];now=new long[n+1];
        best=new long[n+1];warning=new long[n+1];lo=new long[n+1];hi=new long[n+1];
        max=new long[n+1];example=new long[n+1];
    }
    void visit(int t,int total,int low,int done2,int done7,int w,int groups2,int groups7,long word){
        int h=t+1;
        long[] from=ways[t],to=ways[h];int[] a=cost[t],b=cost[h];
        // B[j] is the best way of serving j in total, before imposing this tick's deadlines.
        // The cost is nondecreasing on the feasible prefix interval, so the leftmost
        // of the previous seven endpoints minimizes the price of a new group.
        long window=0;
        for(int j=low;j<=total+2;j++){
            long v=(j<=total?from[j]:0)+window;
            to[j]=v;
            window+=v;
            if(j-low>=7)window-=to[j-7];
            int m=j<=total?a[j]:INF;
            b[j]=j==low?m:Math.min(m,1+b[Math.max(low,j-7)]);
            if(j>low && b[j]<b[j-1])throw new AssertionError();
        }
        born[total+1]=born[total+2]=t;
        for(int count=0;count<=2;count++){
            int end=total+count;tail[h]=end;
            int floor=t>=d?Math.max(low,tail[h-d]):low;
            for(int urgent=0;urgent<=1;urgent++){
                int min=urgent==1?end:floor;
                int x=done2,y=done7,p=groups2,q=groups7;
                while(x<end&&(urgent==1||x<min||end-x>=2)){x=Math.min(x+2,end);p++;}
                while(y<end&&(urgent==1||y<min||end-y>=7)){y=Math.min(y+7,end);q++;}
                int pfinal=p+(x<end?1:0),qfinal=q+(y<end?1:0),opt=b[end];
                if(qfinal!=opt||pfinal<opt||to[end]<1)throw new AssertionError("gap at "+word);
                long key=word*6+2*count+urgent;
                traces[h]++;old[h]+=pfinal;now[h]+=qfinal;best[h]+=opt;warning[h]+=w+urgent;
                if(pfinal>opt)gap[h]++;
                if(pfinal-opt>max[h]){max[h]=pfinal-opt;example[h]=key;}
                lo[h]+=to[end];while(lo[h]>=BLOCK){lo[h]-=BLOCK;hi[h]++;}
                if(h<n)visit(h,end,min,x,y,w+urgent,p,q,key);
            }
        }
    }
    void run(){
        visit(0,0,0,0,0,0,0,0,0);
        for(int h=1;h<=n;h++){
            BigInteger plans=BigInteger.valueOf(hi[h]).multiply(BigInteger.valueOf(BLOCK)).add(BigInteger.valueOf(lo[h]));
            System.out.printf("%d,%d,%d,%s,%d,%d,%d,%d,%d,%d,%d%n",h,d,traces[h],plans,warning[h],old[h],gap[h],now[h],best[h],max[h],example[h]);
        }
        System.err.printf("d=%d horizon=%d %.3fs%n",d,n,(System.nanoTime()-start)/1e9);
    }
    public static void main(String[] args){
        int n=Integer.parseInt(args[0]);
        java.util.concurrent.ExecutorService pool=java.util.concurrent.Executors.newFixedThreadPool(3);
        for(int i=5;i>=0;i--){
            final int d=i;pool.execute(()->new Exact9(n,d).run());
        }
        pool.shutdown();
    }
}
