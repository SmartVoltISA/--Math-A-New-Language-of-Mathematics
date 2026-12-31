# Ω-MULTISCALE v1.1 — reproducibility core
import numpy as np
rng=np.random.default_rng(20270109)
S,R,K=4,4,16; N=S*R*K
xy=np.zeros((N,2)); sid=np.zeros(N,int); rid=np.zeros(N,int); q=0
for s in range(S):
 for r in range(R):
  for j in range(K):
   t=2*np.pi*j/K
   xy[q]=[(s%2)*10+(r%2)*3+.45*np.cos(t),(s//2)*10+(r//2)*3+.45*np.sin(t)]+rng.normal(0,.12,2)
   sid[q]=s; rid[q]=s*R+r; q+=1
def pairs(pred,n,seed):
 pool=[(a,b) for a in range(N) for b in range(a+1,N) if pred(a,b)]
 ids=np.random.default_rng(seed).choice(len(pool),n,replace=False)
 return np.array([pool[i] for i in ids])
L=pairs(lambda a,b:rid[a]==rid[b] and np.linalg.norm(xy[a]-xy[b])<1.2,1200,1)
Rpos=pairs(lambda a,b:sid[a]==sid[b] and rid[a]!=rid[b],1200,2)
G=pairs(lambda a,b:sid[a]!=sid[b],1200,3)
Ln=pairs(lambda a,b:rid[a]!=rid[b] and sid[a]==sid[b],1200,21)
Rn=pairs(lambda a,b:sid[a]!=sid[b],1200,22)
Gn=pairs(lambda a,b:sid[a]==sid[b] and rid[a]!=rid[b],1200,23)
rc=np.array([xy[rid==i].mean(0) for i in range(S*R)])
def op(p):
 out=[]
 for a,b in p:
  dl=np.linalg.norm(xy[a]-xy[b]); dr=np.linalg.norm(rc[rid[a]]-rc[rid[b]])
  sr=float(rid[a]==rid[b]); ss=float(sid[a]==sid[b])
  out.append([np.exp(-(dl/1.2)**2)*sr,np.exp(-(dr/3.5)**2)*(1-sr)*ss,1-ss])
 return np.array(out)
for name,pos,neg,k in [('LOCAL',L,Ln,0),('REGIONAL',Rpos,Rn,1),('GLOBAL',G,Gn,2)]:
 ps=op(pos)[:,k]; ns=op(neg)[:,k]; threshold=(np.median(ps)+np.median(ns))/2
 print(name,'threshold',threshold,'recall',np.mean(ps>=threshold),'FPR',np.mean(ns>=threshold))
