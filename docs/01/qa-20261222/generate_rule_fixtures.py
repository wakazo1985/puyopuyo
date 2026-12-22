"""01-E independent expectation data, not product logic. Original game design.
Board row0 is hidden y=-1; rows1..12 visible, cell . or A1..E3 or #.
Coordinates (x,y), y=-1..11. All outputs are reference expectations only."""
import json,random
from pathlib import Path
from collections import deque
P=Path(__file__).parent
OUT=P/'out'
def board(bottom=()):
    rows=[['.']*6 for _ in range(13)]
    for i,row in enumerate(bottom):
        assert len(row)==6
        rows[12-i]=[c+'1' if c in 'ABCDE' and len(c)==1 else c for c in row]
    return rows
def gravity(b):
    b=[r[:] for r in b]
    for x in range(6):
        col=[r[x] for r in b if r[x]!='.']
        for y,c in enumerate(['.']*(13-len(col))+col):b[y][x]=c
    return b
def groups(b):
    seen=set();allg=[]
    for y in range(1,13):
        for x in range(6):
            if (x,y) in seen or b[y][x] in ('.','#'):continue
            color=b[y][x][0];stack=[(x,y)];seen.add((x,y));g=[]
            while stack:
                a,z=stack.pop();g.append((a,z))
                for i,j in ((a-1,z),(a+1,z),(a,z-1),(a,z+1)):
                    if 0<=i<6 and 1<=j<13 and (i,j) not in seen and b[j][i].startswith(color):
                        stack.append((i,j));seen.add((i,j))
            allg.append(g)
    return allg
def mass(b,g):return sum(int(b[y][x][1]) for x,y in g)
def resolve(b):
    b=gravity(b);steps=[]
    while True:
        gs=[g for g in groups(b) if len(g)>=2 and mass(b,g)>=4]
        if not gs:break
        color={};nuis=set()
        for g in gs:
            for x,y in g:
                t=b[y][x];color[t[0]]=color.get(t[0],0)+int(t[1])
                for i,j in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                    if 0<=i<6 and 1<=j<13 and b[j][i]=='#':nuis.add((i,j))
        masses=[mass(b,g) for g in gs]
        for x,y in [p for g in gs for p in g]+list(nuis):b[y][x]='.'
        groupMass=[mass_original for mass_original in masses]
        chain=len(steps)+1
        chainCoeff=[0,8,16,32,64,96,128,160,192,224,256,288,320,352,384,416,448,480,512][min(chain,19)-1]
        groupCoeff=sum(0 if v==4 else v-3 if v<11 else 10 for v in groupMass)
        colorCoeff=[0,3,6,12,24][len(color)-1]
        score=10*sum(color.values())*max(1,min(999,chainCoeff+groupCoeff+colorCoeff))
        steps.append({'colorMass':color,'groupMass':groupMass,'removedMass':sum(color.values()),'physicalColored':sum(map(len,gs)),'nuisance':len(nuis),'score':score})
        b=gravity(b)
    return {'board':b,'steps':steps,'chain':len(steps),'scoreWithoutSoft':sum(x['score'] for x in steps),'allClear':bool(steps) and all(v=='.' for row in b for v in row)}
def place(b,x,a,c):
    b=[r[:] for r in b];empty=[y for y in range(13) if b[y][x]=='.']
    assert len(empty)>=2
    b[empty[-1]][x]=a+'1';b[empty[-2]][x]=c+'1'
    return b
