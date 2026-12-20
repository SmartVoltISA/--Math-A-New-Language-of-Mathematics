"""Ω-030: causal-memory recovery, contradiction detection, and abstention.

The estimator receives event IDs and causal edges only; no timestamps.
Synthetic graph topology is generated from local predecessor links and
cross-node message dependencies. Missing payloads are never fabricated.
"""
from collections import defaultdict, deque
import numpy as np

def topo(nodes, edges):
    adj=defaultdict(list); indeg={x:0 for x in nodes}
    for a,b in edges:
        if a in indeg and b in indeg:
            adj[a].append(b); indeg[b]+=1
    q=deque(x for x,d in indeg.items() if d==0); order=[]
    while q:
        x=q.popleft(); order.append(x)
        for y in adj[x]:
            indeg[y]-=1
            if indeg[y]==0: q.append(y)
    return len(order)==len(nodes), order

def graph(seed, n=4, each=100):
    rng=np.random.default_rng(seed)
    nodes={f"{i}:{j}" for i in range(n) for j in range(each)}
    edges=set()
    for i in range(n):
        for j in range(1,each):
            edges.add((f"{i}:{j-1}",f"{i}:{j}"))
    # Cross-node dependencies point forward in the constructed event order.
    rank={f"{i}:{j}":i*each+j for i in range(n) for j in range(each)}
    for i in range(n):
        for j in range(each):
            if rng.random()<.75:
                k=min(j+int(rng.integers(1,8)),each-1)
                a,b=f"{i}:{j}",f"{(i+1)%n}:{k}"
                if rank[a]<rank[b]: edges.add((a,b))
    return nodes,edges

def trial(seed, mode):
    nodes,edges=graph(seed)
    if mode=="partial_history":
        # A contiguous node-2 record block is missing. Only boundary anchors
        # remain; interior payloads/order are deliberately not reconstructed.
        observed=nodes-{f"2:{j}" for j in range(35,65)}
        kept={(a,b) for a,b in edges if a in observed and b in observed}
        ok,_=topo(observed,kept)
        left,right="2:34","2:65"
        bracketed=left in observed and right in observed
        return {"consistent":ok,"missing_records":30,
                "gap_bracketed":bracketed,"missing_payloads_recovered":0,
                "abstained_on_payload_recovery":True}
    if mode=="contradiction":
        bad=set(edges); bad.add(("1:41","1:40"))
        ok,_=topo(nodes,bad)
        return {"consistent":ok,"cycle_detected":not ok,
                "abstained_on_global_order":not ok}
    if mode=="insufficient":
        kept={(a,b) for a,b in edges if a.split(":")[0]==b.split(":")[0]}
        # Remove internal local links over a gap; no cross-node dependencies.
        kept={e for e in kept if not (e[0].startswith("3:") and 30<=int(e[0].split(":")[1])<70)}
        adj=defaultdict(set)
        for a,b in kept: adj[a].add(b); adj[b].add(a)
        seen=set(); comps=0
        for x in nodes:
            if x not in seen:
                comps+=1; stack=[x]; seen.add(x)
                while stack:
                    z=stack.pop()
                    for y in adj[z]:
                        if y not in seen: seen.add(y); stack.append(y)
        ok,_=topo(nodes,kept)
        return {"consistent":ok,"components":comps,
                "abstained_on_unique_global_order":comps>1}
    raise ValueError(mode)

def main():
    for mode in ("partial_history","contradiction","insufficient"):
        rs=[trial(3001+i,mode) for i in range(50)]
        print(mode, "runs=50",
              "consistent=",sum(r["consistent"] for r in rs),
              "cycle_detected=",sum(r.get("cycle_detected",False) for r in rs),
              "gap_bracketed=",sum(r.get("gap_bracketed",False) for r in rs),
              "payloads_recovered=",sum(r.get("missing_payloads_recovered",0) for r in rs),
              "abstentions=",sum(r.get("abstained_on_payload_recovery",
                    r.get("abstained_on_global_order",
                    r.get("abstained_on_unique_global_order",False))) for r in rs),
              "mean_components=",round(np.mean([r.get("components",0) for r in rs]),2))

if __name__=="__main__":
    main()
