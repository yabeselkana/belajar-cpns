"""Independent arithmetic and exhaustive finite-model checks, plus a per-item audit manifest.

This cannot certify the semantics of Indonesian prose, official TKP rankings or psychometric difficulty.
"""
from fractions import Fraction as F
from itertools import permutations,product,combinations
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]

def expected(kind,d):
    if kind=='work_break':return (1-F(d['joint'],d['a'])-F(d['joint'],d['b']))*d['b']*60
    if kind=='profit':return ((1+F(d['markup'],100))*(1-F(d['discount'],100))-1)*100
    if kind=='transfer_ratio':return F(2*d['transfer']*d['b'],d['a']-d['b'])
    if kind=='weighted_mean':return F((d['n']+d['extra'])*d['combined']-d['n']*d['mean'],d['extra'])
    if kind=='round_trip':return 2/(F(1,d['v1'])+F(1,d['v2']))
    if kind=='tank':return d['delay']+F(d['capacity']-d['inflow']*d['delay'],d['inflow']-d['outflow'])
    if kind=='odd_differences':return d['start']+d['terms']*(d['terms']+2)
    if kind=='recurrence':return d['start']*2**d['terms']+2**(d['terms']+1)-d['terms']-2
    if kind=='interleaved':return d['even_start']+(d['term']-1)*d['step']
    if kind=='doubling_differences':return d['start']+2*(2**d['terms']-1)
    if kind=='man_hours':return F(d['workers']*(d['days']-d['elapsed'])*d['hours'],d['new_days']*d['new_hours'])
    if kind=='tickets':return F(d['total']-d['n']*d['child'],d['adult']-d['child'])
    if kind=='dilution':return d['volume']*(1-F(d['after'],d['before']))
    if kind=='linear':return F(d['rhs']*d['divisor']-d['b']+d['d'],d['a']-d['c'])
    if kind=='ages':return F(d['years']*(d['past_ratio']-1)*d['now_ratio'],d['past_ratio']-d['now_ratio'])
    if kind=='walkway':return (d['side']+2*d['width'])**2-d['side']**2
    if kind=='reverse_percentage':return F(d['final'])/((1+F(d['increase'],100))*(1-F(d['discount'],100)))
    if kind=='correction':return d['mean']+F(d['new']-d['old'],d['n'])
    if kind=='sets':return d['a']+d['b']-d['n']+d['neither']
    raise ValueError(kind)

def logic_check(q,kind):
    # Finite Boolean/hypothetical set models validate the stated proof pattern.
    if kind=='logic_chain':
        models=[(p,r,s) for p,r,s in product([False,True],repeat=3) if (not p or r) and (not r or s) and not s]
        assert models and all(not p and not r for p,r,s in models)
        supported=[True,all(p for p,r,s in models),all(not p and r for p,r,s in models),False,any(p for p,r,s in models) and any(not p for p,r,s in models)]
    elif kind=='logic_exclusive':
        models=[(p,r,s) for p,r,s in product([False,True],repeat=3) if p!=r and (not p or s) and not s]
        assert models and all(r and not p for p,r,s in models)
        supported=[True,all(p and not r for p,r,s in models),all(not p and not r for p,r,s in models),all(p and r for p,r,s in models),any(r for p,r,s in models) and any(not r for p,r,s in models)]
    else:
        atoms=list(product([False,True],repeat=3))
        models=[];claims=[]
        for mask in range(1,256):
            universe=[a for i,a in enumerate(atoms) if mask&(1<<i)]
            if kind=='logic_not_subset':
                valid=all(not(a and b) or c for a,b,c in universe) and any(a and not c for a,b,c in universe)
                evaluated=[any(a and not b for a,b,c in universe),all(not a or not b for a,b,c in universe),any(c and not a for a,b,c in universe),all(c or not a for a,b,c in universe),all(not(a and c) or b for a,b,c in universe)]
            elif kind=='logic_disjoint_witness':
                valid=all(not(a and b and c) for a,b,c in universe) and any(a and b for a,b,c in universe)
                evaluated=[any(a and not c for a,b,c in universe),all(not a or not c for a,b,c in universe),not any(b for a,b,c in universe),all(not c or not a for a,b,c in universe),any(a and c for a,b,c in universe)]
            elif kind=='logic_converse':
                valid=all(not(a and b) or c for a,b,c in universe) and any(a and not c for a,b,c in universe)
                evaluated=[all(not c or b for a,b,c in universe),any(a and not b for a,b,c in universe),any(a for a,b,c in universe),all(not(a and not c) or not b for a,b,c in universe),all(not(a and b) or c for a,b,c in universe)]
            else:raise ValueError(kind)
            if valid:claims.append(evaluated)
        assert claims
        supported=[all(row[i] for row in claims) for i in range(5)]
    assert supported==([False,True,True,True,True] if kind=='logic_converse' else [True,False,False,False,False]),(q['id'],supported)
    for option in q['options']:
        claim=option['logical_claim']
        qualifies=not supported[claim] if kind=='logic_converse' else supported[claim]
        assert qualifies==(option['points']==5)
    # Canonical semantic labels are checked independently of their shuffled letter.
    correct=next(o['text'] for o in q['options'] if o['points']==5)
    checks={'logic_chain':'Sistem tidak aktif dan data tidak tersinkron.','logic_exclusive':'Q benar dan P salah.','logic_converse':'Semua yang direvisi pasti terlambat.'}
    if kind in checks:assert correct==checks[kind]
    elif kind=='logic_not_subset':assert correct.startswith('Sebagian ') and ' tidak ' in correct
    else:assert correct.startswith('Ada ') and ' tidak ' in correct

