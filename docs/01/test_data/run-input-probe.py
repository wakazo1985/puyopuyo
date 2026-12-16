"""工程01-D/01-E 入力API調査。ゲーム本体は含まない。
Usage: python run-input-probe.py --output input-probe-results.json
Requires: playwright (Python), Chromium installed locally.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path
from playwright.sync_api import sync_playwright

HTML = '''<!doctype html><html lang="ja"><meta charset="utf-8"><title>01-D input probe</title>
<style>#board { width:320px; height:180px; border:1px solid; } #touch-left {touch-action:none;user-select:none;width:96px;height:72px}</style>
<main id="board" tabindex="0">keyboard capture target</main><input id="editor" aria-label="text editor"><button id="touch-left">left</button>
<script>
const keys = {ArrowLeft:'left',ArrowRight:'right',ArrowDown:'down',KeyZ:'rotate_ccw',KeyX:'rotate_cw',Escape:'pause'};
const held=new Set(), touches=new Map(), events=[];
const isEditor = el => el && (el.isContentEditable || ['INPUT','TEXTAREA','SELECT'].includes(el.tagName));
document.addEventListener('keydown', e=>{
  if(isEditor(e.target)) return;
  const action=keys[e.code]; if(!action)return;
  e.preventDefault(); held.add(action);
  events.push({type:'keydown',code:e.code,key:e.key,action,repeat:e.repeat,prevented:e.defaultPrevented});
});
document.addEventListener('keyup', e=>{
  const action=keys[e.code]; if(!action)return;
  held.delete(action); if(isEditor(e.target))return; events.push({type:'keyup',code:e.code,action});
});
function clear(){held.clear();touches.clear();events.push({type:'reset'});}
window.addEventListener('blur', clear);
document.addEventListener('visibilitychange',()=>{if(document.hidden)clear()});
const btn=document.querySelector('#touch-left');
btn.addEventListener('pointerdown',e=>{e.preventDefault(); touches.set(e.pointerId,e.pointerType);events.push({type:'pointerdown',pointerId:e.pointerId,pointerType:e.pointerType});});
for (const name of ['pointerup','pointercancel']) btn.addEventListener(name,e=>{
  touches.delete(e.pointerId);events.push({type:name,pointerId:e.pointerId,pointerType:e.pointerType});
});
window.inputProbe={snapshot:()=>({held:[...held],touches:[...touches.entries()],events:events.slice()}), reset:()=>{held.clear();touches.clear();events.length=0}};
</script></html>'''


def run(chromium):
    cases = {}
    def check(case_id, condition, observed, note=''):
        cases[case_id] = {'pass': bool(condition), 'observed': observed, 'note': note}

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, executable_path=chromium, args=['--no-sandbox'])
        context = browser.new_context(has_touch=True, viewport={'width':390,'height':844})
        page = context.new_page()
        errors=[]
        page.on('pageerror', lambda err: errors.append(str(err)))
        page.set_content(HTML, wait_until='load')  # about:blank origin; no network/navigation required
        snap=lambda:page.evaluate('inputProbe.snapshot()')
        reset=lambda:page.evaluate('inputProbe.reset()')
        page.locator('#board').focus()
        page.keyboard.down('ArrowLeft')
        s=snap(); k=s['events'][-1]
        check('K01_left_keydown',k['type']=='keydown' and k['code']=='ArrowLeft' and k['prevented'] and 'left' in s['held'],k)
        page.keyboard.up('ArrowLeft');s=snap()
        check('K02_left_keyup', 'left' not in s['held'] and s['events'][-1]['type']=='keyup',s['events'][-1])
        for key, action, name in [('z','rotate_ccw','K03_rotate_ccw'),('x','rotate_cw','K04_rotate_cw')]:
            reset();page.keyboard.down(key);s=snap();check(name,action in s['held'] and s['events'][-1]['action']==action,s['events'][-1]);page.keyboard.up(key)
        reset();page.keyboard.down('ArrowRight');page.keyboard.down('ArrowDown');s=snap()
        check('K05_simultaneous','right' in s['held'] and 'down' in s['held'],s['held'])
        page.keyboard.up('ArrowRight');s=snap()
        check('K06_independent_release',s['held']==['down'],s['held']);page.keyboard.up('ArrowDown')
        reset();page.keyboard.down('ArrowLeft');page.keyboard.down('ArrowLeft');s=snap();ds=[e for e in s['events'] if e['type']=='keydown']
        check('K07_repeat_flag',len(ds)==2 and ds[0]['repeat'] is False and ds[1]['repeat'] is True,ds,'Playwright二度目のkeyDown。OS物理長押し間隔は未測定。');page.keyboard.up('ArrowLeft')
        reset();page.keyboard.press('Escape');s=snap()
        check('K08_pause_escape',any(e.get('action')=='pause' for e in s['events']),s['events'])
        reset();page.locator('#editor').focus();page.keyboard.type('zx');s=snap()
        check('K09_editor_exclusion',not s['events'] and not s['held'] and page.locator('#editor').input_value()=='zx',{'events':s['events'],'text':page.locator('#editor').input_value()})
        reset();page.locator('#board').focus();page.keyboard.down('ArrowLeft');page.evaluate("window.dispatchEvent(new Event('blur'))");s=snap()
        check('K10_blur_cleanup',not s['held'] and s['events'][-1]['type']=='reset',s['events'][-1],'blur はJavaScriptで合成。実タブ切替試験ではない。');page.keyboard.up('ArrowLeft')
        reset();page.locator('#touch-left').tap();s=snap();ts=[e for e in s['events'] if e['type'].startswith('pointer')]
        check('T01_touch_tap',len(ts)>=2 and ts[0]['type']=='pointerdown' and ts[0]['pointerType']=='touch' and any(e['type']=='pointerup' and e['pointerType']=='touch' for e in ts) and not s['touches'],ts,'Playwrightのタッチ画面エミュレーション。実スマートフォンではない。')
        reset();page.evaluate("""() => {let b=document.querySelector('#touch-left');b.dispatchEvent(new PointerEvent('pointerdown',{pointerId:97,pointerType:'touch',bubbles:true,cancelable:true}));b.dispatchEvent(new PointerEvent('pointercancel',{pointerId:97,pointerType:'touch',bubbles:true}));}""");s=snap()
        check('T02_pointercancel_cleanup',not s['touches'] and [e['type'] for e in s['events']]==['pointerdown','pointercancel'],s['events'],'pointercancel はJavaScript合成。端末の自発的取消は未測定。')
        gamepads=page.evaluate("typeof navigator.getGamepads === 'function' ? Array.from(navigator.getGamepads()).filter(Boolean).length : null")
        check('G01_api_exposed',gamepads is not None,{'api_exists':gamepads is not None,'connected_gamepads':gamepads},'ゲームパッド実機接続・ボタン動作は未検証。')
        result = {
            'phase':'01', 'tasks':['01-D 画面・操作・ユーザー設定の全調査','01-E 検証資料・公開環境・非機能要件を集める'],
            'date_utc':datetime.now(timezone.utc).isoformat(), 'scope':'Input Web API research only; not game implementation or device certification',
            'browser':{'engine':'Chromium','version':browser.version,'headless':True,'executable':chromium,'viewport':'390x844 emulated touch'},
            'navigation':'page.set_content on about:blank (opaque origin)',
            'case_count':len(cases),'passed':sum(v['pass'] for v in cases.values()),'failed':[k for k,v in cases.items() if not v['pass']],
            'cases':cases,'page_errors':errors,
            'limitations':['No physical smartphone or gamepad used','Browser storage and origin persistence NOT tested','OS-level key repeat timing and browser cross-compatibility NOT measured']
        }
        browser.close()
        return result

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--chromium',default='/usr/bin/chromium');parser.add_argument('--output',default='')
    args=parser.parse_args();result=run(args.chromium)
    data=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output:Path(args.output).write_text(data,encoding='utf-8')
    print(data)
    if result['failed'] or result['page_errors']:raise SystemExit(1)
