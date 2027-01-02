#!/usr/bin/env python3
"""Separate and combined block-language prototype decisions at the same cone cap."""
import importlib,sys
R=importlib.import_module('block-prototype-reach')
rows=[tuple(map(int,l.split())) for l in open(sys.argv[1])]
data=list(R.DATA);Q={r[4:6] for r in rows};sets=[]
for label,inds in [('safe',(0,1)),('plus1122',(0,1,2)),
                   ('plus1111213',(0,1,3)),('plus1112113',(0,1,4)),
                   ('plus1122_and_1111213',(0,1,2,3)),('all',(0,1,2,3,4))]:
    R.DATA=[data[i] for i in inds];R.transitions.cache_clear()
    I=R.incoming(9,'literal');L,_=R.close(9,[(0,0)],'literal');U,_=R.close(9,[(0,0),*I],'literal')
    assert not ((Q&U.keys())-L.keys())
    active={x[0] for x in rows if x[4:6] in L}
    sets.append(active)
    print(label,'L/U/I',len(L),len(U),len(I),'yes/no',len(Q&L.keys()),len(Q-U.keys()),
          'active',len(active))
union=set.union(*sets[1:4])
print('safe',len(sets[0]),'union of single extensions',len(union),'all',len(sets[-1]),
      'combined-only',len(sets[-1]-union))
print('new individual',*[len(x-sets[0]) for x in sets[1:4]])
