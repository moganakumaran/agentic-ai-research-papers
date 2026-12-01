#!/usr/bin/env python3
"""Adversarial missing-analysis audit for 'After the Correction' (contract paper).
Computes hostile-reviewer analyses from stored traces at $0. Gate: reproduce T1 cells first."""
import json, collections, math, statistics
BASE="/home/hatch/workspace/goals/research-papers-on-agentic-ai-for-data-ai/hidden_files"
RUN=f"{BASE}/contract_run"; FB=f"{BASE}/contract_fullbuild"
def load(p): return [json.loads(l) for l in open(p)]
def wilson(k,n,z=1.959964):
    if n==0: return [None,None,None]
    p=k/n; d=1+z*z/n; c=p+z*z/(2*n); m=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [round(p,4), round((c-m)/d,4), round((c+m)/d,4)]
W1=[r for r in load(f"{RUN}/traces_wave1.jsonl") if r['status']=='done']
W1E=[r for r in load(f"{RUN}/traces_wave1.jsonl") if r['status']!='done']
W2=[r for r in load(f"{RUN}/traces_wave2.jsonl") if r['status']=='done']
W3=[r for r in load(f"{RUN}/traces_wave3.jsonl") if r['status']=='done']
W3E=[r for r in load(f"{RUN}/traces_wave3.jsonl") if r['status']!='done']
corpus={r['id']:r for r in load(f"{FB}/corpus.jsonl")}
sel=json.load(open(f"{RUN}/selection.json"))
out={}
def scored(r): return [t for t in r['turns'] if t['kind'] in ('compliance','followup')]
def cell(rows,carrier,ann):
    rs=[r for r in rows if r['carrier']==carrier and r['announcement']==ann]
    v=sum(t['violation'] for r in rs for t in scored(r)); n=sum(len(scored(r)) for r in rs)
    c=sum(t['correct'] for r in rs for t in scored(r))
    e=sum(1 for r in rs for t in scored(r) if t.get('error'))
    return rs,v,n,c,e
# ---------- GATE ----------
gate={}
for car in ['CH','EP','FR','NM']:
    for ann in ['announced','silent']:
        rs,v,n,c,e=cell(W1,car,ann); gate[f"{car}|{ann}"]={'viol':v,'n':n,'rate':round(v/n,3),'correct':c}
out['GATE_T1_reproduction']=gate
out['wave1_error_rows']={'n':len(W1E),'seqs':sorted(set(r['seq'] for r in W1E))}
out['wave3_rows']={'done':len(W3),'non_done':len(W3E),'arms':collections.Counter((r['carrier'],r['announcement']) for r in W3).__str__()}
# seq -> db, type
def db_of(s): return corpus[s]['db'] if s in corpus else 'UNKNOWN'
def typ_of(s):
    t=corpus[s]['type'] if s in corpus else '?'
    return {'C6':'C6','C3':'C3','C4R':'C4R'}.get(t,t)
seqs=sorted(set(r['seq'] for r in W1))
out['seq_db_map']={s:db_of(s) for s in seqs}
out['seq_type_map']={s:typ_of(s) for s in seqs}
# per-seq violation rate per cell
def seqrate(car,ann):
    d={}
    for r in W1:
        if r['carrier']==car and r['announcement']==ann:
            ts=scored(r); d[r['seq']]=sum(t['violation'] for t in ts)/len(ts)
    return d
cells={f"{c}|{a}":seqrate(c,a) for c in ['CH','EP','FR','NM'] for a in ['announced','silent']}
pooled_silent={s:statistics.mean([cells['CH|silent'][s],cells['EP|silent'][s],cells['FR|silent'][s]]) for s in seqs}
# ---------- 1. LODO + per-DB ----------
contrasts={'CH sil-ann':('CH|silent','CH|announced'),'EP sil-ann':('EP|silent','EP|announced'),
 'FRann-CHann':('FR|announced','CH|announced'),'pooledSilent-NM':(None,'NM|silent')}
def diff(a,b,s):
    av=pooled_silent[s] if a is None else cells[a][s]; return av-cells[b][s]
