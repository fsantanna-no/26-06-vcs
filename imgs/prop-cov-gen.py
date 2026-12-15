# Delivery delay quantiles per author class (prop-cov.tsv) from an END data set.
# Usage: python3 propcov.py <dir> <label> [chat] > prop-cov.tsv
import sys, math
d,lab=sys.argv[1],sys.argv[2]; CHAT=len(sys.argv)>3
cls={}
for l in open(d+'/posts.tsv'):
    f=l.split('\t')
    if f[0].isdigit(): cls[f[0]]=f[2]
V={'on':[],'ps':[],'lf':[],'all':[]}
for l in open(d+'/arrivals.tsv'):
    f=l.rstrip('\n').split('\t')
    if not f[0].isdigit() or f[3]=='0': continue
    t=float(f[4]); V['all'].append(t)
    c=cls[f[0]]
    if c in V: V[c].append(t)
for v in V.values(): v.sort()
def q(v,p): return v[min(len(v)-1,max(0,math.ceil(p*len(v))-1))]
cols=['all'] if CHAT else ['on','ps','lf','all']
print(f'# {lab}: delivery delay (h) quantiles'+('' if CHAT else ' per author class and all')+', author rows excluded')
print('# q\t'+'\t'.join(cols))
for i in range(1,1001):
    p=i/1000; print(f'{p:.3f}\t'+'\t'.join(f'{q(V[c],p):.4f}' for c in cols))
import bisect
for c in cols:
    v=V[c]; n=len(v)
    sys.stderr.write(f'{c} n={n} '+' '.join(f'{nm}:{bisect.bisect_right(v,h)/n*100:.1f}%' for nm,h in (('3min',.05),('1h',1),('5h',5),('6h',6),('23h',23),('24h',24),('30h',30)))+f' q50={q(v,.5):.2f}h q90={q(v,.9):.2f}h q99={q(v,.99):.2f}h\n')
