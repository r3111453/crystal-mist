from pathlib import Path
from playwright.sync_api import sync_playwright
import re
root=Path(__file__).resolve().parents[2] if Path(__file__).parent.name=='DEV_TESTS' else Path('/mnt/data/crystal-mist-v3.6.2')
s=(root/'index.html').read_text();s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^\"]*">','',s)
hook=r'''window.T362={init(){let s=fresh(0);load(s);closeUI();return ledgerScope342('fixture',()=>{go('r0',5,5);commit28()})},encounter(){ledgerScope342('fixture encounter',()=>encounter());return {l:battle.enemies[0].l,weather:battle.weather30,kind:battle.kind,valid:ledgerCheck342(inspect341(raw28)),id:battle.enemies[0].id}},state(){return {turn:battle&&battle.turn,hp:S.party[0].hp,enemy:battle&&battle.enemies[0].hp,valid:ledgerCheck342(inspect341(raw28))}}};'''
s=s.replace("wake343();document.addEventListener('visibilitychange'",hook+"\nwake343();document.addEventListener('visibilitychange'",1);s=s.replace('<script>',"<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});err=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_content(s);p.set_default_timeout(4000)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 p.evaluate('T362.init()');r=p.evaluate('T362.encounter()');assert r['l'] in [2,3] and r['weather']=='clear' and r['kind']=='wild' and r['valid'] and r['id'] in [6,16,17],r
 p.locator('#panel button').filter(has_text=re.compile('^戰鬥$')).click();print(p.locator('#panel').inner_text(),flush=True);p.locator('#panel button').filter(has_text='撞擊').click();q=p.evaluate('T362.state()');print('actual wild encounter and manual combat action',r,q);assert q['turn']>=1 or q['enemy']==0,q
 for w in [360,768,1280]:
  p.set_viewport_size({'width':w,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert not err,err;b.close()