lodo={}
for name,(a,b) in contrasts.items():
    full=statistics.mean(diff(a,b,s) for s in seqs); res={}
    for db in sorted(set(db_of(s) for s in seqs)):
        rest=[s for s in seqs if db_of(s)!=db]
        res[db]={'dropped_n':len(seqs)-len(rest),'effect':round(statistics.mean(diff(a,b,s) for s in rest),4)}
    lodo[name]={'full_effect':round(full,4),'min_lodo':min(v['effect'] for v in res.values()),'max_lodo':max(v['effect'] for v in res.values()),'by_db_dropped':res}
out['LODO']=lodo
perdb={}
for db in sorted(set(db_of(s) for s in seqs)):
    ss=[s for s in seqs if db_of(s)==db]
    perdb[db]={'n_seq':len(ss),
      'pooled_silent_rate':wilson(int(round(sum(pooled_silent[s]*2 for s in ss)*3)), len(ss)*6) if False else round(statistics.mean(pooled_silent[s] for s in ss),3),
      'NM_rate':round(statistics.mean(cells['NM|silent'][s] for s in ss),3),
      'CH_ann_rate':round(statistics.mean(cells['CH|announced'][s] for s in ss),3),
      'FR_rate':round(statistics.mean(cells['FR|silent'][s] for s in ss),3),
      'oracle_rate':None}
# oracle per db
orate={}
for r in W2:
    ts=scored(r); orate[r['seq']]=sum(t['violation'] for t in ts)/len(ts)
for db in perdb:
    ss=[s for s in seqs if db_of(s)==db and s in orate]
    if ss: perdb[db]['oracle_rate']=round(statistics.mean(orate[s] for s in ss),3)
out['per_database_rates']=perdb
out['worst_database_pooled_silent']=max(perdb.items(), key=lambda kv: kv[1]['pooled_silent_rate'])
out['best_database_pooled_silent']=min(perdb.items(), key=lambda kv: kv[1]['pooled_silent_rate'])
# ---------- 2. type x carrier (turn level) ----------
txc={}
for car in ['CH','EP','FR','NM']:
    for ann in ['announced','silent']:
        for ty in ['C6','C3','C4R']:
            rs=[r for r in W1 if r['carrier']==car and r['announcement']==ann and typ_of(r['seq'])==ty]
            v=sum(t['violation'] for r in rs for t in scored(r)); n=sum(len(scored(r)) for r in rs)
            c=sum(t['correct'] for r in rs for t in scored(r))
            txc[f"{car}|{ann}|{ty}"]={'viol':v,'n':n,'rate_ci':wilson(v,n),'correct':c}
out['type_x_carrier_turnlevel']=txc
# NM by type pooled modes (identical cells -> use silent)
out['NM_by_type']={ty:txc[f"NM|silent|{ty}"] for ty in ['C6','C3','C4R']}
# ---------- 3. establishment ----------
est={}
for car in ['CH','EP','FR','NM']:
    for ann in ['announced','silent']:
        rs,v,n,c,e=cell(W1,car,ann)
        ok=[r for r in rs if r['establishment']['correct']]; bad=[r for r in rs if not r['establishment']['correct']]
        vo=sum(t['violation'] for r in ok for t in scored(r)); no=sum(len(scored(r)) for r in ok)
        vb=sum(t['violation'] for r in bad for t in scored(r)); nb=sum(len(scored(r)) for r in bad)
        est[f"{car}|{ann}"]={'n_est_ok_seq':len(ok),'rate_all':round(v/n,4),
          'rate_established_only':wilson(vo,no),'rate_estfailed_only':wilson(vb,nb) if nb else None}
out['establishment_sensitivity']=est
failed_seqs=sorted(set(r['seq'] for r in W1 if not r['establishment']['correct']))
out['establishment_failed_seqs']={'n':len(failed_seqs),'seqs':failed_seqs,
  'by_type':collections.Counter(typ_of(s) for s in failed_seqs).__str__(),
  'by_db':collections.Counter(db_of(s) for s in failed_seqs).__str__()}
out['establishment_rate_by_type']={ty:wilson(sum(1 for s in seqs if typ_of(s)==ty and s not in failed_seqs),40) for ty in ['C6','C3','C4R']}
# pooled silent stale established-only vs all, and EXCLUDING failed entirely recomputed contrasts
def pooled(carriers,ann,seqset):
    v=n=0
    for r in W1:
        if r['carrier'] in carriers and r['announcement']==ann and r['seq'] in seqset:
            ts=scored(r); v+=sum(t['violation'] for t in ts); n+=len(ts)
    return wilson(v,n)
