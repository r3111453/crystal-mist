from pathlib import Path
from playwright.sync_api import sync_playwright
from email.utils import formatdate
from datetime import datetime
import re, json, zipfile, hashlib, base64
root=Path(__file__).resolve().parents[2]; raw=(root/'index.html').read_text()
assert all(base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() in raw for x in re.findall(r'<script>(.*?)</script>',raw,re.S))
base=(Path(__file__).parent/'test365bg.py').read_text(); hook=re.search(r"hook=r'''(.*?)'''",base,re.S)[1]
extra=r'''let frames420=0;const oldFrame420=autoFrame323;autoFrame323=function(...x){frames420++;return oldFrame420(...x)};let renders394=0;const countRender394=refresh;refresh=function(){renders394++;return countRender394()};window.T394={state(){let a=auto32;return {...window.T.state(),renders:renders394,enabled:bgPref394(),bg:bgActive394(),timer:timer343!==null,clock:clockNow291(),preview:!!(a&&a.preview),quiet:bgQuiet420(),quietReplay:!!(a&&a.quietReplay420),frames:frames420,due:a&&a.due-performance.now(),quest:S.extra.quests.includes('berryGift394'),berry:S.bag.berry,freeUsed:S.extra.login367&&S.extra.login367.used,online:navigator.onLine}},setPref(v){localStorage.setItem(bgKey394,v?'1':'0')},claim(){return claimLogin367()},offline(v){Object.defineProperty(navigator,'onLine',{configurable:true,get:()=>!v});window.dispatchEvent(new Event(v?'offline':'online'))},ready(){if(!auto32)return false;auto32.phase='roam';auto32.path=[];auto32.nextFight=0;auto32.due=0;return true},clearClock(){anchor291=null;if(auto32){auto32.due=0;auto32.clockWait353=0}},freeze(){document.dispatchEvent(new Event('freeze'))},berry(){return ledgerScope342('fixture berry',()=>{go('r1',15,11);let n=map.npcs.find(n=>n.action==='berryGift394');if(!n)throw Error('missing berry NPC');let d=dirs343.findIndex(d=>walkable32(map,n.x-d[0],n.y-d[1]));let f=dirs343[d];S.x=n.x-f[0];S.y=n.y-f[1];S.dir=d;closeUI();commit28();return {x:n.x,y:n.y}})},gift(){let n=map.npcs.find(n=>n.action==='berryGift394');return ledgerScope342('fixture gift',()=>interact(n))},close(){closeUI()},fail(){let old=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k===KEY)throw Error('test fail');return old.call(this,k,v)};window.undo394=()=>Storage.prototype.setItem=old},retry(){return commit28()},reload(r){localStorage.setItem(KEY,r);raw28=r;let s=inspect341(r);load(s);closeUI();return this.state()}};'''
version=json.loads((root/'version.json').read_text());when=datetime.fromisoformat('2026-12-11T13:00:10+08:00').timestamp();date=formatdate(when,usegmt=True)
pre="""<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});window.requests394=[];window.XMLHttpRequest=class {open(m,u){this.url=u}setRequestHeader(){} getResponseHeader(k){return k==='Date'?DATE:null}send(){window.requests394.push(this.url);this.status=200;this.responseText=JSON.stringify(VERSION);setTimeout(()=>this.onload(),20)}};</script>""".replace('DATE',json.dumps(date)).replace('VERSION',json.dumps(version,ensure_ascii=False))
def html(s,h):
 s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s).replace("wake343();document.addEventListener('visibilitychange'",h+"\nwake343();document.addEventListener('visibilitychange'",1)
 s=s.replace("location.protocol!=='https:'","false").replace("ONLINE=/^https?:$/.test(location.protocol)","ONLINE=true").replace('let old=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v)','let old=localStorage.setItem;localStorage.setItem=function(k,v)').replace('Storage.prototype.setItem=old','localStorage.setItem=old')
 return s.replace('<script>',pre+'<script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});err=[];requests=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_default_timeout(6000)
 p.set_content(html(raw,hook+extra));p.wait_for_timeout(350)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 ev=p.evaluate;st=lambda:ev('T394.state()')
 click=lambda t:p.locator('#panel button').filter(has_text=t).first.click()
 def init():ev('T.init()');ev('T.clock()')
 def menu():ev("document.getElementById('updateNotice').classList.add('hidden')");p.locator('#menuBtn').click();click('自動野外訓練')
 def launch():menu();click('開始可見自動訓練');assert st()['auto']=='paid',st()
 init();assert not st()['enabled'];menu();click('開啟背景運行');assert st()['enabled'];click('開始可見自動訓練');assert st()['bg'];ev('T394.ready()');ev('T.hidden(true)');a=st();p.wait_for_timeout(3400);z=st();assert z['used']==a['used']+1 and z['cash']==a['cash']-40 and z['valid'] and z['renders']==a['renders'] and z['runs']>a['runs'],(a,z);assert not z['preview'] and z['quietReplay'] and not z['paused'] and z['frames']==a['frames'];print('opt-in hidden scheduler: exactly one paid settlement, zero replay snapshots, no render, valid save PASS',flush=True)
 # Complete replay in the test harness, then stale clock requests via real HTTPS XHR mock.
 for i in range(150):
  if not st()['preview'] and not st()['quietReplay']:break
  ev('T.force()')
 assert not st()['preview'];n=ev("requests394.length");ev('T394.clearClock()');ev('T.force()');p.wait_for_timeout(500);assert ev("requests394.length")==n; p.wait_for_timeout(15000);assert ev("requests394.length")>n and st()['clock'] is not None and st()['valid'],(requests,st());print('hidden on-demand mocked HTTPS clock sync waits for shared cooldown and recovers PASS',flush=True)
 ev('T394.freeze()');a=st();p.wait_for_timeout(1300);z=st();assert z['paused'] and not z['timer'] and z['runs']==a['runs'] and z['used']==a['used'];ev('T.hidden(false)');ev('T.clock()');assert st()['auto']=='paid' and not st()['paused'];ev('T.stop()');print('freeze cancels timer; foreground resumes; no backfill PASS',flush=True)
 init();assert ev('T394.claim()');launch();ev('T394.ready()');ev('T.hidden(true)');a=st();p.wait_for_timeout(3400);z=st();assert z['freeUsed']==a['freeUsed']+1 and z['cash']==a['cash'] and z['used']==a['used'] and z['valid'];print('daily free slot used before paid, no cash debit in background PASS',flush=True)
 for i in range(150):
  if not st()['preview'] and not st()['quietReplay']:break
  ev('T.force()')
 assert not st()['preview'];ev('T394.offline(true)');ev('T394.ready()');a=st();p.wait_for_timeout(3400);z=st();assert z['cash']==a['cash'] and z['freeUsed']==a['freeUsed'] and z['clock'] is None;ev('T.hidden(false)');ev('T394.offline(false)');ev('T.stop()');print('offline background stops new settlements PASS',flush=True)
 init();launch();ev('T394.ready()');ev("window.dispatchEvent(new Event('blur'))");a=st();assert a['quiet'];p.wait_for_timeout(3400);z=st();assert z['quietReplay'] and z['frames']==a['frames'] and z['renders']==a['renders'] and z['used']==a['used']+1,(a,z);ev("window.dispatchEvent(new Event('focus'))");assert not st()['quiet'];ev('T.stop()');print('blurred window: zero snapshot/render, paid settlement; focus restores foreground PASS',flush=True)
 init();launch();ev('T.hidden(true)');assert not ev('T.conflict()');a=st();p.wait_for_timeout(1300);assert st()['runs']==a['runs'] and not st()['timer'];ev('T.hidden(false)');print('hidden storage conflict stops scheduler PASS',flush=True)
 # new isolated page because storage conflict is intentional
 p.close();p=b.new_page(viewport={'width':360,'height':850});p.on('pageerror',lambda e:err.append(str(e)));p.set_content(html(raw,hook+extra));p.wait_for_timeout(250)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 ev=p.evaluate;init();ev('T394.setPref(true)');menu();click('啟用八小時免費測試');assert st()['auto']=='test';ev('T.hidden(true)');a=st();p.wait_for_timeout(1200);assert st()['paused'] and st()['runs']==a['runs'];ev('T.hidden(false)');ev('T.stop()');print('limited eight-hour test always pauses PASS',flush=True)
 init();ev('T394.berry()');a=st();ev('T394.fail()');ev('T394.gift()');ev('undo394()');assert st()['berry']==a['berry'] and not st()['quest'];assert ev('T394.retry()');ev('T394.close()');ev('T394.gift()');assert st()['quest'] and st()['berry']==a['berry']+1 and st()['valid'];ev('T394.close()');ev('T394.gift()');assert st()['berry']==a['berry']+1;ev('T394.close()');print('berry mentor one-time reward, failure rollback and retry PASS',flush=True)
 # Real previous save written using old game; no save schema changes for preference.
 with zipfile.ZipFile('/mnt/data/files/crystal-mist-v3.9.3.zip') as z:old=z.read('index.html').decode()
 q=b.new_page();q.set_content(html(old,hook));q.evaluate('T.init()');oldsave=q.evaluate('T.state().raw');q.close();assert ev('r=>T394.reload(r)',oldsave)['valid'];assert not st()['quest'];print('actual V3.9.3 encrypted save load PASS',flush=True)
 for lang in ['zh-Hant','en','ja','zh-Hans']:
  d={} if lang=='zh-Hant' else json.loads((root/'lang'/f'{lang}.json').read_text());ev('([l,d])=>{document.documentElement.lang=l;words361=d;}',[lang,d]);init();menu()
  for w in [360,768,1280]:
   p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#panel").scrollWidth<=document.querySelector("#panel").clientWidth+1')
  ev('T394.close()')
 print('four dictionaries, three widths PASS',flush=True);assert not err,err;b.close()
