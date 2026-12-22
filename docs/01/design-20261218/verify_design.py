"""Static research-data verification only. No product execution."""
import json, itertools, collections
from pathlib import Path
root=Path(__file__).parent
def read(name):return json.loads((root/(name+'.json')).read_text())
g,l,f,c,s,e,a=map(read,('state-flow','layouts','feature-trace','control','storage','events','design-audit'))
states=g['states']; edges={(x,k,y) for x,v in states.items() for k,y in v.items()}
errors=[]
def check(ok,label):
    if not ok:errors.append(label)
def walk(start,edges):
    seen={start};queue=collections.deque([start]); graph=collections.defaultdict(set)
    for x,_,y in edges: graph[x].add(y)
    while queue:
        for n in graph[queue.popleft()]-seen:
            seen.add(n);queue.append(n)
    return seen
check(not {x for _,_,x in edges}-states.keys(),'unknown targets')
check(walk('BOOT',edges)==states.keys(),'reachability')
check(not set(states)-walk('TITLE',{(y,k,x) for x,k,y in edges})-{'EXIT_APP'},'return path')
check(set(g['stateFamily'])==set(states) and set(g['stateFamily'].values())=={x['id'] for x in l['screens']},'family mapping')
check(len(g['stateUI'])==len(states) and {x['state'] for x in g['stateUI']}==states.keys(),'stateUI')
check({(r['state'],event['event'],event['to']) for r in g['stateUI'] for event in r['availableEvents']}==edges,'stateUI edge mapping')
for r in a['routeResults']:
    p=r['route'].split()
    check(len(p)%2==1 and all(tuple(p[i:i+3]) in edges for i in range(0,len(p)-2,2)), 'route '+r['id'])
num_regions=0
intentional_overlay=0
for scr in l['screens']:
    ref=scr['reference']; rects=ref['regions'];num_regions+=len(rects)
    for x in rects:
        check(x['x']>=0 and x['y']>=0 and x['w']>0 and x['h']>0 and x['x']+x['w']<=ref['width'] and x['y']+x['h']<=ref['height'],'bounds '+scr['id']+'/'+x['id'])
        check(x['kind']!='button' or x['h']>=48, 'button '+scr['id']+'/'+x['id'])
    for x,y in itertools.combinations(rects,2):
        # Frozen previous screen is the explicitly specified noninteractive underlay.
        if scr['id'] in {'pause','gameover','error','exit','confirm'} and {x['id'],y['id']}&{'frozen'} and 'footer' not in {x['id'],y['id']}:
            under,over=(x,y) if x['id']=='frozen' else (y,x)
            check(under['kind']=='art' and under['x']<=over['x'] and under['y']<=over['y'] and under['x']+under['w']>=over['x']+over['w'] and under['y']+under['h']>=over['y']+over['h'],'underlay containment '+scr['id'])
            intentional_overlay+=1
            continue
        check(min(x['x']+x['w'],y['x']+y['w'])<=max(x['x'],y['x']) or min(x['y']+x['h'],y['y']+y['h'])<=max(x['y'],y['y']),'overlap '+scr['id']+'/'+x['id']+'/'+y['id'])
for ctx,actions in c['defaults'].items():
    codes=[x for a in actions.values() for x in a]
    check(len(codes)==len(set(codes)),'default action duplicate '+ctx)
check(len(s['assetIDs'])==len(set(s['assetIDs'])),'asset duplicate')
check(len({x['key'] for x in s['keys']})==len(s['keys']),'storage keys duplicate')
check(len({x['id'] for x in f['rows']})==93,'feature IDs')
check(all(st in states for x in f['rows'] for st in x['states']),'feature states')
def lum(hex):
    rgb=[int(hex[i:i+2],16)/255 for i in (1,3,5)]
    return sum(v*k for v,k in zip([(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in rgb],[.2126,.7152,.0722]))
for pair in a['contrast']:
    p=l['art']['palette'];x,y=sorted(lum(p.get(c,c)) for c in (pair['foreground'],pair['background']))
    check((y+.05)/(x+.05)>=pair['min'],'contrast '+str(pair))
check(len(e['characterEventMap'])==60 and len(e['tutorials'])==14,'character/tutorial event map')
report={'states':len(states),'edges':len(edges),'routes':len(a['routeResults']),'screens':len(l['screens']),'regions':num_regions,'intentionalOverlayPairs':intentional_overlay,'contrast':len(a['contrast']),'actions':sum(map(len,c['defaults'].values())),'records':len(s['keys']),'assets':len(s['assetIDs']),'features':len(f['rows']),'events':len(e['events']),'errors':errors,'scope':'static research data only; no game/UI/Windows validation'}
print(json.dumps(report,ensure_ascii=False,indent=2))
raise SystemExit(bool(errors))
