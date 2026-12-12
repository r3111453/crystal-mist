from pathlib import Path
from playwright.sync_api import sync_playwright
import re,hashlib,base64,json,zipfile
root=Path(__file__).resolve().parents[2];s=(root/'index.html').read_text()
for script in re.findall(r'<script>(.*?)</script>',s,re.S):assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
oldtest=(Path(__file__).parent/'test392.py').read_text();hook=re.search(r"hook=r'''(.*?)'''",oldtest,re.S)[1]
hook+=r'''window.T393={pos(){return [S.x,S.y,S.steps,S.dir]},preview(){let a=walkingTour393;return a?{g:a.g,p:a.p,stage:a.stage,route:a.route.length,due:a.due,run:loopRuns343}:null},jump(id,x,y,dir,badge=false){return ledgerScope342('test location',()=>{if(badge)S.badges=[1,2,3,4];go(id,x,y);S.dir=dir;closeUI();commit28();return [S.x,S.y,S.dir]})},act(){action()},state(){return {tide:S.bag.tideDrop393||0,hidden:S.extra.quests.includes('flowerPotion393'),potion:S.bag.potion,held:S.party[0].heldItem,valid:ledgerCheck342(inspect341(raw28)),card:S.extra.quests.includes(mapFlag392)}},island(){return map.npcs.find(n=>n.action==='tideGift393')},damage(){let a=S.party[0],b=mon(2,8),v={power:60,type:2},w={power:60,type:1};let x=expected30(a,b,v),y=expected30(a,b,w);let old=a.heldItem;try{a.heldItem='tideDrop393';return [expected30(a,b,v)/x,expected30(a,b,w)/y]}finally{a.heldItem=old}},surf(){return [blocked(3,7),blocked(3,6)]},fail(){T392.fail()},close(){closeUI()},storage(){return raw28}};'''
def html(s,h):
 s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s).replace("wake343();document.addEventListener('visibilitychange'",h+"\nwake343();document.addEventListener('visibilitychange'",1)
 return s.replace('<script>',"<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(4000);errs=[];p.on('pageerror',lambda e:errs.append(e.stack));p.set_content(html(s,hook));ev=p.evaluate
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 click=lambda t:p.locator('#panel .choices button').filter(has_text=t).first.click();st=lambda:ev('T393.state()')
 ev('T392.init()');ev('T392.near()');pos=ev('T393.pos()');click('開始步行導覽');a=ev('T393.preview()');p.wait_for_timeout(500);c=ev('T393.preview()');assert a and c and a['g']!=c['g'] and ev('T393.pos()')==pos;click('離開');assert ev('T393.preview()') is None and not st()['card'] and ev('T393.pos()')==pos
 ev('T392.near()');click('開始步行導覽');
 for i in range(5):
  skip=p.locator('#panel button').filter(has_text='略過移動演出');
  if skip.is_visible():skip.click()
  assert ev('T393.preview().stage')==i
  click('完成導覽' if i==4 else '下一站')
 assert st()['card'] and ev('T393.preview()') is None and ev('T393.pos()')==pos and st()['valid'];print('walking movement, five stops, skip, cancel, unchanged real position, single reward PASS',flush=True)
 ev('T392.init()');assert ev('T393.surf()')==[True,True];ev('T393.jump("t1",3,8,1,true)');assert ev('T393.surf()')==[False,False];ev('T393.jump("t1",3,6,1,true)');assert ev('T393.island().y')==5;ev('T393.fail()');ev('T393.act()');ev('undo392()');assert st()['tide']==0;assert ev('T392.retry()');ev('T393.act()');assert st()['tide']==1 and st()['valid'];ev('T393.close()');ev('T393.act()');assert st()['tide']==1;ev('T393.close()');assert ev('T392.equip("tideDrop393")');assert st()['held']=='tideDrop393';r=ev('T393.damage()');assert r==[1,1] # equipped, no extra effect from setting again
 ev('T393.close()');assert ev('T392.equip("")');r=ev('T393.damage()');assert abs(r[0]-1.1)<1e-9 and r[1]==1;print('surf gate, island single reward, fault rollback, item equip and water-only damage PASS',flush=True)
 ev('T393.jump("r1",25,12,0)');before=st()['potion'];ev('T393.fail()');ev('T393.act()');ev('undo392()');assert st()['potion']==before and not st()['hidden'];assert ev('T392.retry()');ev('T393.act()');assert st()['potion']==before+1 and st()['hidden'];ev('T393.close()');ev('T393.act()');assert st()['potion']==before+1;assert st()['valid'];print('concealed flower item, rollback, no duplicate PASS',flush=True)
 with zipfile.ZipFile('/mnt/data/files/crystal-mist-v3.9.2.zip') as z:old=z.read('index.html').decode()
 q=b.new_page();q.set_content(html(old,hook.split('window.T393=')[0]));q.evaluate('T392.init()');raw=q.evaluate('T392.state().raw');q.close();assert ev('r=>T392.reload(r)',raw)['valid'];assert st()['tide']==0 and not st()['hidden'];print('actual V3.9.2 encrypted save migration PASS',flush=True)
 for lang in ['zh-Hant','en','ja','zh-Hans']:
  d={} if lang=='zh-Hant' else json.loads((root/'lang'/f'{lang}.json').read_text());ev('([l,d])=>T392.locale(l,d)',[lang,d]);ev('T392.init()');ev('T392.near()');click(d.get('開始步行導覽','開始步行導覽'))
  for w in [360,768,1280]:
   p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#panel").scrollWidth<=document.querySelector("#panel").clientWidth+1')
  click(d.get('離開','離開'))
 print('four locales, three widths PASS',flush=True);assert not errs,errs;b.close()
