import os,sys
sys.setrecursionlimit(10000)

def matching_size(adj,verts):
    # Hopcroft-Karp on bipartition given by color dict
    color={}
    for s in verts:
        if s in color: continue
        color[s]=0; stack=[s]
        while stack:
            u=stack.pop()
            m=adj[u]
            while m:
                b=m&-m; v=b.bit_length()-1; m^=b
                if v not in color:
                    color[v]=color[u]^1; stack.append(v)
                elif color[v]==color[u]:
                    return -1
    left=[v for v in verts if color[v]==0]
    # order left by degree descending: fewer augmentations in practice
    left.sort(key=lambda u:-adj[u].bit_count())
    pair_u={}; pair_v={}
    size=0
    # Kuhn augmenting paths are plenty for n<=40
    def kuhn(u,seen):
        m=adj[u]
        while m:
            b=m&-m; v=b.bit_length()-1; m^=b
            if v in seen: continue
            seen.add(v)
            if v not in pair_v or kuhn(pair_v[v],seen):
                pair_v[v]=u; pair_u[u]=v; return True
        return False
    for u in left:
        if kuhn(u,set()): size+=1
    return size

def solve_graph(n,adj):
    full=(1<<n)-1
    # components over non-isolated vertices
    remaining=0
    for v in range(n):
        if adj[v]: remaining|=1<<v
    total=0
    memo={}
    def cover(S):
        # exact min vertex cover of induced subgraph on S (bitmask)
        # reductions first
        add=0
        while True:
            # drop isolated
            iso=0; leaf=-1; leaf_nb=-1; deg={}
            m=S
            while m:
                b=m&-m; v=b.bit_length()-1; m^=b
                d=(adj[v]&S).bit_count(); deg[v]=d
                if d==0: iso|=b
                elif d==1 and leaf<0:
                    leaf=v; leaf_nb=((adj[v]&S).bit_length()-1)
            if iso:
                S&=~iso; continue
            if leaf>=0:
                # some optimum contains the leaf's neighbour
                add+=1; S&=~(1<<leaf_nb); continue
            break
        if S==0: return add
        if S in memo: return add+memo[S]
        # split components
        comp_total=0; rest=S; parts=[]
        while rest:
            b=rest&-rest; stack=[b.bit_length()-1]; comp=0; rest&=~b
            while stack:
                u=stack.pop(); comp|=1<<u
                nb=adj[u]&rest
                while nb:
                    bb=nb&-nb; rest&=~bb; stack.append(bb.bit_length()-1); nb^=bb
            parts.append(comp)
        if len(parts)>1:
            comp_total=sum(cover(p) for p in parts)
            memo[S]=comp_total
            return add+comp_total
        verts=[]
        m=S
        while m:
            b=m&-m; verts.append(b.bit_length()-1); m^=b
        # bipartite? matching = cover
        ms=matching_size(adj,verts)
        if ms>=0:
            memo[S]=ms; return add+ms
        # min cover = |S| - max independent set = |S| - max clique of complement.
        # Tomita MCQ branch-and-bound with greedy colouring bounds.
        comp={v:(S&~(1<<v)&~adj[v]) for v in verts}
        best=[0]
        def colour_sort(cands):
            order=[]; colours=[]
            uncoloured=list(cands); colour=0
            while uncoloured:
                colour+=1
                avail=list(uncoloured)
                while avail:
                    v=avail.pop()
                    order.append(v); colours.append(colour)
                    uncoloured.remove(v)
                    avail=[u for u in avail if not (comp[v]>>u)&1]
            return order,colours
        def expand(size,cands):
            order,colours=colour_sort(cands)
            for i in range(len(order)-1,-1,-1):
                if size+colours[i]<=best[0]:
                    return
                v=order[i]
                new=[u for u in order[:i] if (comp[v]>>u)&1]
                if new:
                    expand(size+1,new)
                elif size+1>best[0]:
                    best[0]=size+1
        # seed lower bound with a greedy independent set (low degree first)
        greedy=0; blocked=0
        for v in sorted(verts,key=lambda x:(adj[x]&S).bit_count()):
            if not (blocked>>v)&1:
                greedy+=1; blocked|=adj[v]|(1<<v)
        best[0]=greedy
        expand(0,verts)
        r=len(verts)-best[0]
        memo[S]=r
        return add+r
    return cover(remaining)

def main():
    inp=os.listdir('/input')[0]
    data=open('/input/'+inp,'rb').read().split()
    it=iter(data)
    t=int(next(it))
    out=[]
    for _ in range(t):
        n=int(next(it)); m=int(next(it))
        adj=[0]*n
        for _ in range(m):
            u=int(next(it)); v=int(next(it))
            adj[u]|=1<<v; adj[v]|=1<<u
        out.append(str(solve_graph(n,adj)))
    os.makedirs('/output',exist_ok=True)
    name=inp[:-3] if inp.endswith('.in') else inp
    open('/output/'+name+'.out','w').write('\n'.join(out)+'\n')

if __name__=='__main__':
    main()
