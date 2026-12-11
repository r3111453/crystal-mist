from pathlib import Path
from playwright.sync_api import sync_playwright
from email.utils import formatdate
import re,json
root=Path(__file__).resolve().parents[2]; original=(root/'index.html').read_text();s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',original)
hook=r'''window.T359={init(){let s=fresh(0);s.badges=[1];s.cash=10000;s.extra=ensureExtra(s);s.extra.profile357={gender:'boy',color:0,name:'小晶'};load(s);closeUI();return this.state()},state(){let r=localStorage.getItem(KEY),v=r?inspect341(r):null;return {raw:r,mirror:localStorage.getItem(backupKeys341.latest),x:v&&v.x,steps:v&&v.steps,cash:v&&v.cash,current:S&&S.x,liveSteps:S&&S.steps,valid:v&&ledgerCheck342(v)}},move(){return ledgerScope342('test move',()=>{S.x=S.x===7?8:7;S.steps++;})},fail(which){let old=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===(which==='main'?KEY:backupKeys341.latest))throw Error('simulated quota');return old.call(this,k,v)};window.undo359=()=>Storage.prototype.setItem=old},missing(){localStorage.removeItem(backupKeys341.latest)},conflict(){localStorage.setItem(KEY,raw28+'x')},battle(){battle={kind:'wild'}},preview(){auto32={preview:{}}},clearBattle(){battle=null;auto32=null},title(){startTitle()}};'''
s=s.replace("wake343();document.addEventListener('visibilitychange',()=>{held=null;",hook+"\nwake343();document.addEventListener('visibilitychange',()=>{held=null;",1)
v=json.loads((root/'version.json').read_text());v['version']='3.7.1';v['notes']=['更新測試'];v=json.dumps(v,ensure_ascii=False)
s=s.replace('  flushNotice();\n  document.addEventListener', '  flushNotice();\n  window.offer359=()=>offer({version:"3.7.1",notes:["更新測試"]},true);\n  document.addEventListener',1)
s=s.replace('location.replace(url.href)','window.nav359=url.href')
s=s.replace('<script>',"<script>for(let k of ['localStorage','sessionStorage'])Object.defineProperty(window,k,{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
s=s.replace('let old=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v)','let old=localStorage.setItem;localStorage.setItem=function(k,v)').replace('Storage.prototype.setItem=old','localStorage.setItem=old')
s=s.replace('new URL(location.href)','new URL("https://test.invalid/")')
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 def setup():
  p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(3500);requests=[]
  p.set_content(s);p.evaluate('offer359()');p.locator('#updateApply').wait_for(state='visible');return p,requests
 def click(p):p.locator('#updateApply').click()
 p,r=setup();a=p.evaluate('T359.init()');p.evaluate('T359.move()');pre=p.evaluate('T359.state()');assert pre['steps']!=pre['liveSteps'];click(p);assert p.evaluate('!!window.nav359');assert p.evaluate('JSON.parse(sessionStorage.getItem("crystalMist.updateResume370")).nonce===new URL(window.nav359).searchParams.get("_update")');q=p.evaluate('T359.state()');assert q['steps']==pre['liveSteps'] and q['x']==pre['current'] and q['raw']==q['mirror'] and q['valid'];print('navigation gate and simulated localStorage persisted latest unsaved position/steps, mirror equal PASS',flush=True);p.close()
 for which in ('main','mirror'):
  p,r=setup();p.evaluate('T359.init()');p.evaluate('T359.move()');p.evaluate(f'T359.fail({json.dumps(which)})');click(p);assert '已取消更新' in p.locator('#updateTitle').inner_text();assert not p.evaluate('!!window.nav359');assert p.evaluate('sessionStorage.getItem("crystalMist.updateResume370")===null');z=p.evaluate('T359.state()');assert z['valid'];p.evaluate('undo359()');click(p);assert p.evaluate('!!window.nav359');z=p.evaluate('T359.state()');assert z['raw']==z['mirror'] and z['valid'];print(which,'failure blocks navigation instruction; retry succeeds PASS',flush=True);p.close()
 p,r=setup();p.evaluate('T359.init()');p.evaluate('T359.missing()');p.evaluate('T359.title()');click(p);assert p.evaluate('!!window.nav359');z=p.evaluate('T359.state()');assert z['raw']==z['mirror'];print('title with missing mirror repaired PASS',flush=True);p.close()
 p,r=setup();p.evaluate('T359.init()');p.evaluate('T359.conflict()');click(p);assert '已取消更新' in p.locator('#updateTitle').inner_text() and not p.evaluate('!!window.nav359');print('storage conflict blocked PASS',flush=True);p.close()
 for action in ['battle','preview']:
  p,r=setup();p.evaluate('T359.init()');p.evaluate(f'T359.{action}()');click(p);assert '完成戰鬥' in p.locator('#updateTitle').inner_text() and not p.evaluate('!!window.nav359');print(action,'blocked PASS',flush=True);p.close()
 p,r=setup();p.evaluate('document.querySelector("#updateApply").click()');assert not p.evaluate('!!window.nav359');click(p);assert p.evaluate('!!window.nav359');print('synthetic click blocked, empty title update allowed PASS',flush=True);p.close();b.close()