def attack(n,k):return (max(0,n//4-1)+2*max(0,k-1)) if k else 0
def fifo_case(qp,qc,p,c):
    # expected independent arithmetic from approved transaction order
    oldp=sum(qp);oldc=sum(qc);remp=max(0,oldp-p);remc=max(0,oldc-c)
    sp=max(0,p-oldp);sc=max(0,c-oldc);return [remp+max(0,sc-sp),remc+max(0,sp-sc)]
# Hardcoded expected vectors independently compared to arithmetic.
attacks=[{'id':f'a{i:02}','N':n,'K':k,'expected':ex} for i,(n,k,ex) in enumerate([(0,0,0),(3,1,0),(4,1,0),(7,1,0),(8,1,1),(9,2,3),(14,3,6),(12,2,4),(78,19,54),(78,39,94),(4,0,0)])]
assert all(attack(x['N'],x['K'])==x['expected'] for x in attacks)
queues=[{'id':f'q{i:02}','playerOld':p,'cpuOld':c,'playerAttack':a,'cpuAttack':b,'expectedPending':[ep,ec]} for i,(p,c,a,b,ep,ec) in enumerate([([],[],0,0,0,0),([],[],3,0,0,3),([],[],3,3,0,0),([2,3],[4],4,7,4,0),([2,3],[],6,2,1,0),([2,3],[1,4],1,1,4,4),([],[],12,20,8,0)])]
assert all(fifo_case(t['playerOld'],t['cpuOld'],t['playerAttack'],t['cpuAttack'])==t['expectedPending'] for t in queues)
# Tested at resolver or specific safe boundary. Expected state values are explicit, not generic success statements.
fusion=[]
def f(id,rows,anchor,expected,token=1):
    b=board(rows);g=next((g for g in groups(b) if (anchor[0],anchor[1]+1) in g),[])
    legal=bool(token and len(g)>=2 and mass(b,g) in (2,3))
    check={'valid':legal,'tokenAfter':token-int(legal)}
    if legal:
        m=mass(b,g);color=b[g[0][1]][g[0][0]][0];x,y=min(g,key=lambda z:(-z[1],z[0]));check.update({'mass':m,'physicalBefore':len(g),'physicalAfter':1,'core':[x,y-1,color+str(m)]})
    assert all(check[k]==v for k,v in expected.items()),(id,check,expected)
    fusion.append({'id':id,'board':b,'reserve':[anchor[0],anchor[1]],'runAt':'after natural resolution and gravity stabilization','token':token,'expected':expected})
f('f01',[['A','A','.','.','.','.']],[1,11],{'valid':True,'tokenAfter':0,'mass':2,'core':[0,11,'A2'],'physicalBefore':2,'physicalAfter':1})
f('f02',[['A','A','A','.','.','.']],[2,11],{'valid':True,'tokenAfter':0,'mass':3,'core':[0,11,'A3'],'physicalBefore':3,'physicalAfter':1})
f('f03',[['A2','A','.','.','.','.']],[1,11],{'valid':True,'tokenAfter':0,'mass':3,'core':[0,11,'A3'],'physicalBefore':2,'physicalAfter':1})
f('f04',[['A3','.','.','.','.','.']],[0,11],{'valid':False,'tokenAfter':1})
f('f05',[['A','B','.','.','.','.']],[0,11],{'valid':False,'tokenAfter':1})
f('f06',[['A','A','.','.','.','.']],[1,11],{'valid':False,'tokenAfter':0},0)
f('f07',[['A2','A2','.','.','.','.']],[1,11],{'valid':False,'tokenAfter':1})
f('f08',[['A','#','.','.','.','.']],[1,11],{'valid':False,'tokenAfter':1})
f('f09',[['A','A','.','.','.','.']],[4,11],{'valid':False,'tokenAfter':1})
f('f10',[['B','A','.','.','.','.'],['A','.','.','.','.','.']],[0,10],{'valid':False,'tokenAfter':1})
hidden=board([['A' if i%2==0 else 'B','C' if i%2==0 else 'D','.','.','.','.'] for i in range(12)]+[['A','A','.','.','.','.']])
assert all((0,0) not in g and (1,0) not in g for g in groups(hidden))
fusion.append({'id':'f11','board':hidden,'reserve':[0,-1],'runAt':'hidden coordinates rejected at selection before reservation','token':1,'expected':{'valid':False,'tokenAfter':1}})
# M2 independent mass clearing; ordinary unequal colour and isolated core do not clear.
clear=[]
for id,rows,ex in [
 ('m01',[['A3','A','.','.','.','.']],(1,4,2,0)),
 ('m02',[['A2','A2','.','.','.','.']],(1,4,2,0)),
 ('m03',[['A3','.','.','.','.','.']],(0,0,0,0)),
 ('m04',[['A2','A','.','.','.','.']],(0,0,0,0)),
 ('m05',[['A3','B','.','.','.','.']],(0,0,0,0)),
 ('m06',[['A3','A','#','.','.','.']],(1,4,2,1)),
 ('m07',[['A3','A','B3','B','.','.']],(1,8,4,0))]:
    b=board(rows);r=resolve(b);got=(r['chain'],sum(x['removedMass'] for x in r['steps']),sum(x['physicalColored'] for x in r['steps']),sum(x['nuisance'] for x in r['steps']));assert got==ex,(id,got,ex)
    clear.append({'id':id,'board':b,'expected':r})
# A fusion must run a second gravity/erase pass. Search a stable board with a
# legal reserve group where consolidation alone creates a natural adjacent group.
rng_f=random.Random(20261223);secondary=None
for ftrial in range(20000):
    bb=board()
    for x in range(6):
        for y in range(13-rng_f.randrange(2,7),13):bb[y][x]=rng_f.choice('ABCD')+'1'
    if resolve(bb)['chain']:continue
    for gg in groups(bb):
        if len(gg) not in (2,3):continue
        x,y=min(gg,key=lambda p:(-p[1],p[0]));cc=bb[y][x][0]
        after=[row[:] for row in bb]
        for xx,yy in gg:after[yy][xx]='.'
        after[y][x]=cc+str(len(gg));rr=resolve(after)
        if rr['chain']>0:
            secondary={'id':'f12','board':bb,'reserve':[x,y-1],'token':1,'expected':{'valid':True,'tokenAfter':0,'core':[x,y-1,cc+str(len(gg))],'physicalBefore':len(gg),'physicalAfter':1,'mass':len(gg),'postGravityResolution':rr,'fusionPoints':0,'naturalRewardAgain':0}}
            break
    if secondary:break
assert secondary
fusion.append(secondary)
# Legal vertical pair placement prerequisites; no hard drop. Start x2, short new horizontal presses, hold soft until LOCK.
# Reference action sequence uses axis down at 3 tick/cell, a fresh pair at y0, child above. No horizontal obstruction on these fixtures.
def lesson(id,b,x,a,c,goal):
    assert resolve(b)['chain']==0 and sum(r[x]!='.' for r in b)<=10
    r=resolve(place(b,x,a,c))
    return {'id':id,'board':b,'initialPair':[a,c],'orientation':0,'targetColumn':x,'actions':{'fromSpawnX':2,'horizontalPulses':(['right']*(x-2) if x>=2 else ['left']*(2-x)),'pulseTickSpacing':2,'softHoldUntil':'LOCK then release to neutral','maxTicks':180},'expected':r,'goal':goal}
# Generate a reproducible three-chain *legal* placement on an already stable 4-colour board.
rng=random.Random(20261222);c3=None;c2=None
for trial in range(40000):
    b=board()
    for x in range(6):
        h=rng.randrange(2,7)
        for y in range(13-h,13): b[y][x]=rng.choice('ABCD')+'1'
    if resolve(b)['chain']:continue
    for x in range(6):
        for a,c in [('A','B'),('B','C'),('C','D'),('D','A'),('A','A'),('B','B'),('C','C'),('D','D')]:
            r=resolve(place(b,x,a,c))
            if r['chain']==2 and c2 is None:
                c2=lesson('tutorial.07',b,x,a,c,'2連鎖')
            if r['chain']==3:
                c3=lesson('tutorial.08',b,x,a,c,'3連鎖');break
        if c3:break
    if c3:break
assert c3 and c2
lessons=[
 lesson('tutorial.01',board(),0,'A','B','指定列0に固定'),
 lesson('tutorial.03',board(),2,'A','B','ソフト落下で軸(2,11)に固定'),
 lesson('tutorial.04',board([['A','A','.','.','.','.']]),2,'A','B','同色3個の非消去'),
 lesson('tutorial.05',board([['A','A','A','.','.','.']]),3,'A','B','同色4個の消去'),
 lesson('tutorial.06',board([['A','B','C','D','.','.'],['.','A','B','C','.','.'],['.','.','A','B','.','.'],['.','.','.','A','.','.']]),4,'B','C','斜め4個は非消去'),
 c2,
 c3,
 lesson('tutorial.09',board([['A','A','.','.','.','.']]),2,'A','A','全消し'),
 {**c2,'id':'tutorial.10','goal':'正の攻撃'},
 {**c2,'id':'tutorial.11','goal':'受信相殺'},
]
assert [x['expected']['chain'] for x in lessons]==[0,0,0,1,0,2,3,1,2,2],[(x['id'],x['expected']['chain']) for x in lessons]
a2=attack(sum(s['removedMass'] for s in lessons[8]['expected']['steps']),2)
lessons[8]['expected']={**lessons[8]['expected'],'attack':a2}
lessons[9]['incomingFIFO']=[2,3];lessons[9]['expected']={**lessons[9]['expected'],'incomingRemaining':max(0,5-a2),'outgoingAfterCancel':max(0,a2-5)}
# Variation 02 axis child right at floor; rotated once when airborne.
b=board(); b[12][2]='A1';b[12][3]='B1'
lessons.append({'id':'tutorial.02','board':board(),'initialPair':['A','B'],'actions':{'atTick0':'cw','then':'softHoldUntil LOCK'},'expected':{'board':b,'chain':0,'orientationAtLock':1},'goal':'向き1'})
b=board([['.','.','B','.','.','.']]*11)
# board has 11 B vertical - already 4+; use alternating colours to remain stable.
b=board([['.','.', 'A' if i%2==0 else 'B','.','.','.'] for i in range(11)])
# spawn at column2 y0 free? height 11 occupies y1..11 yes; move left at earliest tick.
lessons.append({'id':'tutorial.12','board':b,'initialPair':['C','D'],'actions':{'atTick0':'left','then':'softHoldUntil LOCK'},'expected':{'gameOver':False,'lockedColumn':1},'goal':'危険列から回避'})
ability_board=board([['A','B','C','D','E','.'],['A','B','C','D','E','.']])
ab=ability_board;turns=[]
for x,color in enumerate('ABCDE'):
    result=resolve(place(ab,x,color,color))
    assert result['chain']==1 and result['steps'][0]['removedMass']==4
    turns.append({'targetColumn':x,'pair':[color,color],'expectedAfter':result,'gaugeAfter':(x+1)*20})
    ab=result['board']
assert all(v=='.' for row in ab for v in row)
lessons.append({'id':'tutorial.13','board':ability_board,'initialGauge':0,'character':'pom','finiteNextAndInitialPairs':[[c,c] for c in 'ABCDE']+[['A','B']],'turns':turns,'incomingFIFOAtNextFalling':[3,2],'fixtureInjection':'after 5th resolution/next spawn inject newly received FIFO via approved opponent send event; apply ability during FALLING before next safe delivery','actions':['5回自然消去 → FALLINGで能力'],'expected':{'gaugeAfterEach':[20,40,60,80,100],'afterAbility':0,'incomingFIFO':[2]},'goal':'5回自然消去→能力'})
lessons.append({'id':'tutorial.14','board':board([['A','A','.','.','.','.']]),'initialPair':['B','C'],'token':1,'actions':['対象x0y11予約','x5に組を固定','次の組A,Aをx1へ縦固定'],'expected':{'postFusionCore':[0,11,'A2'],'postFusionMass':2,'postFusionPhysical':1,'nextEraseMass':4,'nextErasePhysical':3,'tokenAfterFusion':0},'goal':'核生成・質量保持・次の消去'})
m14=board([['A2','.','.','.','.','.']]);m14=place(m14,5,'B','C');m14=place(m14,1,'A','A');r14=resolve(m14)
assert r14['chain']==1 and r14['steps'][0]['removedMass']==4 and r14['steps'][0]['physicalColored']==3
# Explicit boundary vectors for 6 character powers, state transitions and CPU fairness.
abilities=[
 {'character':'rino','effect':'first positive outgoing in next 2 locked turns +2 before cancellation','success':{'gauge':100,'attacks':[0,3],'expectedAttacks':[0,5],'afterGauge':0},'negative':{'attacks':[0,0,3],'expectedAttacks':[0,0,3]},'boundaries':['turn 1','turn 2','turn 3 expire','repeated activation no stack']},
 {'character':'sera','effect':'one extra preview for 2 locks; no PRNG use','success':{'gauge':100,'nextPairs':[['A','B'],['C','D']],'expectedPreviewCount':2,'rngDeltaOnActivation':0,'afterGauge':0},'negative':{'after2LocksPreviewCount':1},'boundaries':['same seed opening vs unactivated','pause freezes expiry']},
 {'character':'pom','effect':'cancel oldest up to3 pending units','success':{'gauge':100,'fifo':[2,4],'expectedFifo':[3],'removed':3,'afterGauge':0},'negative':{'fifo':[],'afterGauge':100,'reason':'no pending'},'boundaries':['1 unit','3 units','4 units','board nuisance unchanged']},
 {'character':'miha','effect':'next pair contact limit42 (old30), recontact8','success':{'gauge':100,'contactTicks':[29,30,41,42],'expectedLock':[False,False,False,True],'afterGauge':0},'negative':{'followingPairLimit':30},'boundaries':['8 recontacts still lock','pause freezes','no limit change on current pair']},
 {'character':'val','effect':'token+1 capped2','success':{'gauge':100,'token':1,'expectedToken':2,'afterGauge':0},'negative':{'token':2,'afterGauge':100,'reason':'cap'},'boundaries':['token0→1','token1→2','2 no consumption']},
 {'character':'neu','effect':'next natural erase removes max2 remaining nuisance distance<=2, bottom then left, no extra points','success':{'gauge':100,'erasedCells':[[0,10]],'remainingNuisance':[[0,8],[1,9],[2,10],[4,10]],'expectedRemoved':[[2,10],[1,9]],'afterGauge':0,'extraScore':0},'negative':{'noNaturalErase':'pending until next natural erase','outsideDistance2':'remain'},'boundaries':['0/1/2/3 eligible','ordinary direct adjacency removed first','same y left first','no extra gauge']}
]
delivery=[
 {'id':'d01','queue':13,'nextColumn':0,'free':[13]*6,'expectedPlacementColumns':[0,1,2,3,4,5,0,1,2,3,4,5],'remaining':1,'nextAfter':0},
 {'id':'d02','queue':5,'nextColumn':4,'free':[0,1,0,2,0,2],'expectedPlacementColumns':[5,1,3,5,3],'remaining':0,'nextAfter':4},
 {'id':'d03','queue':2,'nextColumn':0,'free':[0]*6,'expectedPlacementColumns':[],'remaining':2,'nextAfter':0}
]
for v in delivery:
    free=v['free'][:];c=v['nextColumn'];placed=[]
    while len(placed)<min(12,v['queue']) and any(free):
        while free[c]==0:c=(c+1)%6
        free[c]-=1;placed.append(c);c=(c+1)%6
    assert placed==v['expectedPlacementColumns'] and v['queue']-len(placed)==v['remaining'] and c==v['nextAfter'],v
# CPU board examples (not a proof of full BFS search). Board inputs, pair, known legal columns or expected blocked spawn.
cpu=[]
for id,b,pair in [
 ('empty',board(),['A','B']),
 ('left-stack',board([['A','B','.','.','.','.'],['B','A','.','.','.','.'],['A','.','.','.','.','.']]),['B','A']),
 ('chain2',lessons[5]['board'],['A','B']),
 ('chain3',c3['board'],c3['initialPair']),
 ('right-stack',board([['.','.','.','.','B','A'],['.','.','.','.','A','B'],['.','.','.','.','.','A']]),['C','D']),
 ('near-top',b,['B','D'])]:
    cpu.append({'id':id,'board':b,'pair':pair,'next':['C','D'],'seed':20261222,'legalVerticalTargets':[x for x in range(6) if all(b[y][x]=='.' for y in (0,1))],'expectation':'CPU output is a legal input-tick path terminating in one LOCK or natural fallback; no teleport, invalid target, hidden future knowledge'})
cpu.append({'id':'blocked-spawn','board':board([['.','.','A' if i%2==0 else 'B','.','.','.'] for i in range(13)]),'pair':['A','B'],'seed':1,'expected':'GAME_OVER before generation, no legal new pair, no RNG consumption'})
doc={'stage':'01-E','date':'2026-12-22 JST','scope':'Reference case data and independent arithmetic/grid checks; not product execution. Current approved rules are authoritative.','coordinate':'13 rows y=-1..11; . empty, # nuisance, A1-E3 color+mass; hidden row excluded from group; x0..5.','attack':attacks,'queue':queues,'delivery':delivery,'fusion':fusion,'massClear':clear,'ability':abilities,'tutorials':sorted(lessons,key=lambda x:x['id']),'cpu':cpu,'cpuBudgets':[{'level':'weak','reactionMin':24,'maxTotal':512,'maxPerTick':64,'previewPairs':0},{'level':'middle','reactionMin':12,'maxTotal':1024,'maxPerTick':128,'previewPairs':1},{'level':'strong','reactionMin':6,'maxTotal':2048,'maxPerTick':256,'previewPairs':1}],'cpuSeeds':[1,2,3,4,5,17,31,42,97,20261222],'termination':{'single':1,'bestOf':2,'drawWinsIncrement':[0,0],'recordPerMatch':1},'modeBoundaries':{'readyTicks':[60,180],'timeTicks':[5400,10800],'moveLimits':[10,20],'scoreTargets':[1000,5000,10000],'trainColors':[4,5],'trainSpeedTicks':[18,36,60],'seeds':[1,4294967295,0,-1,4294967296],'dailyExamples':[{'date':'2026-12-22','ruleNumber':1,'seed':20261222*16+1},{'date':'2026-12-23','ruleNumber':1,'seed':20261223*16+1}]},'referenceChecks':{'attack':len(attacks),'queue':len(queues),'delivery':len(delivery),'fusion':len(fusion),'massClear':len(clear),'tutorialGridResolutions':16,'searchTrial':trial+1,'productTests':0}}
(OUT/'rule-fixtures.json').write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(doc['referenceChecks'],ensure_ascii=False))
