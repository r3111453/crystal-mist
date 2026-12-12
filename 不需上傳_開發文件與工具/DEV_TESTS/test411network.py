from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,hashlib,base64,zipfile
root=Path(__file__).resolve().parents[2];raw=(root/'index.html').read_text();version=json.loads((root/'version.json').read_text()); assert all(base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() in raw for x in re.findall(r'<script>(.*?)</script>',raw,re.S))
# Local mocked network: use monotonic clock advanced by test, Date regenerated for every request.
pre=r'''<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});window.net={t:100000,req:[],lang:[],status:200,age:null,retry:null,fail:false,hidden:false};Object.defineProperty(performance,'now',{value:()=>net.t});Object.defineProperty(document,'hidden',{configurable:true,get:()=>net.hidden});window.XMLHttpRequest=class {open(m,u){this.method=m;this.url=u}setRequestHeader(){}getResponseHeader(k){if(k==='Date')return new Date(1797000000000+net.t).toUTCString();if(k==='Age')return net.age;if(k==='Retry-After')return net.retry;return null}send(){net.req.push([this.method,this.url]);this.status=net.status;this.responseText=this.method==='GET'?JSON.stringify(VERSION):'';if(net.fail){setTimeout(()=>this.onerror(),1);return}setTimeout(()=>this.onload(),1)}};window.fetch=async (url)=>{net.lang.push(url);return {ok:true,text:async()=>JSON.stringify({'返回':'Back'})}};</script>'''.replace('VERSION',json.dumps(version,ensure_ascii=False))
hook=r'''window.T398={init(){let s=fresh(0);s.extra=ensureExtra(s);s.extra.rival34={stage:5,starter:0,name:'凜',paid:true,required:true};s.extra.quests=['openingStarter32'];s.loc='d1';s.x=10;s.y=8;s.dir=3;load(s);closeUI();commit28();return this.state()},state(){return {flag:S.extra.quests.includes('cavePotion398'),potion:S.bag.potion,tile:map.tiles[8][11],face:facing(),valid:ledgerCheck342(inspect341(raw28)),raw:raw28,loc:S.loc,near:walkable32(map,10,8)}},gift(){closeUI();action();return this.state()},fail(){let old=localStorage.setItem;localStorage.setItem=function(k,v){if(k===KEY)throw Error('test fail');return old.call(this,k,v)};window.undo398=()=>localStorage.setItem=old},retry(){return commit28()},locale(id){return setLocale361(id)},reload(r){localStorage.setItem(KEY,r);raw28=r;load(inspect341(r));closeUI();return this.state()}};'''
def html(s,h,network=True):
 s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s).replace("wake343();document.addEventListener('visibilitychange'",h+"\nwake343();document.addEventListener('visibilitychange'",1)
 if network:
  s=s.replace("location.protocol!=='https:'","false").replace("ONLINE=/^https?:$/.test(location.protocol)","ONLINE=true").replace('  flushNotice();\n  document.addEventListener', '  window.N398={start,check,state:()=>({lastCheck,lastVersionCheck,backoffUntil,busy,clock:clockNow291(),timer:timer!==null})};\n  flushNotice();\n  document.addEventListener',1)
 return s.replace('<script>',pre+'<script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});err=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_content(html(raw,hook));ev=p.evaluate
 def tick(ms):
  ev('(ms)=>{net.t+=ms;N398.start()}',ms);p.wait_for_timeout(20)
 def req():return ev('net.req.map(x=>x[0])')
 p.wait_for_timeout(40);assert req()==['GET'] and ev('N398.state().clock') is not None,req()
 for i in range(1,5):tick(120000);assert req()==['GET']+['HEAD']*i,req()
 tick(120000);assert req()==['GET']+['HEAD']*4+['GET'],req();print('10 minute simulation: 2 GET incl startup, 4 HEAD, no extra body; TTL unchanged PASS',flush=True)
 for _ in range(8):ev("window.dispatchEvent(new Event('focus'))")
 assert len(req())==6
 ev("net.hidden=true;document.dispatchEvent(new Event('visibilitychange'));net.hidden=false;document.dispatchEvent(new Event('visibilitychange'))");p.wait_for_timeout(20);assert len(req())==6
 tick(15000);assert req()[-1]=='HEAD' and len(req())==7;print('quick return/focus coalescing, trusted clock revalidation PASS',flush=True)
 ev('net.t+=45000;net.status=429;net.retry="600";N398.check(true)');p.wait_for_timeout(20);assert len(req())==8 and ev('N398.state().clock') is None;ev('N398.check(true);N398.start()');tick(300000);assert len(req())==8;ev('net.status=200;net.retry=null');tick(300000);assert len(req())==9;print('429 Retry-After 600s blocks retry incl manual, no fallback, recovers PASS',flush=True)
 ev('net.t+=60000;net.fail=true;N398.check(true)');p.wait_for_timeout(20);n=len(req());assert n==10;ev('N398.check(true)');tick(15000);assert len(req())==n;ev('net.fail=false');tick(15000);assert len(req())==n+1;print('transport failure no duplicate fallback, 30s cooldown PASS',flush=True)
 # bad age should use at most one existing fallback; mock both responses stale so reject.
 ev('net.t+=30000;net.age="20";N398.check(true)');p.wait_for_timeout(40);assert ev('net.req.slice(-2).map(x=>x[0])')==['GET','HEAD'] and ev('N398.state().clock') is None;assert '__clock_probe_' in ev('net.req.at(-1)[1]');print('untrusted Date/Age one fallback, fail closed PASS',flush=True)
 ev('net.age=null');tick(30000)
 assert ev('async()=>{await Promise.all([T398.locale("en"),T398.locale("en")]);await T398.locale("zh-Hant");await T398.locale("en");await T398.locale("ja");await T398.locale("zh-Hant");return net.lang}')==['lang/en.json','lang/ja.json'];print('on-demand language concurrent dedup + in-page cache PASS',flush=True)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 a=ev('T398.init()');assert a['tile']=='pillar' and a['near'] and a['face']==[1,0],a
 ev('T398.fail()');z=ev('T398.gift()');ev('undo398()');assert not z['flag'] and z['potion']==a['potion'],z;assert ev('T398.retry()');z=ev('T398.gift()');assert z['flag'] and z['potion']==a['potion']+1 and z['valid'],z;assert ev('T398.gift()')['potion']==z['potion'];print('cave pillar accessible; one-time reward atomic rollback/retry PASS',flush=True)
 with zipfile.ZipFile('/mnt/data/files/crystal-mist-v3.9.7.zip') as z:old=z.read('index.html').decode()
 q=b.new_page();q.set_content(html(old,"window.oldSave398=()=>{let s=fresh(0);s.extra=ensureExtra(s);load(s);closeUI();commit28();return raw28}",False));oldsave=q.evaluate('oldSave398()');q.close();assert ev('r=>T398.reload(r)',oldsave)['valid'];print('actual V3.9.7 encrypted save PASS',flush=True)
 assert not err,err;b.close()
