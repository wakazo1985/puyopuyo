"""Research artefact audit only; does not execute a product test."""
import json,hashlib,io,wave,base64,math
from pathlib import Path
from PIL import Image
P=Path(__file__).parent;O=P/'out';I=P/'input'
def read(p):return json.loads(p.read_text())
r=read(O/'rule-fixtures.json');v=read(O/'visual-fixtures.json');c=read(O/'case-extension.json');m=read(O/'test-media-manifest.json');s=read(O/'storage-fixtures.json')
old=read(I/'EXECUTION_CASE_CATALOG.json');feat=read(I/'feature-trace.json');assets=read(I/'CURRENT_ASSET_CATALOG_20261218.json')
errors=[];checks={}
def check(label,cond):
    checks[label]=bool(cond)
    if not cond:errors.append(label)
check('old54_exact_ID_set',set(c['legacyIds'])=={x['id'] for x in old['plans']} and len(c['legacyIds'])==54)
check('override_6_original_rows_exact',len(c['legacyCurrentOverrides'])==6 and all(x['previous']==next(y for y in old['plans'] if y['id']==x['id']) for x in c['legacyCurrentOverrides']))
ids=set(c['legacyIds'])|{x['id'] for x in c['plans']}
check('unique_total',len(ids)==86)
check('all_93_features',len(c['requirements'])==93 and {x['id'] for x in c['requirements']}=={x['id'] for x in feat['rows']})
check('all_requirements_tests_valid',all(x['testIds'] and set(x['testIds'])<=ids for x in c['requirements']))
check('excluded_only_negative',all(set(x['testIds'])<={'E-EXCLUDE','TC-C04','TC-U05'} for x in c['requirements'] if x['excluded']) and sum(x['excluded'] for x in c['requirements'])==4)
field=['id','name','requirements','prerequisite','input','operation','expected','acceptance','environment','fixtures','evidencePath','evidenceFields','productStatus']
check('every_new_case_required_fields',all(all(x.get(k) for k in field) for x in c['plans']))
check('all_product_untested',all(x['productStatus']=='未実施' for x in c['plans']))
check('all_30_screens',len(v['screens'])==30 and len({x['id'] for x in v['screens']})==30)
check('all_80_mask_direction_sets',len(v['masks'])==80 and all(y['adjacent']==next(x['connect'] for x in assets['pieces']['masks'] if x['id']==y['id']) for y in v['masks']))
check('mask_bijection_per_color',all({x['logicMaskD'] for x in v['masks'] if x['color']==color}==set(range(16)) and {x['assetMaskC'] for x in v['masks'] if x['color']==color}==set(range(16)) for color in {x['color'] for x in v['masks']}))
check('all_10_cores',len(v['cores'])==10 and len({x['id'] for x in v['cores']})==10)
check('all_6x6_pairs',len(v['selectionPairs'])==36 and len({(x['player'],x['cpu']) for x in v['selectionPairs']})==36)
check('all_60_reactions',len(v['reactions'])==60 and len({(x['character'],x['event']) for x in v['reactions']})==60)
check('all_72_voices',len(v['voice'])==72 and len({x['id'] for x in v['voice']})==72)
check('all_18_events',len(v['events'])==18 and len({x['id'] for x in v['events']})==18)
check('all_7_stages',len(v['stages'])==7 and all(len(x['layers'])==3 for x in v['stages']))
check('all_30_chapters',len(v['chapters'])==30 and all(len([x for x in v['chapters'] if x['player']==p])==5 for p in {x['player'] for x in v['chapters']}))
check('all_92_assets_unique',len(v['assetCases'])==92 and {x['id'] for x in v['assetCases']}=={x['id'] for x in assets['legacySlots']+assets['replacement']})
check('all_144_viewports',len(v['viewports'])==144 and len({(tuple(x['resolution']),x['osScale'],x['textScale'],x['appZoom']) for x in v['viewports']})==144)
check('all_14_tutorials',len(r['tutorials'])==14 and {x['id'] for x in r['tutorials']}=={f'tutorial.{n:02}' for n in range(1,15)})
check('six_ability_vectors',len(r['ability'])==6 and {x['character'] for x in r['ability']}=={x['id'] for x in v['characters']})
check('15_contrast_vectors',len(v['contrast'])==15 and all(x['pass'] for x in v['contrast']))
check('29_route_vectors',len(v['referenceStateRoutes'])==29 and all(x['pass'] for x in v['referenceStateRoutes']))
# Independently verify encoding and mass invariants with all prepared 13x6 boards.
boards=[]
for k in ('fusion','massClear','tutorials','cpu'):
    for x in r[k]:
        if 'board' in x:boards.append((k,x['id'],x['board']))
check('78_cells_and_values',all(len(b)==13 and all(len(row)==6 and all(v in ('.','#') or (len(v)==2 and v[0] in 'ABCDE' and v[1] in '123') for v in row) for row in b) for _,_,b in boards))
check('fusion_consumption_and_mass',all((x['expected']['tokenAfter']==x['token']-1 and x['expected']['physicalBefore']>=2 and x['expected']['physicalAfter']==1 and x['expected']['mass'] in (2,3)) if x['expected']['valid'] else x['expected']['tokenAfter']==x['token'] for x in r['fusion']))
check('attack_values_independent',all(x['expected']==max(0,x['N']//4-1)+2*(x['K']-1) if x['K'] else x['expected']==0 for x in r['attack']))
check('mass_clear_conservation',all(sum(int(v[1]) for row in x['board'] for v in row if v not in '.#')-sum(int(v[1]) for row in x['expected']['board'] for v in row if v not in '.#')==sum(y['removedMass'] for y in x['expected']['steps']) for x in r['massClear']))
check('media_hashes',all(len((O/k).read_bytes())==v['bytes'] and hashlib.sha256((O/k).read_bytes()).hexdigest()==v['sha256'] for k,v in m['files'].items()))
def decode_png(n,size):
    with Image.open(O/n) as im:
        actual=im.size; im.verify();return actual==size
check('valid_pngs_actual_decode',decode_png('valid-64.png',(64,64)) and decode_png('valid-bg.png',(1920,1080)) and decode_png('oversize-dimension.png',(2049,1)))
def rejected(fn):
    try:fn();return False
    except Exception:return True
check('corrupt_png_rejected',rejected(lambda:Image.open(O/'broken.png').verify()))
with wave.open(str(O/'valid-200ms.wav')) as w:check('valid_wav_decode',w.getnchannels()==1 and w.getnframes()==4410 and len(w.readframes(4410))==8820)
check('broken_wav_rejected',rejected(lambda:wave.open(str(O/'broken.wav'))))
check('mismatched_wav_rejected',rejected(lambda:wave.open(str(O/'mismatch.wav'))))
def strict_b64(v):
    try:return base64.b64encode(base64.b64decode(v,validate=True)).decode()==v
    except Exception:return False
check('strict_base64_expectations',all(strict_b64(x['input'])==x['accept'] for x in s['strictBase64Cases']))
check('backup_vector_count',len(s['backupCases'])==14 and len(s['schemaCases'])==5)
out={'scope':'01-E independent fixture structure/bytes/expectation arithmetic; do not count as product tests; 02 product execution required','checks':checks,'pass':sum(checks.values()),'total':len(checks),'failures':errors,'newCases':len(c['plans']),'legacyCases':len(c['legacyIds']),'trackedRequirements':len(c['requirements']),'boards':len(boards),'media':len(m['files']),'productTests':0}
(O/'qa-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
raise SystemExit(bool(errors))
