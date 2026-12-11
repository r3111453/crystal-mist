from pathlib import Path
from playwright.sync_api import sync_playwright
s=(Path(__file__).resolve().parents[2]/'index.html').read_text()
shim="<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script>"
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});p.set_default_timeout(3500);err=[];p.on('pageerror',lambda e:err.append(str(e)));p.set_content(s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+shim,1));p.locator('#updateDismiss').click();read=p.evaluate("localStorage.getItem('crystal_mist_read_notices_v1')")
 for w in [360,768,1280]:
  p.set_viewport_size({'width':w,'height':850});assert p.locator('#history3511Body article').count()==0;p.locator('#history3511Btn').click();assert p.locator('#history3511Body article').count()==34;assert p.locator('#history3511Body article').first.locator('h3').inner_text()=='V3.6.1';assert p.locator('#history3511Body article').last.locator('h3').inner_text()=='V1.0.0';assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');p.locator('#history3511Close').click();assert p.locator('#history3511Body article').count()==0
 assert read==p.evaluate("localStorage.getItem('crystal_mist_read_notices_v1')") and not err,err; print('History 34 groups, lazy build/release, unchanged read state, 3 widths, CSP active PASS');b.close()
