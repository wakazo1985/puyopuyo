"""Generate local backup test vectors from current schema design.
Not migration implementation; fixture envelope is a design test input."""
import json,hashlib,base64,copy
from pathlib import Path
P=Path(__file__).parent;O=P/'out'
def canon(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def sha(b):return hashlib.sha256(b).hexdigest()
# Isolated small backup selection. Use explicit encoding tags in test envelope for the adapter;
# actual import writer must choose same canonical serialization and verify installed schema.
settings={'version':2,'master':80,'bgm':70,'se':80,'voice':75,'mute':False,'mono':False,'subtitles':True,'textScale':100,'theme':'paper-garden'}
rec={'version':1,'epoch':3,'score':12345}
data={'record':rec,'settings':settings}
manifest=[{'key':k,'version':v['version'],'bytes':len(canon(v)),'sha256':sha(canon(v))} for k,v in sorted(data.items())]
backup={'magic':'chainpuzzle-backup','version':1,'dbSchema':2,'manifest':manifest,'data':data}
cases=[]
def append(id,raw,expect,reason):cases.append({'id':id,'inputJson':raw if isinstance(raw,str) else json.dumps(raw,ensure_ascii=False,separators=(',',':')),'expect':expect,'reason':reason})
record_backup={'magic':'chainpuzzle-backup','version':1,'dbSchema':2,'manifest':[x for x in manifest if x['key']=='record'],'data':{'record':rec}}
append('valid-subset',record_backup,'accept after confirmation','allowed record category and valid hash/size; current epoch3, other keys untouched')

def mut(id,fn,reason):
    x=copy.deepcopy(backup);fn(x);append(id,x,'reject; prior profile unchanged',reason)
mut('version-unknown',lambda x:x.update(version=999),'unknown envelope version')
mut('schema-unknown',lambda x:x.update(dbSchema=999),'unknown logical schema')
mut('bad-hash',lambda x:x['manifest'][0].update(sha256='0'*64),'hash mismatch')
mut('bad-bytes',lambda x:x['manifest'][0].update(bytes=0),'length mismatch')
mut('bad-data',lambda x:x['data']['record'].update(score=12346),'data modified')
mut('duplicate-manifest',lambda x:x['manifest'].append(copy.deepcopy(x['manifest'][0])),'duplicate manifest key')
mut('extra-unlisted',lambda x:x['data'].update({'../private':123}),'unlisted and traversal key')
mut('inject-proto',lambda x:x['data'].update({'__proto__':{'polluted':True}}),'dangerous property')
mut('unknown-key',lambda x:x['data'].update({'favorite:rino':True}),'not current permitted key')
mut('missing-record',lambda x:x['data'].pop('record'),'manifest missing item')
append('duplicate-json-key','{"magic":"chainpuzzle-backup","version":1,"version":2,"dbSchema":2,"manifest":[],"data":{}}','reject; prior unchanged','duplicate JSON keys must be caught before canonicalization')
append('truncated','{"magic":"chainpuzzle-backup",','reject; prior unchanged','invalid JSON')
blob=(O/'valid-64.png').read_bytes()
encoded=base64.b64encode(blob).decode(); assert base64.b64decode(encoded,validate=True)==blob
media_key='asset:puyo.color.1'
append('valid-asset-subset',{'magic':'chainpuzzle-backup','version':1,'dbSchema':2,'manifest':[{'key':media_key,'version':1,'bytes':len(blob),'sha256':sha(blob)}],'data':{media_key:encoded}},'accept after decode and confirmation','strict base64 PNG, selected known asset ID, dimensions/format validated; nonselected records untouched')
base64Cases=[{'id':'valid-media','input':encoded,'expectedBytes':len(blob),'expectedSha256':sha(blob),'accept':True},{'id':'illegal-char','input':'!'+encoded[1:],'accept':False},{'id':'truncated','input':encoded[:-1],'accept':False},{'id':'interior-padding','input':encoded[:5]+'='+encoded[6:],'accept':False},{'id':'noncanonical-padding','input':'YR==','accept':False},{'id':'canonical-byte','input':'YQ==','expectedBytes':1,'expectedSha256':sha(b'a'),'accept':True,'note':'base64 decoder only; media decode rejects'}]
def strict(s):
    try:b=base64.b64decode(s,validate=True);return base64.b64encode(b).decode()==s
    except Exception:return False
assert all(strict(x['input'])==x['accept'] for x in base64Cases)
# Actual old default data and asset hashes come from archived schema/reference; these are additional scenario record inputs.
oldExamples=[
 {'id':'old1','meta':{'schema':1,'revision':7,'totalBytes':len(blob),'slotBytes':{'puyo.color.1':len(blob)}},'settings':{'version':1,'master':50,'bgm':40,'se':60},'record':{'version':1,'epoch':0,'score':12345},'asset':{'key':'asset:puyo.color.1','blobFile':'valid-64.png','bytes':len(blob),'sha256':sha(blob)},'expected':{'schema':2,'settingsVersion':2,'oldAssetSha256':sha(blob),'recordScore':12345,'master':50,'bgm':40,'se':60,'voiceDefault':75}},
 {'id':'future','meta':{'schema':999,'revision':7},'expected':'read-only; no overwrite'},
 {'id':'abort','meta':{'schema':1,'revision':7},'fault':'abort transaction after draft settings write','expected':'revision7 and old values/hash unchanged'},
 {'id':'epoch-rollback','currentEpoch':4,'backupEpoch':3,'expected':'older epoch may not resurrect cleared records; explicit warning and category rules'},
 {'id':'timeout','fault':'no commit notification 10001ms; stored version unknown','expected':'UNKNOWN state then DB re-read before retry; no duplicate update'}
]
out={'scope':'01-E reference validation vectors, raw JSON text intentionally retains duplicates; actual database transactions untested','canonicalFixtureEncoding':'UTF-8 JSON sorted keys compact; candidate canonicalization for expected hash, not a signature','backupCases':cases,'strictBase64Cases':base64Cases,'schemaCases':oldExamples}
(O/'storage-fixtures.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('backup cases',len(cases),'base64 strict verified',len(base64Cases),'schema scenarios',len(oldExamples))
