#!/usr/bin/env python3
"""Audit completeness of the first/second-rise job ledger, not search truth.
Optional --archive or --extracted-tables rebuilds the 39 first jobs from
Paper 206's previously pinned bound tables; it does not certify the tables.
"""
import argparse,contextlib,hashlib,io,json,re,runpy,sys
from pathlib import Path
from types import SimpleNamespace
from collections import Counter
ROOT=Path(__file__).resolve().parent

def sha(data):return hashlib.sha256(data).hexdigest()
def read(name):return (ROOT/name).read_text()
def parse_jobs(s):
    rows=s.splitlines();F,G,q,H,J=map(int,rows[0].split());assert len(rows)==1+3*J
    jobs=[]
    for i in range(J):
        l=rows[1+3*i];v=tuple(map(int,l.split()));assert len(v)==10
        fs=tuple(map(int,rows[2+3*i].split()));dl=tuple(map(int,rows[3+3*i].split()));assert len(fs)==len(dl)==H+1
        jobs.append((v,fs,dl))
    return F,G,q,H,jobs

def serialize(F,G,q,H,jobs):
    return f'{F} {G} {q} {H} {len(jobs)}\n'+''.join(' '.join(map(str,v))+'\n' for j in jobs for v in j)

def rebuild(archive,extracted):
    census=runpy.run_path(str(ROOT/'cycle-pair-census.py'))
    if extracted:
        prev=runpy.run_path(str(ROOT/'cycle-chain-certificate.py'))
        def load_tables(_):
            expected={'T_V_tables.json':'01f9a0c8ce02fbe549da1a94d31218d30b7430a16a794fbfe5410e47cfb85d4f','T_V_cycle_only_rows.json':'8674c0a4fee49c47e5b95c62796b7fce88c383a03c6ee294d332a443ba82cbec'}
            manifest={name.lstrip('./'):digest for digest,name in (l.split(maxsplit=1) for l in (Path(extracted)/'SHA256SUMS').read_text().splitlines() if l.strip())}
            parsed=[]
            for f,digest in expected.items():
                b=(Path(extracted)/f).read_bytes();assert sha(b)==digest==manifest['chain/'+f];parsed.append(json.loads(b))
            universal={(int(r),int(n)):v['B'] for r,tab in parsed[0].items() for n,v in tab.items()}
            cycle={(int(r),int(n)):v for r,tab in parsed[1]['rows'].items() for n,v in tab.items()}
            assert len(universal)==500 and len(cycle)==8
            rows=dict(universal)
            for k,v in cycle.items():rows[k]=min(rows.get(k,v),v)
            return universal,rows
        prev['load']=load_tables
        # Only the load function is substituted; the pinned extracted files
        # are checked above. No archive manifest or listed hits are re-run.
        census['jobs_from_archive'].__globals__['runpy']=SimpleNamespace(run_path=lambda _:prev)
    out=io.StringIO()
    with contextlib.redirect_stdout(out),contextlib.redirect_stderr(sys.stderr):
        census['jobs_from_archive'](archive or 'extracted','all')
    return out.getvalue()

def verify_batch(batch):
    t=batch['output'];assert sha(t.encode())==batch['output_sha256']
    rows=t.splitlines();items=[];prev=(0,0,0);i=0
    while i<len(rows) and rows[i].startswith('job '):
        q=re.fullmatch(r'job (\d+) (\d+) (\d+) size (\d+)',rows[i]);assert q
        c=re.fullmatch(r'cumulative (\d+) nodes (\d+) direct (\d+) pruned 0 survivors 0 unresolved',rows[i+1]);assert c
        counts=tuple(map(int,c.groups()));assert all(x>=y for x,y in zip(counts,prev));prev=counts
        items.append(tuple(map(int,q.groups())));i+=2
    assert items
    if batch['complete']:
        c=re.fullmatch(r'COMPLETE (\d+) nodes (\d+) direct (\d+) pruned 0 survivors 0 unresolved',rows[i]);assert c and tuple(map(int,c.groups()))==prev
        assert not any('PARTIAL' in r or 'SURVIVOR' in r for r in rows)
    else:assert i==len(rows) # completed prefix only: never credit next job
    return items,prev

def main():
    p=argparse.ArgumentParser();p.add_argument('--archive');p.add_argument('--extracted-tables');args=p.parse_args()
    alltext=read('cycle-sixfold-q43-all.in');remaining=read('cycle-prefix-remaining.in')
    assert sha(alltext.encode())=='e8ce2667f4a3930b0dffe4184cb498526434702257339a763596153e964df332'
    assert sha(remaining.encode())=='5e99314af3d728c266b8fd1a7fa433a663631b9d0319e32a0df53de8dbeed070'
    if args.archive or args.extracted_tables:
        assert rebuild(args.archive,args.extracted_tables)==alltext
        print('39 first jobs regenerated from hash-checked tables')
    F,G,q,H,jobs=parse_jobs(alltext);assert len(jobs)==39
    selected=[j for j in jobs if not ((j[0][0] and j[0][1]==4) or (not j[0][0] and j[0][1]>=9))]
    assert serialize(F,G,q,H,selected)==remaining
    part=[j for j in jobs if j not in selected];assert sha(serialize(F,G,q,H,part).encode())=='17d3af91e25fa2b47d1e1a86bce35892333eb22eeeb56303c297973a3c5b64d0'
    # Exact first progression coverage, excluding the 4 branches delegated to second splits.
    splits={(0,1,1),(0,3,3),(1,2,1),(1,3,1)}
    first={v[:3]:v[7]+1 for v,fs,dl in jobs if v[:3] not in splits};assert len(first)==35
    dp=runpy.run_path(str(ROOT/'cycle-prefix-inverse-dp.py'));old=runpy.run_path(str(ROOT/'cycle-pair-sieve.py'))
    second={}
    for v,fs,dl in jobs:
        if v[:3] not in splits:continue
        line=' '.join(map(str,v));new=old['tighten'](F,G,line,fs,dl);assert new
        pairs=list(dp['second_jobs'](F,G,q,H,' '.join(map(str,new)),fs,dl))
        second[v[:3]]={j[0]:j[7]+1 for j in pairs};assert len(second[v[:3]])==len(pairs)
    assert {k:len(v) for k,v in second.items()}=={(0,1,1):4,(0,3,3):50,(1,2,1):53,(1,3,1):52}
    data=json.loads(read('cycle-sixfold-q43-ledger.json'));seenfirst={};seensecond={k:{} for k in second};tot=[0,0,0]
    for batch in data['batches']:
        items,counts=verify_batch(batch);tot=[a+b for a,b in zip(tot,counts)]
        if batch['stage']=='first':
            for o,d,b,n in items:
                key=(o,d,b);assert key not in seenfirst;seenfirst[key]=n
        else:
            key=tuple(batch['first']);seen=seensecond[key]
            for o,e,b,n in items:
                assert o==key[0] and b==1 and e not in seen;seen[e]=n
    assert seenfirst==first
    for k,expected in second.items():assert seensecond[k]==expected,(k,expected.keys()-seensecond[k].keys(),seensecond[k].keys()-expected.keys())
    print('coverage: 39 first pairs =',len(seenfirst),'direct first jobs +',len(splits),'split first pairs; second jobs',sum(map(len,seensecond.values())))
    for k,v in sorted(seensecond.items()):print('first',k,'all second jobs covered',len(v),'e range',min(v),max(v))
    print('credited node/direct/prune totals',tuple(tot),'(across all ledger batches; no unfinished job counted)')
    print('Coverage check only: no independent production enumeration or external-table certification.')

if __name__=='__main__':main()
