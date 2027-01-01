def mergers(D,J):
    stack=[(0,0,[(i,0) for i in range(D)])]
    while stack:
        t,r,rows=stack.pop()
        if len({x for x,q in rows if q==J})>1: continue
        if len(set(rows))==1:
            y,q=rows[0]
            yield t,r,q,y
            continue
        assert t < (2*J+1)*(4*J+2)
        for bit in (0,1):
            nxt=[]
            for y,q in rows:
                x=y+bit*3**q
                if x%2 and q==J: break
                nxt.append(((3*x+1)//2,q+1) if x%2 else (x//2,q))
            else:
                stack.append((t+1,r+(bit<<t),nxt))

def direct(D,J):
    # Recompute each lifted start from scratch, without updating affine rows.
    todo=[(0,0)]
    while todo:
        t,r=todo.pop()
        outcomes=set()
        cap=None
        for i in range(D):
            x=r+i+(1<<t)
            q=0
            for _ in range(t):
                if x%2:
                    x=3*x+1
                    q+=1
                x//=2
            if q>J: break
            if q==J:
                if cap is not None and cap!=x: break
                cap=x
            outcomes.add((x,q))
        else:
            if len(outcomes)==1:
                x,q=outcomes.pop()
                yield t,r,q,x-3**q
            else:
                todo.extend([(t+1,r),(t+1,r+(1<<t))])

def inverse(a,H,J):
    # Ordinary reverse steps, pruning at the first violation of strictness.
    todo=[(a,H,J)]
    while todo:
        y,h,j=todo.pop()
        if not j:
            yield y<<h
        elif h>=j:
            todo.append((2*y,h-1,j))
            if y%6==4 and (y-1)//3>a:
                todo.append(((y-1)//3,h-1,j-1))

def check():
    for J,D in enumerate([0,2,3,5,6,7,11,12,23,25,25,26]):
        if not J: continue
        classes=sorted(mergers(D,J))
        assert classes and not list(mergers(D+1,J))
        assert classes==sorted(direct(D,J)) and not list(direct(D+1,J))
        print(J,D,len(classes),classes[0],max(t for t,*_ in classes))

    # D=2, J=3. One minimal class at q=1. Second P-difference is P.
    for a in (1,2,5,74):
        for H in (110,113,117,123):
            counts=[]
            for h in (H,H+18,H+36):
                starts=set(inverse(a,h,3))
                counts.append(sum(x+1 in starts for x in starts))
            assert counts[2]-2*counts[1]+counts[0]==18
            print(a,H,counts)

if __name__=='__main__':
    check()
