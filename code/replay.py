"""Finite examples only. Run without -O: python replay.py. Requires numpy and scipy."""
import math, itertools, json, collections
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
from scipy.special import xlogy
from scipy.integrate import quad
if not __debug__: raise RuntimeError('Enable Python assertions')
seed=281739;rng=np.random.default_rng(seed);errors=[]
def const(m):return (xlogy(1+m,1+m)+xlogy(1-m,1-m))/(2*math.log(2))
for i in range(102):
 n=2+i%4;k=1+i%5
 P1=rng.dirichlet(np.ones(n),size=2);K=rng.dirichlet(np.ones(k),size=n)
 if i==100:P1=np.eye(2);K=np.array([[.75,.25],[.25,.75]]);n=k=2
 if i==101:P1=np.eye(2);K=np.ones((2,1));n=2;k=1
 Q=P1@K;p=P1.mean(0);q=Q.mean(0);m=(P1[0]-P1[1])/(2*p);v=(Q[0]-Q[1])/(2*q)
 def loss(u):return .5*(p@np.abs(m-u)-q@np.abs(v-u))
 knots=np.unique(np.r_[-1.,m,v,1.]);peak=max(map(loss,knots));brier=(p@(m*m)-q@(v*v))/4;mi=p@const(m)-q@const(v)
 barea=sum((loss(a)+loss(b))*(b-a)/4 for a,b in zip(knots,knots[1:]));weighted=quad(lambda t:loss(t)/((1-t*t)*math.log(2)),-1,1,points=knots[1:-1],epsabs=1e-10,limit=150)[0]
 cost=np.r_[np.zeros(n*k),1];Aeq=np.column_stack((np.kron(np.eye(k),np.ones(n)),np.zeros(k)));ub=[];rhs=[]
 for row in (0,1):
  for subset in itertools.product([0.,1.],repeat=n):
   ub.append(np.r_[-np.outer(Q[row],subset).ravel(),-1]);rhs.append(-P1[row]@subset)
 sol=linprog(cost,A_ub=ub,b_ub=rhs,A_eq=Aeq,b_eq=np.ones(k),bounds=(0,None),method='highs');assert sol.success
 errors.append([abs(peak-sol.fun),abs(brier-barea),abs(mi-weighted)])
 assert peak**2-1e-8<=brier<=peak*(1-peak)+1e-8 and const(min(1,2*math.sqrt(max(0,brier))))<=mi+1e-8 and mi<=1-const(1-2*max(0,peak))+1e-8
print('102 binary experiments',np.max(errors,axis=0));assert np.max(errors)<1e-7
# Independently evaluate (J) and the seven-address designs.
cyc=[{i,(i+1)%7,(i+3)%7} for i in range(7)];all3=list(itertools.combinations(range(7),3));t=Fr(1,14)
def evaluate(sets,weights,i,j):
 r=0
 for C in sets:
  if (i in C)==(j in C):continue
  y=(1+sum(weights[g] for g in C))/3;r+=t/(18*y*(1-y))
 return r/len(sets)
for pair in itertools.combinations(range(7),2):
 weights=[t if x in pair else (1-2*t)/5 for x in range(7)]
 assert evaluate(cyc,weights,*pair)==evaluate(all3,weights,*pair)==Fr(100,10989)
weights=[t if x in [0,1,3] else Fr(11,56) for x in range(7)]
assert evaluate(cyc,weights,0,1)==Fr(16,1763) and evaluate(all3,weights,0,1)==Fr(560464,61484625)
# Table 5 and calibration sensitivity in C.6.
from math import sqrt,exp,log,ceil
z=.6/sqrt(3)*11/15;eta=((sqrt(1.6)-sqrt((1+.6*11/30)/2))**2-.2)/sqrt(3)
def logs(e,early=False):
 a=.6/sqrt(3)-2*e+11/15-1 if early else (2*(sqrt(1.6)-sqrt(.2+sqrt(3)*e))**2-1)/sqrt(3)
 return [sum(n*abs(max(a,z*med/6)-z*j/6)for j,n in enumerate(cnt))/60 for med,cnt in [(2,[5,6,9,6,3,0,1]),(1,[4,12,0,8,6,0,0])]]
assert np.allclose(logs(0,True)+logs(0),[.02258081,.02806153,.05699633,.05501907],rtol=0,atol=5.1e-9)
assert abs(logs(eta)[0]-logs(eta)[1])<1e-12 and logs(.02)[0]<logs(.02)[1]
assert ceil(4*log(20)/logs(0)[1]**2)==3959 and ceil(81*log(20)/2)==122
print('calibration',eta,logs(.02),'sample bounds',ceil(8*log(20)/(logs(0)[0]-logs(0)[1])**2))
# Three-letter flag protocols. Compare Brier gain, guessing bias and risk from raw word probabilities.
words=list(itertools.product(range(3),repeat=3));perms=list(itertools.permutations(range(3)))
def law(w,r):return sum(Fr(math.prod(a[j]for j in w),3**(len(w)+1)) for a in perms if sum(a[x]>a[y] for x in range(3)for y in range(x+1,3))%2==r)
def prob(w,r,ind):
 a=law(w,r);p=law(w[:2],r)*law(w[2:],r);q=law(w[:1],r)*law(w[1:],r);t=Fr(1,27)
 return (a+p+q+t)/4 if ind else (a+3*t)/4
for ind in [False,True]:
 vals=[[prob(w,r,ind) for w in words]for r in (0,1)];assert all(sum(ls)==1 for ls in vals)
 gain=sum((a-b)**2/(8*(a+b)) for a,b in zip(*vals) if a+b);bias=sum(abs(a-b)/2 for a,b in zip(*vals));assert gain==[Fr(1,864),Fr(11,9360)][ind] and bias==Fr(1,18)

print('Finite checks passed.')
