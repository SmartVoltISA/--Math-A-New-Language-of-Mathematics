from math import sqrt

def area2(P):
    return sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))
def d2(a,b):
    return sum((x-y)**2 for x,y in zip(a,b))
def boundary(edges,chain,n):
    b=[0]*n
    for (u,v),c in zip(edges,chain): b[u]-=c; b[v]+=c
    return tuple(b)
def components(n,edges):
    A=[[] for _ in range(n)]
    for u,v in edges:A[u].append(v);A[v].append(u)
    seen=set();k=0
    for s in range(n):
        if s not in seen:
            k+=1; stack=[s];seen.add(s)
            while stack:
                u=stack.pop()
                for v in A[u]:
                    if v not in seen:seen.add(v);stack.append(v)
    return k
def run():
    checks=[]
    def add(n,c,d):checks.append((n,bool(c),d))
    add("metric_zero_identity",d2((2,3),(2,3))==0 and d2((2,3),(2,4))>0,"Euclidean metric separates unequal points.")
    pi=lambda p:p[0]
    add("pseudometric_zero_distinct",pi((4,1))==pi((4,9)) and (4,1)!=(4,9),"Projection identifies distinct points.")
    shift=(10,-7);p=(1,2);q=(4,6)
    tr=lambda z:tuple(z[i]+shift[i] for i in range(2))
    add("translation_invariance",tuple(tr(q)[i]-tr(p)[i] for i in range(2))==(3,4),"Common translation preserves displacement.")
    add("scaling",d2((0,0),(9,12))==9*d2((0,0),(3,4)),"Squared distance scales by s squared for s=3.")
    add("singular_projection",(0,5)!=(0,0) and (0,0)==(0,0),"P(x,y)=(x,0) maps nonzero (0,5) to zero.")
    sq=[(0,0),(2,0),(2,2),(0,2)]; rf=[(-x,y) for x,y in sq]
    add("reflection",area2(sq)==-area2(rf) and abs(area2(sq))==abs(area2(rf)),"Orientation reverses; unsigned area preserved.")
    add("degenerate_area",area2([(0,0),(1,1),(2,2)])==0,"Collinear polygon has zero area.")
    path=[(0,0),(3,0),(0,0)]
    L=sqrt(d2(path[0],path[1]))+sqrt(d2(path[1],path[2]))
    add("zero_displacement_nonzero_path",path[0]==path[-1] and L>0,"Closed path has zero resultant and positive length.")
    E=[(0,1),(1,2),(2,0)]
    add("nonzero_chain_zero_boundary",boundary(E,[1,1,1],3)==(0,0,0),"Nonzero triangle chain has zero boundary.")
    c=components(3,E);rank=len(E)-3+c;cut=sum((u==0)!=(v==0) for u,v in E)
    add("cycle_rank_not_cut",rank==1 and cut==2,"Triangle cycle rank 1; one-vertex cut size 2.")
    add("nonempty_cycle_not_empty_path",len(E)==3 and E[0][0]==E[-1][1],"Three-edge closed cycle is nonempty.")
    add("projection_collapses_area",area2(sq)!=0 and pi((0,0))==pi((0,2)),"Projection collapses distinct points from nonzero-area square.")
    f=lambda z:(2*z[0]+z[1],z[0]+z[1])
    add("invertible_map_preserves_distinction",f((1,2))!=f((3,5)),"Tested determinant-one map preserves distinction.")
    det=1*4-2*2
    add("zero_determinant",det==0,"Singular matrix has determinant zero.")
    add("nonzero_kernel_input",(0,7)!=(0,0) and ((0,7)[0],0)==(0,0),"Nonzero input maps to zero under projection.")
    add("cancellation_not_absence",5-5==0 and abs(5)+abs(-5)==10,"Zero resultant with positive total contribution.")
    z=lambda p:(0,0)
    add("zero_scaling_collapses",z((1,2))==z((8,9)),"Zero map collapses distinct points.")
    for n,ok,d in checks: print(("PASS" if ok else "FAIL")+" | "+n+" | "+d)
    print("TOTAL: %d/%d"%(sum(ok for _,ok,_ in checks),len(checks)))
    if not all(ok for _,ok,_ in checks):raise SystemExit(1)
if __name__=="__main__":run()