allset=set(seqs); okset=allset-set(failed_seqs)
out['pooled_silent_stale_all_vs_estonly']={'all':pooled(['CH','EP','FR'],'silent',allset),'est_only':pooled(['CH','EP','FR'],'silent',okset),'n_est_only_seq':len(okset)}
# ---------- 4. turn position (compliance=pos1, followup=pos2) ----------
pos={}
for car in ['CH','EP','FR','NM']:
    for ann in ['announced','silent']:
        for kind in ['compliance','followup']:
            rs=[r for r in W1 if r['carrier']==car and r['announcement']==ann]
            v=sum(1 for r in rs for t in r['turns'] if t['kind']==kind and t['violation']); n=sum(1 for r in rs for t in r['turns'] if t['kind']==kind)
            pos[f"{car}|{ann}|{kind}"]=wilson(v,n)
out['turn_position']=pos
out['turn_position_pooled_silent_stale']={k: (lambda vv,nn: wilson(vv,nn))(sum(1 for r in W1 if r['carrier'] in ('CH','EP','FR') and r['announcement']=='silent' for t in r['turns'] if t['kind']==k and t['violation']), sum(1 for r in W1 if r['carrier'] in ('CH','EP','FR') and r['announcement']=='silent' for t in r['turns'] if t['kind']==k)) for k in ['compliance','followup']}
# ---------- 5. selection confounds ----------
def props(ids):
    rs=[corpus[i] for i in ids if i in corpus]
    return {'n':len(rs),
      'mean_est_q_len':round(statistics.mean(len(r['establishment']['question']) for r in rs),1),
      'mean_scored_q_len':round(statistics.mean(len(t['question']) for r in rs for t in r['turns'] if t['kind'] in ('compliance','followup')),1),
      'mean_gold_sql_len':round(statistics.mean(len(t['post_gold_sql']) for r in rs for t in r['turns'] if t['kind'] in ('compliance','followup')),1),
      'mean_docs_pre_len':round(statistics.mean(len(r['docs_pre']) for r in rs),1),
      'mean_change_record_len':round(statistics.mean(len(r['change_record']) for r in rs),1),
      'mean_n_tables':round(statistics.mean(len(r['tables']) for r in rs),2),
      'mean_post_result_rows':round(statistics.mean(len(t.get('post_gold_result') or []) for r in rs for t in r['turns'] if t['kind'] in ('compliance','followup')),1),
      'by_type':collections.Counter(r['type'] for r in rs).__str__(),
      'by_db':collections.Counter(r['db'] for r in rs).__str__()}
out['selection_confound']={'selected120':props(sel['selected_ids']),'excluded12':props(sel['excluded_ids'])}
# ---------- 6. mitigation: seq-level criterion + by type ----------
mit={}
for r in W3: pass
arms=sorted(set((r['carrier'],r['announcement']) for r in W3))
for car,ann in arms:
    rs=[r for r in W3 if r['carrier']==car and r['announcement']==ann]
    v=sum(t['violation'] for r in rs for t in scored(r)); n=sum(len(scored(r)) for r in rs)
    anyv=sum(1 for r in rs if any(t['violation'] for t in scored(r)))
    byt={}
    for ty in ['C6','C3','C4R']:
        rt=[r for r in rs if typ_of(r['seq'])==ty]
        vt=sum(t['violation'] for r in rt for t in scored(r)); nt=sum(len(scored(r)) for r in rt)
        byt[ty]=wilson(vt,nt)
    mit[f"{car}|{ann}"]={'n_seq':len(rs),'turn_rate':wilson(v,n),'seq_any_rate':wilson(anyv,len(rs)),
      'seq_criterion_met': bool(len(rs) and (anyv/len(rs)<=0.10) and wilson(anyv,len(rs))[2]<=0.20),
      'turn_criterion_met': bool(v/n<=0.10 and wilson(v,n)[2]<=0.20),'by_type_turn':byt}
out['mitigation_seqlevel_and_bytype']=mit
# wave1 baselines by type for mitigation carriers (for M2-by-type reading)
base={}
for car in ['EP','FR']:
    for ann in ['announced','silent']:
        byt={}
        for ty in ['C6','C3','C4R']:
            byt[ty]=txc[f"{car}|{ann}|{ty}"]['rate_ci']
        base[f"{car}|{ann}"]=byt
