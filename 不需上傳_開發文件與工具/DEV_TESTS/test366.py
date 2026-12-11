from pathlib import Path
import re,json,hashlib,base64
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[2]
s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s)
hook=r'''window.T366={init(custom=false){let s=fresh(0);s.extra=ensureExtra(s);s.extra.profile357={gender:'boy',color:0,name:'小晶'};s.party[0].pp=[7,3,2,4];if(custom){let m=s.party[0],k=manualKeys.find(k=>compatible(m,k)&&!TM[k].badge);m.custom=[null,k,null,null];m.pp[1]=Math.min(3,TM[k].pp)}load(s);closeUI();return this.state()},state(){let m=S.party[0],q=inspect341(raw28);return {order:moveOrder366(m),stored:q.party[0].order366||null,pp:m.pp.slice(),custom:m.custom||null,names:moves(m).map(v=>v.name),usable:[0,1,2,3].map(i=>usable(m,i)),cash:S.cash,bag:S.bag,raw:raw28,valid:ledgerCheck342(q),failed:saveFailed28}},detail(){detail(0)},reload(){load(inspect341(raw28));closeUI();return this.state()},fail(mirror=false){let old=localStorage.setItem;localStorage.setItem=function(k,v){if(k===(mirror?backupKeys341.latest:KEY))throw Error('simulated quota');return old.call(this,k,v)};window.undo366=()=>localStorage.setItem=old},retry(){return commit28()},battle(){battle={pi:0,kind:'wild',enemies:[mon(6,2)],ei:0,turn:0};prepare29(battle);fightMenu()},loadOld(raw){load(inspect341(raw));closeUI();return this.state()},checkBad(){let q=inspect341(raw28);q.party[0].order366=[0,0,2,3];return !valid(q)},manual(){let m=S.party[0],k=manualKeys.find(k=>compatible(m,k)&&!(m.custom||[]).includes(k)&&!TM[k].badge);manualSlots(0,k,()=>detail(0),()=>detail(0))},swap(){return swapMoves366(0,0,1)}};'''
s=s.replace("wake343();document.addEventListener('visibilitychange'",hook+"\nwake343();document.addEventListener('visibilitychange'",1)
setup="Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});"
s=s.replace('<script>','<script>'+setup+'</script><script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(4000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);ev=p.evaluate
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 st=lambda:ev('T366.state()');btn=lambda:p.locator('#panel .choices button');click=lambda t:btn().filter(has_text=t).first.click()
 for custom in (False,True):
  a=ev('T366.init('+str(custom).lower()+')');ev('T366.detail()');click('招式排序');btn().nth(0).click();btn().nth(3).click();z=st();assert z['order']==[3,1,2,0] and z['stored']==z['order'] and z['valid'];assert all(z[k]==a[k] for k in ['pp','custom','names','usable','cash','bag']),z
  ev('T366.reload()');assert st()['order']==z['order'];ev('T366.detail()');click('招式排序');
  for w in [360,768,1280]:
   p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#panel").scrollWidth<=document.querySelector("#panel").clientWidth+1')
  ev('T366.manual()');assert btn().nth(0).inner_text().startswith(a['names'][3]);ev('T366.battle()');assert btn().nth(0).is_disabled() and btn().nth(0).inner_text().startswith(a['names'][3]);assert btn().nth(3).inner_text().startswith(a['names'][0]);assert not ev('T366.swap()');print('UI swap, persistent order, PP/custom/lock preserved, manual and battle ordering PASS',custom,flush=True)
  # reset fixture via fresh load after test-only battle
  ev('T366.init()')
 a=ev('T366.init()');ev('T366.detail()');click('招式排序');btn().nth(0).click();ev('T366.fail()');btn().nth(1).click();z=st();assert z['order']==a['order'] and z['raw']==a['raw'] and z['valid'];ev('undo366()');assert ev('T366.retry()');ev('T366.detail()');click('招式排序');btn().nth(0).click();ev('T366.fail(true)');btn().nth(1).click();z=st();assert z['order']==[1,0,2,3] and z['valid'];ev('undo366()');assert ev('T366.checkBad()');print('main failure rollback, mirror failure preserves commit, malformed order rejected PASS',flush=True)
 assert not errs,errs
 # Create a genuine V3.6.5 encrypted snapshot when the previous package is available.
 prev=root.parent/'crystal-mist-v3.6.5'/'index.html'
 if prev.exists():
  old=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',prev.read_text());old=old.replace("wake343();document.addEventListener('visibilitychange'","window.oldFixture=()=>{let s=fresh(0);s.extra=ensureExtra(s);s.extra.profile357={gender:'boy',color:0,name:'小晶'};s.party[0].pp=[7,3,2,4];load(s);return raw28};\nwake343();document.addEventListener('visibilitychange'",1);old=old.replace('<script>','<script>'+setup+'</script><script>',1);q=b.new_page();q.set_content(old);raw=q.evaluate('oldFixture()');q.close();p2=b.new_page();p2.set_content(s);z=p2.evaluate('r=>T366.loadOld(r)',raw);assert z['valid'] and z['order']==[0,1,2,3] and z['stored'] is None and z['pp']==[7,3,2,4];print('actual V3.6.5 encrypted save migration PASS',flush=True)
 else: print('previous package absent: cross-version fixture skipped',flush=True)
 b.close()
