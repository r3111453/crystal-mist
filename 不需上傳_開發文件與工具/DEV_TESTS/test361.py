from pathlib import Path
from playwright.sync_api import sync_playwright
import re,json,threading,http.server,functools
root=Path(__file__).resolve().parents[2]; old=root.with_name('crystal-mist-v3.6.0')
# use actual page with CSP via route fulfilled under HTTP origin, no injected game code for locale testing
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
 p=b.new_page(viewport={'width':360,'height':850});errs=[];req=[];p.on('pageerror',lambda e:errs.append(str(e)));p.on('request',lambda r:req.append(r.url));
 # Network/navigation restricted in test environment: mock fetch only, retain exact dictionaries.
 files={f'lang/{f.name}':json.loads(f.read_text()) for f in (root/'lang').glob('*.json')}
 setup="""const dicts="""+json.dumps(files,ensure_ascii=False)+""";window.langRequests=[];window.failLang=false;window.fetch=async(url)=>{if(dicts[url]){langRequests.push(url);if(failLang)return {ok:false};return {ok:true,text:async()=>JSON.stringify(dicts[url])}};throw Error('mock offline')};Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});"""
 content=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',(root/'index.html').read_text());content=content.replace('<script>','<script>'+setup+'</script><script>',1);p.set_content(content);p.set_default_timeout(4000);p.wait_for_timeout(250)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 assert p.evaluate('langRequests.length')==0
 def choose(lang):
  p.locator('#locale361').select_option(lang)
 for lang,txt in [('en','New Adventure'),('ja','新しい冒険'),('zh-Hans','新的冒险'),('zh-Hant','新的冒險')]:
  choose(lang);p.wait_for_function('(a)=>document.documentElement.lang===a',arg=lang);assert p.locator('#panel button').filter(has_text=txt).count()==1,p.locator('#panel').inner_text()
  for width in [360,768,1280]:
   p.set_viewport_size({'width':width,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#panel").scrollWidth<=document.querySelector("#panel").clientWidth+1')
  print('language',lang,'title & toolbar, 3 widths PASS',flush=True)
 choose('ja');p.wait_for_function("document.documentElement.lang==='ja'");assert p.evaluate("localStorage.getItem('crystalMist.locale361')")=='ja'
 p.evaluate('failLang=true');choose('en');p.wait_for_function("document.querySelector('#localeNote361').textContent.includes('failed')");assert p.evaluate('document.documentElement.lang')=='ja' and p.locator('#locale361').input_value()=='ja'
 assert not errs,errs;print('locale lazy request, preference written, failure keeps prior language; mocked fetch PASS',flush=True);p.close()
 # Test-only hooks: compare identical 750ms combat playback sequence; no production hooks.
 hook=(Path(__file__).resolve().parent/'test3511bg.py').read_text().split("hook=r'''",1)[1].split("'''",1)[0]
 hook+=r'''window.P361={face(){let count=0,invalid=[];for(let id of [...Array.from({length:17},(_,i)=>'r'+i),...Array.from({length:17},(_,i)=>i+1).filter(i=>i!==9).map(i=>'g'+i),...Array.from({length:18},(_,i)=>'t'+i)]){go(id,15,11);for(let n of map.npcs){if(n.marker||(!n.home343&&!n.sight))continue;let faces=npcFaces361(map,n);if(!faces.length)continue;if(!faces.includes(n.face))invalid.push([id,n.action,n.face]);if(n.sight){for(let i=0;i<100;i++){let f=patrolFace358(n);count++;if(!faces.includes(f))invalid.push([id,n.action,f])}}}}return {count,invalid}},replay(){let a=auto32;let p=a.preview;a.replay=Array.from({length:30},(_,i)=>({...p,actor:'player',turn:i+1,msg:'固定測試回合 '+(i+1)}));a.replayIndex=0;a.preview=a.replay[0];a.due=performance.now()+750;walkFrame=0;dirty=true;wake343()},counts(){return {loops:loopRuns343,frame:auto32&&auto32.replayIndex,phase:auto32&&auto32.phase,valid:S&&ledgerCheck342(inspect341(raw28))}}};'''
 # old hook defines face() but never calls it on old source
 for base in [old,root]:
  s=(base/'index.html').read_text();s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s);s=s.replace("wake343();document.addEventListener('visibilitychange'",hook+"\nwake343();document.addEventListener('visibilitychange'",1);s=s.replace('<script>',"<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
  p=b.new_page(viewport={'width':768,'height':850});p.set_default_timeout(4000);err=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_content(s)
  if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
  p.evaluate('T.init()');p.locator('#menuBtn').click();p.locator('#panel button').filter(has_text='自動野外訓練').click();p.locator('#panel button').filter(has_text='啟用八小時免費測試').click();p.evaluate('T.fight()');p.evaluate('P361.replay()');p.wait_for_timeout(100)
  session=p.context.new_cdp_session(p);session.send('Performance.enable');metrics=lambda:{x['name']:x['value'] for x in session.send('Performance.getMetrics')['metrics']};a=p.evaluate('P361.counts()');m=metrics();p.wait_for_timeout(6000);z=p.evaluate('P361.counts()');n=metrics();print(base.name,'6s replay',{'loops':z['loops']-a['loops'],'frames':z['frame']-a['frame'],'task_ms':round((n['TaskDuration']-m['TaskDuration'])*1000,2),'script_ms':round((n['ScriptDuration']-m['ScriptDuration'])*1000,2),'heap_bytes':round(n['JSHeapUsedSize']),'valid':z['valid']},flush=True);assert z['valid'] and z['frame']-a['frame']>=7
  p.evaluate('T.stop()');
  if base==root:
   # use ledger scope for fixture travel
   q=p.evaluate('P361.face()');print('face tests',q,flush=True);assert not q['invalid']
  assert not err,err;p.close()
 b.close()
