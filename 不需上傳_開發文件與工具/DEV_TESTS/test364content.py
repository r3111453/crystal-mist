from pathlib import Path
from playwright.sync_api import sync_playwright
import re,hashlib,base64,json,xml.etree.ElementTree as ET
root=Path('/mnt/data/crystal-mist-v3.6.4')
if not root.exists():root=Path(__file__).resolve().parents[2]
base='https://r3111453.github.io/crystal-mist/'
files={'zh-Hant':'about.html','en':'about-en.html','ja':'about-ja.html','zh-Hans':'about-zh-hans.html'}
s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
assert 'name="robots" content="noindex, follow"' in (root/'trade.html').read_text()
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
assert [x.text for x in ET.parse(root/'sitemap.xml').findall('s:url/s:loc',ns)]==[base]+[base+f for f in files.values()]
dicts={f'lang/{f.name}':json.loads(f.read_text()) for f in (root/'lang').glob('*.json')}
setup='const dicts='+json.dumps(dicts,ensure_ascii=False)+''';window.langRequests=[];window.fetch=async(url)=>{if(dicts[url]){langRequests.push(url);return {ok:true,text:async()=>JSON.stringify(dicts[url])}};throw Error('mock offline')};Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});'''
source=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s).replace('<script>','<script>'+setup+'</script><script>',1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page();p.set_default_timeout(4000);requests=[];p.on('request',lambda r:requests.append(r.url))
 for lang,f in files.items():
  requests.clear();p.set_content((root/f).read_text());assert p.locator('html').get_attribute('lang')==lang;assert p.locator('h1').count()==1;assert p.locator('h2').count()==4;assert p.locator('main').inner_text();assert p.locator('link[rel=canonical]').get_attribute('href')==base+f;assert p.locator('meta[name=description]').get_attribute('content');assert p.locator('script').count()==0
  for l,g in files.items():assert p.locator('link[rel=alternate][hreflang="'+l+'"]').get_attribute('href')==base+g
  assert p.locator('link[hreflang=x-default]').get_attribute('href')==base+'about.html'
  for w in (360,768,1280):
   p.set_viewport_size({'width':w,'height':800});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not requests,requests
  assert p.locator('a.cta').get_attribute('href')=='./';print(lang,'static content, metadata, hreflang, 3 widths, no network requests PASS')
 p.close();p=b.new_page(viewport={'width':360,'height':850});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_default_timeout(4000);p.set_content(source)
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 assert p.locator('#about364').is_visible() and p.evaluate('langRequests.length')==0
 for lang,label in [('en','About the Game'),('ja','ゲーム紹介'),('zh-Hans','游戏介绍'),('zh-Hant','遊戲介紹')]:
  p.locator('#locale361').select_option(lang);p.wait_for_function('(l)=>document.documentElement.lang===l',arg=lang);assert p.locator('#about364').inner_text()==label;assert p.locator('#about364').get_attribute('href')==files[lang]
  for w in (360,768,1280):p.set_viewport_size({'width':w,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert p.evaluate('langRequests.length')==3
 assert p.locator('#about364').get_attribute('target')=='_blank';assert 'noopener' in p.locator('#about364').get_attribute('rel');print('game locale on demand (mock), safe link attributes, 3 widths PASS')
 p.locator('#history3511Btn').focus();p.keyboard.press('Enter');assert p.locator('#history3511').is_visible();assert 'V3.6.4' in p.locator('#history3511Body').inner_text();p.locator('#history3511Close').focus();p.keyboard.press('Enter');assert not p.locator('#history3511').is_visible()
 p.locator('#contrib363Btn').focus();p.keyboard.press('Enter');assert p.locator('#contrib363').is_visible();assert '血染-牡丹蝦' in p.locator('#contrib363Body').inner_text();p.locator('#contrib363Close').click();assert not p.locator('#contrib363').is_visible();assert not errors,errors;print('history and contributions keyboard regression PASS');b.close()
