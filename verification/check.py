from itertools import combinations, product

P=(
    (7,5,2,8,1,3,4,6),
    (4,8,0,3,6,7,5,2),
    (8,7,1,0,4,5,6,3),
    (7,2,5,0,4,6,8,1),
    (8,0,1,5,2,6,7,3),
    (2,1,4,0,7,3,8,6),
    (5,0,1,4,8,3,7,2),
    (1,4,2,0,5,6,8,3),
    (0,7,5,2,6,4,3,1),
)

def partitions(U):
    if not U:
        yield ()
        return
    a,*R=U
    for b,c in combinations(R,2):
        t=(a,b,c)
        for M in partitions(tuple(i for i in R if i not in t)):
            yield (t,)+M

U=tuple(range(9))
for a,row in enumerate(P):
    assert sorted(row)==[b for b in U if b!=a]
rk=[{a:i for i,a in enumerate(row)} for row in P]
def best(i,T):
    return min(rk[i][j] for j in T if j!=i)
def blocks(T,M):
    return all(best(i,T)<best(i,next(t for t in M if i in t)) for i in T)

parts=list(partitions(U))
assert len(set(parts)) == len(parts) == 280
cand={t:{i for i,M in enumerate(parts) if blocks(t,M)}
      for t in combinations(U,3)}
assert len(set.union(*cand.values())) == 280
uncovered=set(range(280))
cover=[]
while uncovered:
    t=max(cand,key=lambda t:len(cand[t]&uncovered))
    k=len(cand[t]&uncovered)
    assert k
    cover.append((t,k))
    uncovered-=cand[t]
print('All 280 partitions are blocked; greedy cover and newly covered counts:')
print(cover)
assert [''.join(map(str,t))+':'+str(k) for t,k in cover] == (
    '147:76 078:39 238:27 048:18 178:16 145:15 '
    '047:14 017:13 478:11 256:8 012:6 015:6 '
    '158:5 058:4 237:4 018:3 128:3 146:3 '
    '458:3 024:2 045:1 248:1 258:1 278:1').split()

# Separate lower-bound replay: top-choice assignments for six agents.
U=tuple(range(6))
masks=[{i:t for t in M for i in t} for M in partitions(U)]
checked=0
for f in product(*(tuple(x for x in U if x!=i) for i in U)):
    assert any(
        sum(f[i] in M[i] for i in U)>=4
        or any(all(f[j] in M[i] for j in M[i]) for i in U)
        for M in masks), f
    checked+=1
assert checked==15625
print('All 15,625 six-agent top-choice profiles admit four first-choice agents or a completely first-choice triple.')
