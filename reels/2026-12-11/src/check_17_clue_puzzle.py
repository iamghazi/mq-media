P = """.......1.
4........
.2.......
....5.4.7
..8...3..
..1.9....
3..4..2..
.5.1.....
...8.6..."""
g=[[0 if c=='.' else int(c) for c in r] for r in P.split()]
print('clues',sum(1 for r in g for v in r if v))
sols=[]
def ok(g,r,c,v):
    if v in g[r]: return False
    if any(g[i][c]==v for i in range(9)): return False
    br,bc=r//3*3,c//3*3
    return all(g[br+i][bc+j]!=v for i in range(3) for j in range(3))
def solve(g):
    best=None
    for r in range(9):
        for c in range(9):
            if not g[r][c]:
                cand=[v for v in range(1,10) if ok(g,r,c,v)]
                if best is None or len(cand)<len(best[2]): best=(r,c,cand)
    if best is None: sols.append([row[:] for row in g]); return len(sols)>=2
    r,c,cand=best
    for v in cand:
        g[r][c]=v
        if solve(g): return True
        g[r][c]=0
    return False
solve(g); print('solutions found (max 2):',len(sols))
for r in sols[0]: print(''.join(map(str,r)))
s=sols[0]
print(all(sum(r)==45 for r in s), all(sum(s[i][c] for i in range(9))==45 for c in range(9)))
