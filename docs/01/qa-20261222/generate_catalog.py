"""01-E fixture/catalog generator; requires original 01-C/D/legacy files.
This creates research inputs, not game tests or product implementation."""
from pathlib import Path
import json,re,hashlib,struct,zlib,math,wave,base64,io,itertools,collections
P=Path(__file__).parent;I=P/'input';O=P/'out';O.mkdir(exist_ok=True)
def read(p):return json.loads(p.read_text())
def write(name,j): (O/name).write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
a=read(I/'CURRENT_ASSET_CATALOG_20261218.json');d=read(I/'layouts.json');e=read(I/'events.json');st=read(I/'storage.json');ft=read(I/'feature-trace.json');old=read(I/'EXECUTION_CASE_CATALOG.json');rules=read(O/'rule-fixtures.json')
# Concrete input material: original, generated test bytes only; never product assets.
def png(w,h,color):
    def chunk(kind,b):return struct.pack('>I',len(b))+kind+b+struct.pack('>I',zlib.crc32(kind+b)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,h,8,6,0,0,0))+chunk(b'IDAT',zlib.compress((b'\0'+bytes(color)*w)*h))+chunk(b'IEND',b'')
def tones(sec=0.2):
    stream=io.BytesIO()
    with wave.open(stream,'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(22050)
        w.writeframes(b''.join(struct.pack('<h',int(6000*math.sin(2*math.pi*440*i/22050))) for i in range(int(sec*22050))))
    return stream.getvalue()
files={}
for n,b in {'valid-64.png':png(64,64,(130,96,61,255)),'valid-bg.png':png(1920,1080,(239,235,219,255)),'oversize-dimension.png':png(2049,1,(20,90,111,255)),'broken.png':b'\x89PNG\r\n\x1a\nnot-a-png','valid-200ms.wav':tones(),'broken.wav':b'RIFF\x00\x00\x00\x00WAVEbad','mismatch.wav':png(64,64,(0,1,2,255))}.items():
    (O/n).write_bytes(b);files[n]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
write('test-media-manifest.json',{'scope':'original generated QA inputs; no third-party content or product material','files':files,'generation':'generate_catalog.py','recipes':{'maxAssetBytes':[64*2**20-1,64*2**20,64*2**20+1],'recordBytes':[16*2**20-1,16*2**20,16*2**20+1],'replayBytes':[2*2**20-1,2*2**20,2*2**20+1],'backupBytes':[112*2**20-1,112*2**20,112*2**20+1],'generate':'use actual decoded valid media/record bytes; for oversized rejected before decode, stream zeros to exact byte size; record measured file size; use old boundary_fixture_probe.py for prior 38 limits; no sparse size-only test for valid media'}})
# Product verification inputs keyed to all art IDs; translate D bit order to C originally assigned IDs explicitly.
dirsD={'up':1,'down':2,'left':4,'right':8}
maskrows=[]
for x in a['pieces']['masks']:
    maskrows.append({'id':x['id'],'color':x['piece'],'adjacent':x['connect'],'logicMaskD':sum(dirsD[k] for k in x['connect']),'assetMaskC':x['mask'],'center':[2,6],'neighborOffsets':{'up':[0,-1],'down':[0,1],'left':[-1,0],'right':[1,0]},'expectedAsset':x['id']})
assert len(maskrows)==80 and len({(x['color'],x['logicMaskD']) for x in maskrows})==80
cores=[{'id':x['id'],'color':x['base'],'mass':x['mass'],'expectedOccupancy':1,'expectedMarker':str(x['mass']),'fallback':x['fallback']} for x in a['pieces']['cores']]
voice=[{'id':x['id'],'character':c['id'],'event':x.get('event'),'data':x} for c in a['characters'] for x in c['voice']]
assert len(voice)==72
screen=[{'id':x['id'],'background':x['background'],'composition':x['selectedArt'],'reference':x['reference'],'fallback':x['fallback']} for x in d['screens']]
characters=[{'id':x['id'],'portrait':x['base'],'ability':x['ability'],'design':x['design']} for x in d['art']['characters']]
stages=[{'id':x['id'],'name':x['name'],'assets':x['sourceIDs'],'layers':[x['far'],x['mid'],x['front']],'fallback':x['static']} for x in d['art']['stage']]
asset=[{'id':x,'key':'asset:'+x,'expected':['preview accepted valid type','cancel leaves old blob hash','apply verified input','restart exact hash','reset targeted only','corrupt rejected old hash retained']} for x in st['assetIDs']]
assert set(st['assetIDs'])=={x['id'] for x in a['legacySlots']+a['replacement']}
# Test matrix includes exact current screen groups and representative physical resolution/DPI/zoom, not a claim of actual rendering.
viewports=[{'resolution':[w,h],'osScale':dp,'textScale':t,'appZoom':z} for (w,h),dp,t,z in itertools.product([(1024,768),(1280,720),(1366,768),(1920,1080),(2560,1440),(3840,2160)], [100,125,150,200], [100,125,150], [100,200])]
# Full cross product in internal screenshot tests; Win11 physical representative coverage for displays/DPI/controllers.
write('visual-fixtures.json',{'maskBitOrder':'D logic up/down/left/right=1/2/4/8; C asset IDs up/right/down/left=1/2/4/8. Use direction set to construct identity (not same number). Preserve both existing archives.','masks':maskrows,'cores':cores,'screens':screen,'stages':stages,'characters':characters,'selectionPairs':[{'player':x['id'],'cpu':y['id']} for x,y in itertools.product(characters,repeat=2)],'reactions':e['characterEventMap'],'voice':voice,'music':[c['music'] for c in a['characters']],'events':e['events'],'chapters':[{'id':x['id'],'player':x['player'],'cpu':x['cpu'],'chapter':x['chapter'],'stage':x['stage'],'expectedStageName':next(y['name'] for y in stages if y['id']==x['stage']),'before':x['before'],'after':x['after']} for x in a['chapters']],'viewports':viewports,'assetCases':asset,'contrast':read(P.parent/'d01-design/design-audit.json')['contrast'],'referenceStateRoutes':read(P.parent/'d01-design/design-audit.json')['routeResults'],'audio':{'chain':[{'chain':k,'expectedSE':min(k,19)} for k in range(1,40)],'reps':5,'old19x5Physical':95,'voicesPerForegroundMax':1,'foregroundMax':4,'bgmMax':1},'visualChecks':['normal','reduced motion','mute/subtitles','missing asset','cancel/return','DPI/reflow','section screenshot','event duplicate/old generation']})
# Each case has explicit input vector/operation/expectation/threshold, environment, references, evidence.
cases=[]
def add(id,name,req,inp,op,exp,env,fixtures,criterion=None,kind='normal/negative/boundary/regression'):
    assert isinstance(req,list)
    cases.append({'id':id,'name':name,'requirements':req,'kind':kind,'prerequisite':'01-A current rule + 01-D state/presentation; immutable baseline; clean test profile; seed/tick or explicit UI event injection; product adapter only in 02','input':inp,'operation':op,'expected':exp,'acceptance':criterion or 'All listed outputs and invariants equal expected; zero missing/mismatch, no product pass inferred from reference data.','environment':env,'fixtures':fixtures,'productStatus':'未実施','evidenceFields':['commit','build SHA','fixture SHA','OS/runtime/version/device','caseId/vectorId','input tick/seed','expected','actual','pass/fail/blocked','raw log/screenshot/video/trace','retest/regression'],'evidencePath':'reports/02/qa/'+id+'/index.json'})
def F(*keys):return ['../test_data/'+x for x in keys]
rule='rule-fixtures.json';vis='visual-fixtures.json';media='test-media-manifest.json'
# Retain old IDs and full old rows in legacy history; override only conflicting expectations derived from current scope.
over={
'TC-M01':('全残存モードの選択/開始/終了/取消','旧とことん・CPU・練習・教程・課題・章・日替わり・問題作成・リプレイの条件と遷移、記録区分一致。E-MODE-*全合格'),
'TC-M02':('プレイヤー対CPUだけの通常/M2、双方キュー/勝敗/再戦','人対人/オンライン等不存在、CPU二盤面・処理順・能力/合体・勝敗期待値一致。E-CPU/E-VS/E-ABILITY/E-FUSION全合格'),
'TC-A12':('採用72ボイス・6キャラ、個別音量/字幕・同時1声','イベントとキャラ対応、声枠と欠損代替、字幕/無音、保存。E-AUDIO-VOICE全合格'),
'TC-I05':('Bテーマ/7舞台/ユーザー背景/個別差替','対象だけ適用・再起動復元・取消・初期化。E-VIS-STAGE/E-STORE-ASSET全合格'),
'TC-S03':('旧schema1→2・全92候補/新版・許可key backup','原子的移行、認識不能版は上書きなし、素材/設定/記録の選択復元・失敗時旧状態保持。E-STORE-*全合格'),
'TC-G01':('Win11物理パッド・既存10＋新6・デバイス分離','旧条件を全て維持、新6割当・M2能力/予約・横メニュー・中立/再接続も合格。E-INPUT-*全合格')
}
legacyOverrides=[{'id':k,'previous':next(x for x in old['plans'] if x['id']==k),'currentOperation':x[0],'currentAcceptance':x[1]} for k,x in over.items()]
# Legacy full test mapping from old requirement trace, explicitly keep current exclusions.
oldmap={}
for line in (I/'REQUIREMENT_TEST_TRACE.md').read_text().splitlines():
    m=re.match(r'^\| ([A-Z]+-\d+) \|',line)
    if m:oldmap[m[1]]=re.findall(r'TC-[A-Z]\d+',line)
assert len(oldmap)==61
# Main functional tests. 
add('E-CPU-LEGAL','CPU合法手・BFS・公平性',['A-F01','A-F16','A-F03','RULE-003','RULE-008','RULE-010'],'rule-fixtures.cpu×各難度×10seed。盤面空/段差/2・3連鎖/危険列/出現不可、再探索直前盤変更。','実60tickの入力経路を1入力ずつ固定・再生、合法姿勢/衝突/固定・入力DAS/edgeを独立盤面で照合。禁止手を注入して拒否。','合法LOCKまたは自然落下。勝敗・出現判定・乱数消費は人と同一、盤外/直接配置/未来NEXT参照0。','node+Windows CI',[rule,'../CPU_VERSUS_SOURCE_RESEARCH_20261218.md'])
add('E-CPU-BUDGET','CPU上限・決定再現・難度差',['A-F01','A-F16','RULE-008'],'7盤面×3難度×10seed×2回、6戦術、別途seed1..30×10試合（左右5回ずつ）×難度ペア3種。','展開数/tick、decision tick、elapsed/CPU、各seedの出力ログ比較。強/弱のCPU同士は測定用ハーネスのみ、製品は人対CPU。','弱24/512/64、中12/1024/128、強6/2048/256の反応/総展開/各tick上限。未完は合法ベスト又は自然落下。固定seed入力ログ完全一致。難度ごとの合法手率100%、平均勝率/攻撃/生存/連鎖/到達を測定。','node+physical',[rule,'../CPU_VERSUS_SOURCE_RESEARCH_20261218.md'],'各上限違反0、フレーム/入力旧Q基準。難度差本検査：同じ開始seed1..30で強対弱を左右5回ずつ、300試合、強得点（勝1/分0.5）≥0.55、弱<中<強の平均攻撃/生存または勝率少なくとも一方に単調傾向。比較のための初期設計閾値・調整再検査必須、性能未測定。')
add('E-VS-ATTACK','送信・相殺・受信FIFO',['A-F01','A-F03','RULE-010'],'attack 11、queue 7、delivery 3、同tick両確定、古いFIFO/登録tick・満列・12/13単位ボーダー。','N,K計算→効果→旧FIFO相殺→双方送信相殺→登録→tick+1安全配送。返送と受信を跨ぐ; 交換順も比較。','各fixtureの確定値・pending/列順に一致。register tickに新受信配送0、上書き0、spill保持、妨害得点/ゲージ加算0。','node',[rule,'../APPROVED_SCOPE_RULE_TRACE_20261218.md'])
add('E-VS-RESULT','両盤・同時勝敗/再戦',['A-F01','A-F09','A-F10','A-F14','A-F30','UI-013','RULE-007'],'seed1：左右単独敗北/同時敗北/両生存、単戦、2先[勝,分,敗,勝]、同seed/新seed、CPU途中終了。','同tick双方更新→共通勝敗→結果一回→再戦・条件変更・ポーズ・終了/再起動。','同tick双方敗北=引分、引分勝数0増、2勝で終了、試合結果1件、再戦新session・同seed初期同一、CPU途中復元なし。','node+Windows CI',[rule,vis])
add('E-VS-PAUSE','CPU停止・時刻/切断回復',['A-F01','A-F09','A-F30','A-F31','INPUT-041','RULE-007'],'READY/落下/解決/配送/結果各状態でpause,blur,disconnect、解像度不足、再接続保持状態。','双方論理tick/PRNG/猶予/キューを測定、1000ms停止→中立→明示再開。途中の重複イベントとCPU stale searchを注入。','双方tick差0・停止中変化0、同時解決順維持、無断再開なし、stale callback無効。','node+Win11 physical',[rule,vis])
add('E-ABILITY-6','6種類固有能力',['A-F17','A-F05','A-F16','A-F25'],'ability6 vector×両者、ゲージ0,99,100,101(破損), 同tick二重/長押し、pause、再戦、自然報酬5連続。','各効果の成功/不成立/境界/期限/重複/他キャラ不可・対象範囲を独立期待値と比較。通常ルールの入力無効。','自然ターンごと+20上限100、成功消費100、無効無消費、1ターン1回、各能力の値/順序一致、CPU同一資源。','node+Windows CI',[rule,'../APPROVED_SCOPE_RULE_TRACE_20261218.md','../ABILITY_FUSION_RULE_RESEARCH_20261217.md'])
add('E-FUSION-RESERVE','合体選択・予約・取消/再検証',['A-F32','A-F17','A-F25','RULE-004','RULE-005','RULE-006'],'fusion12 vector、予約後群変化/消失/色違い/隠し段/斜め/トークン0,1,2。','FALLING選択→予約/取消→自然消去/重力安定→座標・色再取得。入力候補変更と重複、3自然ターンで補充。','合法のみ1消費、核1セル・質量保存・座標最下最左・物理減、無効無消費。自動再合体/分離なし。','node+Windows CI',[rule])
add('E-FUSION-RESOLVE','合体後消去・重力・衝突/得点',['A-F32','RULE-004','RULE-005','RULE-006','RULE-002'],'massClear7 vector、核2/3単体・同色/異色・回転壁蹴り/落下・同時消去、自然→合体→再消去、20〜39段のイベント参照型入力。','既存78セル/回転を核1セルとして反復、消去総質量を旧スコア関数・攻撃式へ渡す。旧通常の14盤面と最大19連鎖全再検査。','物理≥2かつ質量≥4のみ消去、通常ルール完全一致、合体加点0、自然報酬二重0、20〜39は512係数/SE19・真段数。39は上界で到達実証ではない。','node',[rule,'../test_data/final-board-fixtures-20261216.json'])
add('E-MODE-TRAIN','練習・全モード条件/教程',['A-F02','A-F12','A-F15','RULE-009','RULE-008'],'14教程rule-fixtures.tutorials、4/5色×速度18/36/60×ghost/hint、全条件の開始/解除。','各教程の具体初期盤と有限NEXT・入力列、正解/誤操作/再挑戦、M2課題の可否、自由リセット。','教程14目標一致、4色初手3色集合4通り、通常5色・速度据え置き、assistの有無で記録分離。','node+Windows CI',[rule,vis])
add('E-MODE-LIMIT','時間・手数・スコア境界',['A-F13','A-F02','RULE-009'],'5400/10800 tick、10/20 LOCK、1000/5000/10000点の各 -1,=,+1、pause,ゲームオーバー。','READY後計時、最後の解決と未固定組、時間0/手数到達/スコア達成、同tick敗北・集計比較。','期限終了→新入力/出現なし、LOCK済み解決集計、未固定組破棄/既ソフト点保持、敗北先優先、記録別。','node+Windows CI',[rule])
add('E-MODE-STORY','6キャラ×5章・会話/支援',['A-F14','A-F16','A-F18','A-F29','A-F10'],'30章60会話（visual-fixtures chapters、各前後会話ブロック）、6キャラ、敗敗勝/引分/勝、支援ON/OFF、章間再起動。','CPU相手固定順、舞台B名称/ID、章前後・話者・字幕、次章セーブ/復元。支援時2敗後だけ弱へ一段降格、試合中変更なし。','5章×6順守、自分以外、引分/敗戦進行なし、章間のみ復帰、全章実績1回、会話・話者/舞台ID一致。','node+Windows CI',[vis,rule])
add('E-MODE-PROBLEM','問題エディタ・ローカルコード',['A-F21','A-F02','RULE-001'],'教程4/5/7/8/14の既知合法データ、78セル、負例79/77・隠し段範囲・未知色/核4/版/不正解/超長入力。','局面編集、合法NEXT/目標/入力列、試行成功→出力→再入力→結果、破損コード拒否。通常/新規分離。','型/サイズ/ルール/合法解/整合値一致、外部通信・任意コード実行0、無効時元問題保持。','node+Windows CI',[rule,'../design-20261218/storage.json'])
add('E-MODE-DAILY','日替わり・任意seed・記録分離',['A-F22','A-F23','A-F02'],'2026-12-22/23×rule1/2、seed1/4294967295、0/-1/4294967296、時計日付変更・再起動。','ローカル日付×16+版番号、同日の2回・別日の同条件、異条件統計/結果。','同ラベル+版同seed、別日別記録、無効seed拒否、時刻/ネットに依存しない任意seed再現。','node+Windows CI',[rule])
add('E-REPLAY','リプレイ・戦績/実績',['A-F23','A-F29','A-F30','A-F10'],'全モードの論理tick RLE、CPU/能力/合体入力、1試合結果、破損/未知版/改変整合値、7実績条件。','記録→再起動→速度変更/ポーズ再生、元tick状態hash・得点・結果、繰返し再生・履歴削除/epoch。','元盤面/PRNG/tick/hash完全一致、CPU再探索無し、記録再加算0、同ID重複0、各実績一回。','node+Windows CI',[rule,'../design-20261218/storage.json','../REPLAY_BACKUP_VALIDATION_SOURCE_RESEARCH_20261218.md'])
# UI and media.
add('E-UI-ROUTES','193状態720辺・全29シナリオ',['A-F02','A-F01','A-F04','A-F10','A-F19','A-F30','UI-011','UI-012','UI-013','UI-014','UI-015','UI-016'],'D state-flow各stateUI/720辺・29 routeResults、起点違い/disabled条件・全メニュー、入力3体系。','有効guardで実遷移、無効guardで変移しないこと、戻る/取消/再入場/エラー、button二重処理・焦点。','経路欠落0、戻れない状態0（終了終端除く）、状態/選択一致、未有効操作0。固定fixtureの発生条件・遷移ログを記録。','Windows CI+Win11 physical',[vis,'../design-20261218/state-flow.json'])
add('E-UI-SELECTION','キャラ双方36組・固有情報',['A-F04','A-F05','A-F10','A-F28','A-F29'],'6×6 all pairs including same character、前回/ランダム独立seed、キャンセル/未知/破損ID、6人初期可。','keyboard/pad/mouse各経路→選択/取消→CPU難度→開始→結果→再戦→保存再起動。','各肖像・能力・名前・CPU ID/戦術・舞台/結果一致、前回のみ保持、favoriteやunlock無し、random再現、cancel変更なし。','Windows CI+Win11 physical',[vis])
add('E-VIS-SCREEN','全30画面・表示/配色/焦点',['A-F08','A-F09','A-F19','UI-012','UI-017','TEST-050'],'30画面×144 viewport fixture（6解像度×4OS倍率×3文字倍率×2zoom）/15配色、正常/軽減/欠損/無音。','実ビューport計測・screenshot、全領域矩形/HUD/文字/色、モーダル背景非操作、縮尺不足安全停止・復帰。','旧Q：各盤面幅≥120dip/セル20、48×48ボタン・8間隔、意図しない重なり0、文字4.5:1/UI3:1、200%欠落0。安全停止をプレイ合格に数えない。','Windows CI mock sizes + Win11 physical DPI representative',[vis,'../QUALITY_CRITERIA.md'])
add('E-VIS-STAGE','7舞台21層・全背景・Bテーマ',['A-F08','A-F20','A-F19','IMG-036','IMG-037'],'7舞台×3層、30 screen背景、ユーザー背景/テーマ・各欠損/静止/元に戻す。','選択→preview→適用→再始動→復元、Bのみ標準、遠景/中景/前景/HUD安全域、missing fallback、各章B名称。','層順・素材ID・Bの色/背景テーマ一致、盤面や操作/字幕を遮らない、失敗は代替・旧保存維持。','Windows CI+Win11 physical',[vis,media])
add('E-VIS-PIECE','5色×16マスク・10核',['A-F07','A-F32','IMG-030','IMG-031','IMG-032','IMG-033'],'visual masks80/cores10（中心2,6・各方向）＋壁/斜め/隠し/異色/消去後/ちぎり/活動組・NEXT、差替/軽減。','論理mask D→C方向集合で変換、PNG画像比較・枠/色/記号、90msつぶれ/120ms復帰、各状態tick/hash比較。','80/80正方向asset、10/10質量マーカー/1占有、隣接更新/非連結正、演出で論理時間/乱数/得点差0。','node+Windows CI',[vis,rule])
add('E-VIS-TITLE','タイトル導入・ロゴ・待機',['A-F06','A-F09','A-F19','UI-011','IMG-034'],'0,.25,.4,.8,.9,1.5,2s,8s、skip/連打/復帰/焦点/無音/軽減/欠損。','初回タイムスタンプ/スクショ、導入中決定→skipのみ→明示次操作、離脱後戻り、別seedとtick比較。','2秒導入・8秒待機、入力初回可、二重開始0、背景/ロゴ/キャラ層、軽減静止、論理乱数不変。','Windows CI+Win11 physical',[vis])
add('E-VIS-EVENT','18演出・60固有反応',['A-F05','A-F06','A-F07','A-F09','A-F17','A-F18','A-F19','A-F32','IMG-035'],'18イベント、60キャラ反応×player/CPU、正常/無音/軽減/欠損/複数同tick/離脱、generation変更。','各event trigger→時間/層/表情/字幕と素材ID、複数イベント・pause・再入場・音残留・不成立を比較。','発生sequence1回、旧session残留0、対象キャラ・反応一致、能力/合体の不可理由/予告/数値可読、論理不変。','Windows CI+Win11 physical',[vis])
add('E-AUDIO-VOICE','声72・キャラBGM6・字幕/モノラル',['A-F18','A-F27','A-F05','A-F19','AUDIO-029','AUDIO-026','AUDIO-024'],'voice72×音量0/50/100、BGM6×2周、字幕標準/大・mono、標準/欠損/差替。','イベント一致・音声出力採取・波形/耳・字幕・mute・切替、voice1枠/前景4/BGM1、試聴・画面離脱。','全ボイスID/話者/字幕、音声1/4/1上限、独立ゲイン・mute0・モノラル両ch一致、2周クリック/隙間なし、欠損有意味字幕。','Windows CI+Win11 physical',[vis,media,'../QUALITY_CRITERIA.md'])
add('E-AUDIO-CHAIN','連鎖1〜39・新規SEと同期',['A-F09','A-F07','A-F32','AUDIO-019','AUDIO-020','AUDIO-022','AUDIO-023'],'1〜19×5回物理95、20〜39は合成event注入×5（実到達主張なし）、12追加SE・旧11通常SE・BGM3。','消去tick/最初描画/実音開始・audioID・音量・優先枠、差替・無音・UI復帰。','p95≤80ms/max≤150ms、段1回、20+SE19/真段数、時刻不変、音4/BGM1、0余計な発音、全部の旧テスト保持。','node+Windows CI+Win11 physical',[vis,'../QUALITY_CRITERIA.md'])
# Input/Storage/Release
add('E-INPUT-ALL','16アクション・捕捉/切断/再接続',['A-F31','A-F17','A-F32','A-F02','INPUT-038','INPUT-039','INPUT-040','INPUT-041','INPUT-043'],'旧10＋追加6、keyboard/default/custom/pad標準/非標準 USB/BT、DAS10/ARR3、0.499/0.5/0.4/0.399、複数台/NaN欠損、focus。','ゲーム/menu/capture/file分離、100回新規応答、長押し/同時/解除/回転・中立、旧割当衝突補完・M2開始拒否、デバイス選択/再起動。','16/16有効操作、既存入力閾値維持、誤入力/自動再開/重複0、非標準は手動案内、物理機器不足BLOCKED。','Win11 physical+node mocks',['../design-20261218/control.json','../CONTROL_SPEC.md','../QUALITY_CRITERIA.md'])
add('E-STORE-ASSET','92ID個別・一括置換・欠損',['A-F20','A-F18','A-F27','A-F26','A-F10','IMG-033','AUDIO-021','AUDIO-025','AUDIO-028','SET-045'],'92assetCases（38旧+54候補）×valid/cancel/apply/restart/reset/invalid、media files、全64MiB下限/境界/超過、実復号。','許可ID/MIME/decoded dims-duration/bytes、preview→取消/適用→commit→restart→個別初期化、旧Blob SHA比較; 全92実物準備後検査。','旧38すべて+新54仕様枠、個別キャンセル/異常は旧hash維持、上限/未知拒否、対象外無変更、p95≤2s/最大BGM5s/64MiB≤10s。','Windows CI+Win11 physical',[vis,media,'../design-20261218/storage.json','../ASSET_REPLACEMENT_SPEC.md'])
add('E-STORE-SCHEMA','10記録分類・移行/中断/復帰',['A-F10','A-F23','A-F26','A-F30','A-F31','SET-044','SET-046'],'meta/settings/record/stats/history/replay/story/resume/problem/asset、schema0/1/2/未知/壊れ、abort/blocked/versionchange/epoch競合; 単独・練習・課題。','旧実DB fixture→再起動→原子移行、旧38+スコア比較、新キー設定の対象別初期化、保存不明10秒→DB再取得、再開論理hash。','旧正常値/Blob不変、未知版read-only、成功1commit、異常旧設定維持、CPU途中復元無し、入力中立で明示復帰。','Windows CI+Win11 physical',['../design-20261218/storage.json','../test_data/storage-restart-results.json',media,'storage-fixtures.json'])
add('E-STORE-BACKUP','バックアップ輸出入・破損/パス・容量',['A-F26','SET-047','SET-048','A-F23','A-F30'],'manifest version1/schema2、許可key・strict base64、bytes/hash、任意パス/危険プロパティ/重複/不整合/未知版/112MiB±1、16MiB/2MiB境界。','独立profileで全/分類別export→validate→確認→1transaction→restart、hash不一致/abort/容量超→拒否、epoch/旧状態比較。','適用許可カテゴリのみ変化、未知/悪性/破損拒否、パス越境/外部送信/自動消去/部分更新0、旧状態保持。','node+Windows CI+Win11 physical',['../design-20261218/storage.json','../REPLAY_BACKUP_VALIDATION_SOURCE_RESEARCH_20261218.md',media,'storage-fixtures.json'])
add('E-WIN-PACK','Windows exe/オフライン/配布監査',['SHIP-056','SHIP-057','SHIP-058','SHIP-059','A-F31'],'Windows x64 package全ファイルSHA、fresh profile、切断ネット、破損1 asset、パス+日本語/空白、再起動、標準素材/音、README/権利一覧。','CIで実exe、Win11実PCでcold10/warm10・外部ブラウザ無し起動、ネット監視、再起動・設定/操作、正式配布は03。','ゲーム内容≤32MiB・初期読込≤3MiB、cold p95≤3s/warm≤1.5s、404/外部通信0、権利欠落0、署名有無正確、追加課金0。','Windows Server 2025+Win11 physical',['../../02/WINDOWS_DESKTOP_TARGET.md','../QUALITY_CRITERIA.md'])
add('E-WIN-SECURITY','Electron境界/ローカルデータ/セキュリティ',['SET-048','SHIP-056','SHIP-057','A-F26','A-F31'],'custom scheme allowlist、encoding traversal ../ %2e%2e、absolute path、unknown host、外部navigation/window.open/permissions、invalid range、CSP、renderer node access。','実exe capture protocol/status/header、拒否の副作用、window preferences/spec、データ独立profile、外部API・source map/test artifact混入点検。','禁止要求拒否・ファイル/ネット/権限漏えい0、contextIsolation true/sandbox true/nodeIntegration false、webSecurity維持、CSP、必要asset読込成功。','Windows CI+Win11 physical',['../../02/WINDOWS_DESKTOP_TARGET.md','../DEPLOY_PLAN.md'])
add('E-WIN-PERF','双方盤面/CPU/音素材の性能回帰',['A-F01','A-F08','A-F09','A-F16','A-F19','A-F31','TEST-050','TEST-051','TEST-055'],'旧60Hz通常・4thread4GiB低性能、両盤CPU強、最大連鎖・72声/差替/最大64MiB・100回変更。画面6解像度、DPI4種。','2min warmup、5min×3、fps/frametime/入力100回、process memory whole appとrenderer増分、音同期・試聴・保存、release再現。','旧Q全値維持：通常fps≥55/p95≤25ms、低性能≥30/≤50ms、入力soft以外p95≤50/max≤100ms・物理≤100ms(低性能≤150)、mem増分peak≤512MiB/restore≤256MiB/100操作増分≤32MiB、音同期等。','Win11 physical',['../QUALITY_CRITERIA.md',rule,vis])
add('E-EXCLUDE','ユーザー除外・混入防止',['A-F11','A-F24','UI-018','INPUT-042','A-F25','A-F28','A-F29','A-F30'],'オンライン/LAN・人対人/ローカル2人・大会/対戦表・お気に入り・協力/チーム/3人以上・多言語・解放・CPU途中復元・スマホ専用。','採否文書、UI/routes/保存キー/配布依存/素材/通信・記録確認のみ。非採用機能の肯定実行なし。','対象外の実装・UI・永続key・素材・ネット依存混入0。CPU/ランダム/前回/実績/章間/単独再開は別ケースで維持。','scope',['../APPROVED_SCOPE_RULE_TRACE_20261218.md','../design-20261218/feature-trace.json'],kind='negative only')
add('E-PLAN-TRACE','01-F/Gへの資料・テスト継承',['PLAN-060','PLAN-061','TEST-049','TEST-050','TEST-051','TEST-052','TEST-053','TEST-054','TEST-055'],'93要求・旧54ID・現在case・fixture・素材ID・固定版コード・環境・閾値・成果物を追跡。','全ID/参照/対象外混入/旧基準の保持・02制作計画へ引継ぎ。実行結果は別。','要求対応100%、欠落0、02/03停止を維持し01-F/Gで改訂PLAN。','scope',['../design-20261218/feature-trace.json','../FEATURE_CODE_APPLICATION_TRACE_20261218.json'])
# Requirement-specific legacy mapping plus new case IDs. Retain old 61 mappings and explicit full exclusion only.
newmap=collections.defaultdict(list)
for c in cases:
    for rid in c['requirements']:newmap[rid].append(c['id'])
# cover old specific features through legacy IDs; supplement adopted change areas via relevant groups.
extra={
 'AUDIO-027':['E-VIS-TITLE','E-AUDIO-VOICE'],'AUDIO-028':['E-STORE-ASSET'],'AUDIO-020':['E-AUDIO-CHAIN'],'AUDIO-026':['E-AUDIO-VOICE'],
 'IMG-036':['E-VIS-STAGE'],'IMG-037':['E-VIS-STAGE'],'UI-017':['E-VIS-SCREEN'],'RULE-001':['E-CPU-LEGAL'],'RULE-002':['E-CPU-LEGAL'],'RULE-003':['E-CPU-LEGAL'],'RULE-007':['E-VS-PAUSE'],'RULE-008':['E-CPU-BUDGET'],'RULE-009':['E-MODE-TRAIN'],'RULE-010':['E-VS-ATTACK'],'SHIP-057':['E-WIN-SECURITY'],
 'TEST-049':['E-FUSION-RESOLVE'],'TEST-052':['E-STORE-ASSET'],'TEST-053':['E-INPUT-ALL'],'TEST-054':['E-STORE-BACKUP']}
for k,v in extra.items():newmap[k]+=v
trace=[]
for r in ft['rows']:
    rid=r['id']; ids=list(dict.fromkeys(oldmap.get(rid,[])+newmap[rid]))
    excluded=r['scope'].startswith('対象外')
    # Full exclusions only non-adoption tests; preserve prior old mapping as historical instead of executing removed functions.
    if excluded: ids=list(dict.fromkeys([x for x in oldmap.get(rid,[]) if x in ['TC-C04','TC-U05']]+['E-EXCLUDE']))
    assert ids,(rid,r)
    trace.append({'id':rid,'name':r['name'],'scope':r['scope'],'excluded':excluded,'legacyTestIds':oldmap.get(rid,[]),'testIds':ids,'states':r['states'],'assetGroup':r['assetGroup'],'sourceRule':r['test']})
# Ensure new groups' requirement keys plus extra mappings align.
byid={x['id']:x for x in cases}
for r in trace:
    for cid in r['testIds']:
        if cid in byid and r['id'] not in byid[cid]['requirements']:byid[cid]['requirements'].append(r['id'])
legacy=[x['id'] for x in old['plans']]; new=[x['id'] for x in cases];allids=set(legacy+new)
assert len(set(legacy))==54 and len(set(new))==len(new) and len(trace)==93 and all(r['testIds'] and all(t in allids for t in r['testIds']) for r in trace)
write('case-extension.json',{'stage':'01-E','scope':'Additional executable specifications; product status unexecuted. Original 54 plans preserved unchanged in prior catalog; six conflicting current expectations overlaid.','legacyCatalog':'../test_data/EXECUTION_CASE_CATALOG.json','legacyIds':legacy,'legacyCurrentOverrides':legacyOverrides,'environmentDefinitions':{'node':'existing pinned Node22.16.0 + node:test; reference grid fixtures independent; product integration later','Windows CI':'packaged exe on Win Server 2025; Playwright pinned v1.57.0; not physical Windows11','Win11 physical':'Win11 x64 actual PC, USB/BT controllers, screen, audio loopback and recorded physical output, performance, IDB restart','scope':'source/config/legal/nonadoption checks only'},'plans':cases,'requirements':trace,'counts':{'legacy':54,'new':len(cases),'total':54+len(cases),'requirements':len(trace),'excluded':sum(r['excluded'] for r in trace),'productPass':0}})
print(json.dumps({'cases':len(cases),'legacy':54,'requirements':len(trace),'excluded':sum(r['excluded'] for r in trace),'screen':len(screen),'masks':len(maskrows),'cores':len(cores),'characters':len(characters),'voice':len(voice),'viewports':len(viewports),'assetCases':len(asset),'media':len(files)},ensure_ascii=False))
