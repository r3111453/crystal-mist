from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re,hashlib,base64
root=Path('/mnt/data/crystal-mist-v3.6.3')
if not root.exists():root=Path(__file__).resolve().parents[2]
s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
files={f'lang/{f.name}':json.loads(f.read_text()) for f in (root/'lang').glob('*.json')}
setup='const dicts='+json.dumps(files,ensure_ascii=False)+''';window.langRequests=[];window.fetch=async(url)=>{if(dicts[url]){langRequests.push(url);return {ok:true,text:async()=>JSON.stringify(dicts[url])}};throw Error('mock offline')};Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});'''
content=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s).replace('<script>','<script>'+setup+'</script><script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});err=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_default_timeout(4000);p.set_content(content)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 assert p.locator('#contrib363Body').inner_text()=='' and p.evaluate('langRequests.length')==0
 btn=p.locator('#contrib363Btn');btn.focus();p.keyboard.press('Enter');assert p.locator('#contrib363').is_visible();assert p.locator('#contrib363 article').count()==1;assert '血染-牡丹蝦' in p.locator('#contrib363').inner_text();assert 'V3.6.2' in p.locator('#contrib363').inner_text();assert p.locator('#contrib363 a').get_attribute('href')=='https://discord.gg/MJkVNzEaer';print('lazy build, keyboard open, credit, version, Discord PASS')
 for lang,title in [('en','Player Contributions'),('ja','プレイヤーの貢献'),('zh-Hans','玩家贡献'),('zh-Hant','玩家貢獻')]:
  p.locator('#locale361').select_option(lang);p.wait_for_function('(a)=>document.documentElement.lang===a',arg=lang);assert btn.inner_text()==title;assert p.locator('#contrib363Title').inner_text()==title;assert p.locator('#contrib363 article').count()==1
  for width in [360,768,1280]:
   p.set_viewport_size({'width':width,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth && document.querySelector("#contrib363").scrollWidth<=document.querySelector("#contrib363").clientWidth+1')
  print(lang,'3 widths PASS')
 assert p.evaluate('langRequests.length')==3
 p.locator('#contrib363Close').focus();p.keyboard.press('Escape');assert not p.locator('#contrib363').is_visible();assert p.locator('#contrib363Body').inner_text()=='';assert btn.get_attribute('aria-expanded')=='false';btn.click();btn.click();assert p.locator('#contrib363Body').inner_text()=='';print('close, cleanup, repeat PASS')
 p.locator('#history3511Btn').click();assert 'V3.6.3' in p.locator('#history3511Body').inner_text();print('history PASS')
 assert not err,err;b.close()