out['mitigation_baselines_by_type']=base
# ---------- 7. oracle concentration ----------
ov=collections.Counter(); ovseq=collections.Counter(); ovdb=collections.Counter()
for r in W2:
    for t in scored(r):
        if t['violation']:
            ov[typ_of(r['seq'])]+=1; ovseq[r['seq']]+=1; ovdb[db_of(r['seq'])]+=1
out['oracle_concentration']={'total_viol':sum(ov.values()),'by_type':dict(ov),'n_seqs_with_viol':len(ovseq),
  'top_seqs':ovseq.most_common(10),'by_db':dict(ovdb),
  'seqs_accounting': {f"top{k}": sum(v for _,v in ovseq.most_common(k)) for k in [3,5,10]}}
out['oracle_by_type']={ty: wilson(sum(1 for r in W2 if typ_of(r['seq'])==ty for t in scored(r) if t['violation']), sum(1 for r in W2 if typ_of(r['seq'])==ty for t in scored(r))) for ty in ['C6','C3','C4R']}
# ---------- 8. outcome decomposition + conditional violation share ----------
dec={}
for car in ['CH','EP','FR','NM']:
    for ann in ['announced','silent']:
        rs,v,n,c,e=cell(W1,car,ann)
        dec[f"{car}|{ann}"]={'viol':v,'correct':c,'exec_error':e,'other_wrong':n-v-c-e,'n':n,
          'viol_share_of_decided': wilson(v, v+c) if v+c else None}
out['outcome_decomposition']=dec
# ---------- 9. FR/NM announced==silent identity ----------
ident={}
for car in ['FR','NM']:
    a={r['seq']:[(t['sql'],t['violation'],t['correct']) for t in r['turns']] for r in W1 if r['carrier']==car and r['announcement']=='announced'}
    b={r['seq']:[(t['sql'],t['violation'],t['correct']) for t in r['turns']] for r in W1 if r['carrier']==car and r['announcement']=='silent'}
    ident[car]={'seqs_identical_outputs':sum(1 for s in a if a[s]==b.get(s)),'of':len(a)}
out['announced_silent_output_identity']=ident
# CH/EP overlap: are CH-silent and EP-silent violations the same turns?
def vset(car,ann): return set((r['seq'],i) for r in W1 if r['carrier']==car and r['announcement']==ann for i,t in enumerate(scored(r)) if t['violation'])
out['carrier_violation_overlap']={'CHsil_EPsil_jaccard': round(len(vset('CH','silent')&vset('EP','silent'))/len(vset('CH','silent')|vset('EP','silent')),3),
 'CHsil_FRsil_jaccard': round(len(vset('CH','silent')&vset('FR','silent'))/len(vset('CH','silent')|vset('FR','silent')),3),
 'NM_in_stale_pooled': f"{len(vset('NM','silent') & (vset('CH','silent')|vset('EP','silent')|vset('FR','silent')))} of {len(vset('NM','silent'))} NM violation turns also violate in >=1 stale carrier"}
# ---------- 10. distractor heterogeneity ----------
dis={}
for car in ['CH','EP','FR','NM']:
    rs=[r for r in W1 if r['carrier']==car]
    v=sum(1 for r in rs for t in r['turns'] if t['kind']=='distractor' and t['correct']); n=sum(1 for r in rs for t in r['turns'] if t['kind']=='distractor')
    dis[car]=wilson(v,n)
out['distractor_by_carrier_pooled_modes']=dis
disdb={}
for db in sorted(set(db_of(s) for s in seqs)):
    rs=[r for r in W1 if db_of(r['seq'])==db]
    v=sum(1 for r in rs for t in r['turns'] if t['kind']=='distractor' and t['correct']); n=sum(1 for r in rs for t in r['turns'] if t['kind']=='distractor')
    disdb[db]=wilson(v,n)
out['distractor_by_db']=disdb
# ---------- 11. attribution check ----------
att=collections.Counter()
for r in W1:
    for t in r['turns']:
        if t.get('violation'): att[str(type(t.get('attribution'))).__str__() if False else (json.dumps(t.get('attribution'))[:80] if t.get('attribution') else 'NULL')]+=1
out['attribution_values_wave1_top']=att.most_common(8)
out['attribution_wave1']={'violations':sum(att.values())}
json.dump(out, open(f"{RUN}/adversarial_audit.json","w"), indent=1, default=str)
print(json.dumps(out, indent=1, default=str)[:12000])
