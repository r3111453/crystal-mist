from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
import threading,re,hashlib,base64,json,xml.etree.ElementTree as ET
from urllib.parse import urljoin
root=Path('/mnt/data/crystal-mist-v3.6.4')
if not root.exists():root=Path(__file__).resolve().parents[2]
base='https://r3111453.github.io/crystal-mist/'
files={'zh-Hant':'about.html','en':'about-en.html','ja':'about-ja.html','zh-Hans':'about-zh-hans.html'}
s=(root/'index.html').read_text();script=re.search(r'<script>(.*?)</script>',s,re.S).group(1);assert base64.b64encode(hashlib.sha256(script.encode()).digest()).decode() in s
assert 'name="robots" content="noindex, follow"' in (root/'trade.html').read_text()
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
assert [x.text for x in ET.parse(root/'sitemap.xml').findall('s:url/s:loc',ns)]==[base]+[base+f for f in files.values()]
class H(SimpleHTTPRequestHandler):
 def log_message(self,*a):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=str(root)));threading.Thread(target=server.serve_forever,daemon=True).start();origin=f'http://127.0.0.1:{server.server_port}/'
try:
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);ctx=b.new_context(java_script_enabled=False);p=ctx.new_page();p.set_default_timeout(4000);requests=[];p.on('request',lambda r:requests.append(r.url))
  for lang,f in files.items():
   requests.clear();response=p.goto(origin+f);assert response.status==200;assert p.locator('html').get_attribute('lang')==lang;assert p.locator('h1').count()==1;assert p.locator('h2').count()==4;assert p.locator('main').inner_text();assert p.locator('link[rel=canonical]').get_attribute('href')==base+f;assert p.locator('meta[name=description]').get_attribute('content');assert p.locator('script').count()==0
   for l,g in files.items():assert p.locator('link[rel=alternate][hreflang="'+l+'"]').get_attribute('href')==base+g
   assert p.locator('link[hreflang=x-default]').get_attribute('href')==base+'about.html'
   for w in (360,768,1280):
    p.set_viewport_size({'width':w,'height':800});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
   assert all(x==origin+f or x==origin+'favicon.ico' for x in requests),requests
   assert p.locator('a.cta').get_attribute('href')=='./';print(lang,'HTTP 200, JS disabled, metadata, hreflang, 3 widths, no external resources PASS')
  ctx.close();ctx=b.new_context(viewport={'width':360,'height':850});p=ctx.new_page();errors=[];requests=[];p.on('pageerror',lambda e:errors.append(str(e)));p.on('request',lambda r:requests.append(r.url));p.set_default_timeout(4000);assert p.goto(origin).status==200
  if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
  assert p.locator('#about364').is_visible();assert not any('about' in x or '/lang/' in x for x in requests),requests
  for lang,label in [('en','About the Game'),('ja','ゲーム紹介'),('zh-Hans','游戏介绍'),('zh-Hant','遊戲介紹')]:
   p.locator('#locale361').select_option(lang);p.wait_for_function('(l)=>document.documentElement.lang===l',arg=lang);assert p.locator('#about364').inner_text()==label;assert p.locator('#about364').get_attribute('href')==files[lang]
   for w in (360,768,1280):p.set_viewport_size({'width':w,'height':850});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  assert not any('/about' in x for x in requests);assert len([x for x in requests if '/lang/' in x])==3,requests
  # real keyboard navigation opens a new tab without navigating away from game.
  p.locator('#about364').focus()
  with p.expect_popup() as popup:p.keyboard.press('Enter')
  q=popup.value;q.wait_for_load_state();assert q.url==origin+'about.html';assert p.url==origin;q.close();print('game actual CSP, locale requests on demand, keyboard popup and intact game page PASS')
  p.locator('#history3511Btn').focus();p.keyboard.press('Enter');assert p.locator('#history3511').is_visible();assert 'V3.6.4' in p.locator('#history3511Body').inner_text();p.locator('#history3511Close').focus();p.keyboard.press('Enter');assert not p.locator('#history3511').is_visible()
  p.locator('#contrib363Btn').focus();p.keyboard.press('Enter');assert p.locator('#contrib363').is_visible();assert '血染-牡丹蝦' in p.locator('#contrib363Body').inner_text();p.locator('#contrib363Close').click();assert not p.locator('#contrib363').is_visible();assert not errors,errors;print('history and contributions keyboard regression PASS');b.close()
finally:server.shutdown()
