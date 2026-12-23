"""2026-12-23 user-approved title/quick-start removal. Generate current design
views from frozen 2026-12-22 reference data; never change the old evidence.
Usage (repo root): python docs/01/title-revision-20261223/apply_revision.py
Optional: --design, --visual, --out for a verified local mirror.
"""
import argparse, copy, json, shutil, subprocess, sys, tempfile
from pathlib import Path

P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser()
ap.add_argument('--design',type=Path,default=P.parent/'design-20261218')
ap.add_argument('--visual',type=Path,default=P.parent/'qa-20261222'/'visual-fixtures.json')
ap.add_argument('--out',type=Path,default=P)
args=ap.parse_args()
D,V,O=args.design,args.visual,args.out
O.mkdir(parents=True,exist_ok=True)
def read(p): return json.loads(p.read_text())
def write(p,x): p.write_text(json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n')
old_g,old_l,old_a,old_v=(read(D/'state-flow.json'),read(D/'layouts.json'),read(D/'design-audit.json'),read(V))
g,l,a,v=map(copy.deepcopy,(old_g,old_l,old_a,old_v))
assert g['states']['TITLE']['start']=='READY'
assert g['states']['TITLE']['quickStart']=='QUICK_REVIEW'
assert g['states']['ERROR_START']['closeQuick']=='QUICK_REVIEW'
assert g['stateFamily']['QUICK_REVIEW']=='setup'
g['states']['TITLE']['start']='MAIN'
del g['states']['TITLE']['quickStart']
del g['states']['ERROR_START']['closeQuick']
del g['states']['QUICK_REVIEW']
del g['stateFamily']['QUICK_REVIEW']
g['stateUI']=[r for r in g['stateUI'] if r['state']!='QUICK_REVIEW']
for row in g['stateUI']:
    if row['state']=='TITLE':
        row['availableEvents']=[e for e in row['availableEvents'] if e['event']!='quickStart']
        next(e for e in row['availableEvents'] if e['event']=='start')['to']='MAIN'
    if row['state']=='ERROR_START':
        row['availableEvents']=[e for e in row['availableEvents'] if e['event']!='closeQuick']
g['guards']['legacy']='TITLE.start/openMenuは通常のメインメニューへ進む。旧READY/PLAYは単独プレイ。旧直接開始のTITLE.start→READYはユーザー指定で対象外。'
g['guards']['start']=g['guards']['start'].replace('クイックは前回条件確認、','')
def edges(graph): return {(src,k,dst) for src,links in graph['states'].items() for k,dst in links.items()}
before,after=edges(old_g),edges(g)
g['stats'].update(states=len(g['states']),edges=len(after),retainedLegacyEdges=old_g['stats']['retainedLegacyEdges']-1)
g['stats']['legacyException']='TITLE.start→READYのみ変更（TITLE.start→MAIN）'
a['graph']=copy.deepcopy(g['stats'])
title=next(row for row in l['screens'] if row['id']=='title')
assert [r['label'] for r in title['reference']['regions'] if r['kind']=='button']==['ゲーム開始','クイック開始','設定','遊び方','終了']
title['reference']['regions']=[r for r in title['reference']['regions'] if r['id']!='quick']
next(r for r in title['reference']['regions'] if r['id']=='logo')['label']='ぶよぶよ'
for y,r in zip((244,335,426,517),[r for r in title['reference']['regions'] if r['kind']=='button']):
    r['y']=y
a['layout']['boxes']=sum(len(row['reference']['regions']) for row in l['screens'])
r=next(r for r in a['routeResults'] if r['id']=='quick')
r['id']='titleStart'
r['route']='TITLE start MAIN mode MODE_SELECT cpu CPU_SETUP character CHARACTER_PLAYER confirmCpu CPU_SETUP opponent CHARACTER_CPU confirm CPU_SETUP start CPU_READY ready CPU_PLAY settled CPU_GAME_OVER roundResolved CPU_ROUND_RESULT matchResolved CPU_RESULT'
r['pass']=True
r['fail']=[]
next(x for x in v['screens'] if x['id']=='title')['reference']=copy.deepcopy(title['reference'])
v['referenceStateRoutes']=copy.deepcopy(a['routeResults'])

# Independent negative/difference assertions: only the approved removals and
# start redirect change the graph; all other layout/QA screens remain identical.
expected_removed={e for e in before if e[0]=='QUICK_REVIEW' or e[2]=='QUICK_REVIEW'}|{('TITLE','start','READY')}
assert before-after==expected_removed
assert after-before=={('TITLE','start','MAIN')}
assert g['states']['TITLE']['start']=='MAIN'
assert not any(x=='QUICK_REVIEW' or y=='QUICK_REVIEW' or k in ('quickStart','closeQuick') for x,k,y in after)
assert len(g['states'])==len(old_g['states'])-1
assert g['states']['CHARACTER_PLAYER']['previous']=='CHARACTER_PLAYER'
assert g['states']['CPU_RESULT']['retrySame']=='CPU_READY'
assert g['states']['RESULT']['retrySame']=='READY'
assert [r['label'] for r in title['reference']['regions'] if r['kind']=='button']==['ゲーム開始','設定','遊び方','終了']
assert [x for x in l['screens'] if x['id']!='title']==[x for x in old_l['screens'] if x['id']!='title']
assert [x for x in v['screens'] if x['id']!='title']==[x for x in old_v['screens'] if x['id']!='title']
assert len(a['routeResults'])==len(old_a['routeResults'])==29
assert [r for r in a['routeResults'] if r['id']!='titleStart']==[r for r in old_a['routeResults'] if r['id']!='quick']
assert len(l['screens'])==len(old_l['screens'])==30
for name,x in [('state-flow.json',g),('layouts.json',l),('design-audit.json',a),('visual-fixtures.json',v)]:
    write(O/name,x)

# Run the existing 01-D static verifier against the revised views plus unchanged
# control/storage/events/feature trace. No product/runtime tests claimed.
with tempfile.TemporaryDirectory() as temp:
    tmp=Path(temp)
    for n in ('feature-trace.json','control.json','storage.json','events.json','verify_design.py'):
        shutil.copy2(D/n,tmp/n)
    for n in ('state-flow.json','layouts.json','design-audit.json'):
        shutil.copy2(O/n,tmp/n)
    run=subprocess.run([sys.executable,str(tmp/'verify_design.py')],capture_output=True,text=True,check=True)
    static=json.loads(run.stdout)
    assert not static['errors']
report={'revision':'2026-12-23 title removal','base':'2026-12-22 frozen 01-D/01-E data','negative':'quickStart/closeQuick/QUICK_REVIEW/legacy direct start absent; normal TITLE.start→MAIN retained; prior character and retry retained','exactRemovedEdges':sorted(expected_removed),'exactAddedEdges':sorted(after-before),'staticVerifier':static,'productTests':0,'result':'PASS_STATIC_ONLY'}
write(O/'static-recheck.json',report)
print(json.dumps(report,ensure_ascii=False,indent=2))
