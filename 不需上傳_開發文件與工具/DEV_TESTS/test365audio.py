from pathlib import Path
import re,json,hashlib,base64
from playwright.sync_api import sync_playwright
root=Path('/mnt/data/crystal-mist-v3.6.5')
if not root.exists():root=Path(__file__).resolve().parents[2]
s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s)
hook=r'''window.A365={state(){return {enabled:sound,ctx:audio&&audio.state,voice:!!voice365,seq:soundSeq365,save:raw28}},cue(k){cue365(k,7)},hidden(v){Object.defineProperty(document,'hidden',{configurable:true,get:()=>v});document.dispatchEvent(new Event('visibilitychange'))}};'''
# reuse portable background fixture from package
f=root/'不需上傳_開發文件與工具/DEV_TESTS/test3511bg.py'
hook+=f.read_text().split("hook=r'''",1)[1].split("'''",1)[0]
s=s.replace("wake343();document.addEventListener('visibilitychange'",hook+"\nwake343();document.addEventListener('visibilitychange'",1)
files={f'lang/{f.name}':json.loads(f.read_text()) for f in (root/'lang').glob('*.json')}
setup='const dicts='+json.dumps(files,ensure_ascii=False)+''';window.fetch=async u=>({ok:!!dicts[u],text:async()=>JSON.stringify(dicts[u])});Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map(INIT);return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});'''
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(4000);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
 p.set_content(s.replace('<script>','<script>'+setup.replace('INIT','[]')+'</script><script>',1));ev=p.evaluate;state=lambda:ev('A365.state()');assert state()['enabled'] and state()['ctx'] is None
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 btn=p.locator('#soundBtn');assert btn.get_attribute('aria-pressed')=='true';btn.click();assert not state()['enabled'] and state()['ctx'] is None;btn.click();p.wait_for_function('A365.state().voice');p.wait_for_function("A365.state().ctx==='suspended'&&!A365.state().voice");print('native AudioContext starts only on cue, then suspends PASS',flush=True)
 ev("A365.cue('win')");p.wait_for_function('A365.state().voice');ev('A365.hidden(true)');p.wait_for_function("A365.state().ctx==='suspended'&&!A365.state().voice");ev("A365.cue('hit')");assert not state()['voice'];ev('A365.hidden(false)');ev("A365.cue('catch')");p.wait_for_function('A365.state().voice');btn.click();assert not state()['enabled'] and state()['ctx'] is None and not state()['voice'];assert ev("localStorage.getItem('crystalMist.sound365')")=='off';print('hidden suppression, return cue, mute closes context, preference PASS',flush=True)
 for lang,label in [('en','Sound: Off'),('ja','効果音：オフ'),('zh-Hans','音效：关'),('zh-Hant','音效：關')]:
  p.locator('#locale361').select_option(lang);p.wait_for_function('(l)=>document.documentElement.lang===l',arg=lang);assert btn.inner_text()==files.get('lang/'+lang+'.json',{}).get('音效：關','音效：關')
  for w in (360,768,1280):p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth')
 p.locator('#contrib363Btn').click();assert '遊戲音效不足' in p.locator('#contrib363Body').inner_text();p.locator('#contrib363Close').click();print('four locales, three widths, contribution PASS',flush=True)
 btn.click();ev('T.init()');p.locator('#menuBtn').click();p.locator('#panel button').filter(has_text='自動野外訓練').click();p.locator('#panel button').filter(has_text='啟用八小時免費測試').click();q=ev('T.fight()');assert q['preview'] and q['valid'];p.wait_for_function('A365.state().voice');before=q['t']['attempts'];ev('T.hidden(true)');p.wait_for_function("!A365.state().voice&&A365.state().ctx==='suspended'");a=ev('T.state()');p.wait_for_timeout(350);assert ev('T.state().frame')==a['frame'];ev('T.hidden(false)');ev('T.clock()');ev('T.force()');assert ev('T.state().t.attempts')==before and ev('T.state().valid');ev('T.stop()');print('free auto playback audio, background pause, no second settlement PASS',flush=True)
 assert not errs,errs;p.close();p=b.new_page();p.set_content(s.replace('<script>','<script>'+setup.replace('INIT',"[['crystalMist.sound365','off']]")+'</script><script>',1));assert not p.evaluate('A365.state().enabled') and p.evaluate('A365.state().ctx') is None;print('reload stored mute preference PASS',flush=True);b.close()
