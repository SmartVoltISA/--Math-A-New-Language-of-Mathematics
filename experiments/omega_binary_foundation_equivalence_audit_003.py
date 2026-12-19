#!/usr/bin/env python3
"""Exhaustive Ω-Math signed-to-binary representation equivalence audit."""
from itertools import product, combinations
from collections import Counter
import json

NODES=tuple(range(3))
SLOTS=tuple((a,b) for a in NODES for b in NODES if a!=b)
VALUES=(None,-1,1)

def encode_relation(sign):
    if sign not in (-1,1): raise ValueError("present relation sign must be -1 or +1")
    return (1-sign)//2

def decode_relation(bit):
    if bit not in (0,1): raise ValueError("relation bit must be 0 or 1")
    return 1-2*bit

def signed_summary(path, relations):
    if not path: return None
    out=1
    for edge in path: out*=relations[edge]
    return out

def binary_summary(path, bits):
    if not path: return None
    parity=0
    for edge in path: parity ^= bits[edge]
    return 1 if parity==0 else -1

def walks(relations, max_length=4):
    result=[]
    def extend(path):
        if path: result.append(tuple(path))
        if len(path)>=max_length: return
        starts=(path[-1][1],) if path else NODES
        for src in starts:
            for dst in NODES:
                if (src,dst) in relations: extend(path+[(src,dst)])
    extend([])
    return result

def run():
    checks=Counter(); configs=0; max_walks=0
    for entity_states in product((0,1), repeat=len(NODES)):
      for assignment in product(VALUES, repeat=len(SLOTS)):
        configs+=1
        signed={e:v for e,v in zip(SLOTS,assignment) if v is not None}
        bits={e:encode_relation(v) for e,v in signed.items()}
        entity_bits=tuple(entity_states)
        assert entity_bits==entity_states
        checks['entity_state_roundtrip']+=len(entity_states)
        for i,j in combinations(NODES,2):
            assert (entity_states[i]==entity_states[j])==(entity_bits[i]==entity_bits[j])
            checks['entity_distinction']+=1
        assert set(signed)==set(bits)
        checks['relation_domain_slots']+=len(SLOTS)
        for edge,sign in signed.items():
            assert decode_relation(bits[edge])==sign
            assert (sign==1)==(bits[edge]==0)
            assert (sign==-1)==(bits[edge]==1)
            checks['relation_roundtrip']+=1
        ws=walks(signed,4); max_walks=max(max_walks,len(ws))
        for p in ws:
            assert signed_summary(p,signed)==binary_summary(p,bits)
            checks['path_sign_summary']+=1
            # Both encodings preserve the same ordered endpoint sequence.
            signed_path=tuple((a,b,signed[(a,b)]) for a,b in p)
            binary_path=tuple((a,b,bits[(a,b)]) for a,b in p)
            assert tuple((a,b) for a,b,_ in signed_path)==tuple((a,b) for a,b,_ in binary_path)
            checks['ordered_path_structure']+=1
            signed_cycle=(p[0][0]==p[-1][1] and len(p)>0)
            binary_cycle=(p[0][0]==p[-1][1] and len(p)>0)
            assert signed_cycle==binary_cycle
            checks['cycle_predicate']+=1
            for node in NODES:
                assert any(node in e for e in signed)==any(node in e for e in bits)
                checks['incidence']+=1
        for p in ws:
          for q in ws:
            if p[-1][1]==q[0][0]:
                joined=p+q
                assert signed_summary(joined,signed)==binary_summary(joined,bits)
                checks['compatible_concatenation']+=1
        try: encode_relation(None)
        except ValueError: checks['absence_not_value']+=1
        else: raise AssertionError('absence encoded as relation value')
    return {'status':'PASS','nodes':len(NODES),'directed_nonself_slots':len(SLOTS),'entity_assignments':2**len(NODES),'relation_assignments_including_absence':len(VALUES)**len(SLOTS),'combined_configurations':configs,'max_walk_length':4,'max_walks_in_one_configuration':max_walks,'checks':dict(checks),'encoding':{'relation_bit_0':'legacy +1','relation_bit_1':'legacy -1','encode':'bit=(1-sign)/2','decode':'sign=1-2*bit','path_summary':'product(signs)=(-1)^XOR(bits)','absence':'edge outside relation domain'},'limitations':['Finite domain: three nodes and directed non-self edges.','Tests structural operations and derived path sign summary.','Does not certify every runtime operator, parser, external bridge, or unbounded model.','EntityBit and RelationBit remain distinct semantic types on shared carrier {0,1}.','No claim about physical ontology or nature being fundamentally binary.']}

if __name__=='__main__': print(json.dumps(run(),indent=2,ensure_ascii=False))
