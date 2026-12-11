from pathlib import Path
from playwright.sync_api import sync_playwright
import re,hashlib,base64,json
root=Path(__file__).resolve().parents[2];s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s)
hook=r'''window.T368={init(badges=[]){let s=fresh(0);s.extra=ensureExtra(s);s.extra.profile357={gender:'boy',color:0,name:'小晶'};s.badges=badges;load(s);closeUI();return commit28()},menu(){menu()},puzzle(){resonanceMenu368()},state(){return {cash:S.cash,mask:S.extra.resonance368||0,raw:raw28,valid:ledgerCheck342(inspect341(raw28)),failed:saveFailed28,bag:{...S.bag},count:resCount368()}},plans(){return Array.from({length:12},(_,i)=>{let n=i<4?3:4,p=resPlan368(i);return {n,p,b:resBoard368(n,p),solved:p.reduce((a,j)=>a^resMask368(n,j),resBoard368(n,p))}})},bad(){let q=inspect341(raw28);q.extra.resonance368=4096;return !valid(q)},reload(){load(inspect341(raw28));closeUI()},fail(mirror=false){let old=localStorage.setItem;localStorage.setItem=function(k,v){if(k===(mirror?backupKeys341.latest:KEY))throw Error('simulated quota');return old.call(this,k,v)};window.undo368=()=>localStorage.setItem=old},retry(){return commit28()},locale(id){return setLocale361(id)}};'''
s=s.replace("wake343();document.addEventListener('visibilitychange'",hook+"\nwake343();document.addEventListener('visibilitychange'",1)
s=s.replace('<script>',"<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});window.fetch=async u=>({ok:true,text:async()=>JSON.stringify(("+json.dumps({f.stem:json.loads(f.read_text()) for f in (root/'lang').glob('*.json')},ensure_ascii=False)+")[String(u).split('/').pop().replace('.json','')]||{})});</script><script>",1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(4000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);ev=p.evaluate
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 st=lambda:ev('T368.state()');click=lambda x:p.locator('#panel .choices button').filter(has_text=x).first.click();tiles=p.locator('#panel .resTile368')
 ev('T368.init()');a=st();ev('T368.menu()');click('晶石共鳴');assert p.locator('#panel .choices button').nth(4).is_disabled();assert not p.locator('#panel .choices button').nth(3).is_disabled();click('01 ·');click('顯示提示');assert 'B2' in p.locator('#panel p').inner_text();assert st()['raw']==a['raw'];tiles.nth(4).click();z=st();assert z['cash']==a['cash']+100 and z['mask']==1 and z['valid'];click('繼續');click('01 ·');tiles.nth(4).click();assert st()['cash']==z['cash'];ev('T368.reload()');assert st()['mask']==1 and st()['valid'];print('UI first solve, hint, no intermediate asset write, replay, reload, gates PASS',flush=True)
 plans=ev('T368.plans()');assert all(x['b']!=(1<<(x['n']**2))-1 and x['solved']==(1<<(x['n']**2))-1 for x in plans);assert len({(x['n'],x['b']) for x in plans})==12
 ev('T368.init([1,2,3,4])');a=st();ev('T368.puzzle()');
 for i,q in enumerate(plans):
  p.locator('#panel .choices button').nth(i).click()
  for j in q['p']:tiles.nth(j).click()
  click('繼續')
 z=st();assert z['mask']==4095 and z['cash']==a['cash']+sum(100+25*i for i in range(12)) and z['valid'];print('all 12 distinct solvable stages through actual UI; total rewards exact PASS',flush=True)
 click('隨機練習 4×4');a=st()
 for _ in range(20):
  click('顯示提示');q=p.locator('#panel p').inner_text();m=re.search(r'建議點選 ([A-D])([1-4])',q);assert m,q;tiles.nth((int(m[2])-1)*4+ord(m[1])-65).click()
  if not tiles.count():break
 assert not tiles.count() and st()['raw']==a['raw'];print('random practice solvable, no reward PASS',flush=True)
 ev('T368.init()');ev('T368.puzzle()');click('01 ·');a=st();ev('T368.fail()');tiles.nth(4).click();z=st();assert z['cash']==a['cash'] and z['mask']==0 and z['raw']==a['raw'];ev('undo368()');assert ev('T368.retry()');ev('T368.puzzle()');click('01 ·');ev('T368.fail(true)');tiles.nth(4).click();z=st();assert z['cash']==a['cash']+100 and z['mask']==1 and z['valid'];ev('undo368()');assert ev('T368.bad()');print('main failure rollback, mirror failure commit, invalid mask rejected PASS',flush=True)
 ev('T368.puzzle()');click('02 ·');
 for loc in ['en','ja','zh-Hans','zh-Hant']:
  assert ev(f'T368.locale({json.dumps(loc)})')
  for w in [360,768,1280]:
   p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#panel").scrollWidth<=document.querySelector("#panel").clientWidth+1')
 print('four locale switches, three widths PASS',flush=True);assert not errs,errs;b.close()