def verify():
    bank=json.loads((ROOT/'backend/resources/content/tryouts_v2.json').read_text(encoding='utf-8'))
    materials=json.loads((ROOT/'backend/resources/content/materials_v2.json').read_text(encoding='utf-8'))
    ids=set();fingerprints=set();audit=[];automated=0
    for q in bank:
        assert q['id'] not in ids;ids.add(q['id'])
        fingerprint=json.dumps([q['prompt'],q.get('figure'),q['options']],sort_keys=True)
        assert fingerprint not in fingerprints;fingerprints.add(fingerprint)
        assert q['content_version']=='reasoning-v2'
        assert len(q['options'])==5
        assert len(set(json.dumps([o['text'],o.get('figure')],sort_keys=True) for o in q['options']))==5
        assert sorted(o['points'] for o in q['options'])==([1,2,3,4,5] if q['subject']=='TKP' else [0,0,0,0,5])
        assert len(q['explanation'].split())>=15,q['id']
        assert all(o['explanation'] and q['references'] for o in q['options'])
        methods=['source-linked editorial review; not independent expert validation']
        case=q.get('verification_case')
        if case:
            kind=case['kind'];d=case['data'];correct=next(o for o in q['options'] if o['points']==5)
            if kind.startswith('logic_'):logic_check(q,kind);methods.append('exhaustive finite Boolean/set models')
            elif kind=='quantitative':
                values=[F(1),F(d['c']),F(d['c']+1)];signs={(x*x>d['c']*x)-(x*x<d['c']*x) for x in values};assert signs=={-1,0,1};assert 'tidak dapat ditentukan' in correct['text'];methods.append('three domain counterexamples')
            elif kind=='schedule':
                A,B,C,D,E=d['names'];valid=[]
                for o in q['options']:
                    order=o['text'].split('–');fits=order.index(C)==order.index(A)+1 and order.index(B)<order.index(D) and order.index(E) not in (0,4) and order.index(D)==4
                    assert fits==(o['points']==5),(q['id'],order)
                methods.append('all displayed schedules checked against every constraint')
            elif kind=='topology':
                models=[x for x in permutations(range(6)) if all(x.index(a)<x.index(b) for a,b in d['edges'])]
                claims=[lambda x:x.index(1)<x.index(3),lambda x:x.index(0)<x.index(1),lambda x:x.index(4)>x.index(3),lambda x:x.index(2)==1,lambda x:x.index(5)<x.index(4)]
                assert [all(f(x) for x in models) for f in claims]==[True,False,False,False,False]
                assert correct['text']=='Tugas 2 selalu sebelum tugas 4.';methods.append('all 720 task permutations')
            elif kind=='selection':
                valid=[set(c) for c in combinations('ABCDE',3) if ('A'in c)!=('B'in c) and not('A'in c and 'C'in c) and ('B'not in c or 'D'in c) and 'C'in c]
                assert valid and set.intersection(*valid)==set('BCD');assert correct['text']=='B dan D wajib terpilih.';methods.append('all three-member selections')
            elif kind=='induction':
                assert correct['text'] in ['Belum dapat dipastikan sebab-akibat; kelompok belum setara dan tidak diacak.','Survei acak berstrata yang juga menjangkau pengguna non-digital.'];methods.append('argument reviewed; no automated proof of natural-language semantics')
            elif kind=='figural':
                j=d['family'];base=d['pack']*90
                targets=[(base+270,4,'arrow',False),(base,2,'arrow',False),(base+270,4,'square',True),(base+270,4,'arrow',True),(base+540,7,'arrow',False)]
                r,n,s,f=targets[j];assert correct['figure']==dict(rotation=r%360,count=n,symbol=s,filled=f)
                methods.append('independent feature target: rotation/count/fill')
            else:
                target=expected(kind,d)
                matches=[o for o in q['options'] if F(o['text'])==target]
                assert len(matches)==1 and matches[0]['points']==5,(q['id'],target)
                methods.append('independent exact rational arithmetic')
            if kind!='induction':automated+=1
        audit.append(dict(id=q['id'],subject=q['subject'],content_version=q['content_version'],methods=methods,source=q['reference_url']))
    for p in range(3):
        assert {s:sum(q['package_index']==p and q['subject']==s for q in bank) for s in ['TWK','TIU','TKP']}==dict(TWK=30,TIU=35,TKP=45)
    for m in materials:
        words=sum(len(s['text'].split()) for s in m['sections'])
        assert words>=350,(m['slug'],words)
        assert len(m['worked_examples'])>=2 and len(m['sections'])>=6
        assert any(r['kind']=='primary_learning' for r in m['references'])
        assert 0<=m['quiz']['answer']<5
    longest=sum(len(next(o['text'] for o in q['options'] if o['points']==5))>max(len(o['text']) for o in q['options'] if o['points']!=5) for q in bank if q['subject']=='TKP')
    assert longest<30, longest
    length_ranks={r:sum(sum(len(o['text'])<len(next(z['text'] for z in q['options'] if z['points']==5)) for o in q['options'])==r for q in bank if q['subject']=='TKP') for r in range(5)}
    assert max(length_ranks.values())<=60, length_ranks
    report=dict(version='reasoning-v2',items=len(bank),materials=len(materials),automated_model_checks=automated,tkp_best_uniquely_longest=longest,tkp_best_length_ranks=length_ranks,
                limitations='Internal source/proof review, not expert, psychometric, original-exam or official TKP-key certification.',items_audit=audit)
    (ROOT/'docs/content-audit-v2.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(f'PASS: {len(bank)} items, {len(materials)} lessons; {automated} exact/finite-model checks; TKP best uniquely longest {longest}/135.')

if __name__=='__main__':verify()
