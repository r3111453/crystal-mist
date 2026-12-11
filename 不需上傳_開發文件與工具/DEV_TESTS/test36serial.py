from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re
root=Path(__file__).resolve().parents[2];s=(root/'index.html').read_text();data={'schema':1,'campaigns':[{'id':'welcome','title':'測試歡迎禮','enabled':True,'codes':['TEST-GIFT','TEST-ALIAS'],'reward':{'cash':200,'items':{'ball':2,'leafStone':1}}},{'id':'other','title':'測試二','enabled':True,'codes':['OTHER-GIFT'],'reward':{'cash':100,'items':{}}},{'id':'disabled','title':'停用','enabled':False,'codes':['OFF-GIFT'],'reward':{'cash':999,'items':{}}}]}
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s)
hooks=r'''
window.T351={init(){load(fresh(0));closeUI();anchor291={utc:Date.UTC(2026,11,11),mono:performance.now()};},state(){return {cash:S.cash,ball:S.bag.ball,stone:S.bag.leafStone,claims:S.extra.quests.filter(k=>k.startsWith('serial351:')),valid:ledgerCheck342(inspect341(raw28)),source:S.ledger342.rows.slice(-1)[0],failed:saveFailed28}},open(){serialCatalog351=serialParse351(window.testCatalog);serialForm351()},reload(){let s=inspect341(raw28);load(s);closeUI()},off(){anchor291=null},on(){anchor291={utc:Date.UTC(2026,11,11),mono:performance.now()}},fail(){let o=localStorage.setItem;localStorage.setItem=(k,v)=>{if(k===KEY)throw Error('failure');o(k,v)};window.undo=()=>localStorage.setItem=o},retry(){return commit28()},parse(a){try{serialParse351(a);return true}catch(e){return false}},cache(){return serialCatalog351===null}};
'''
s=s.replace("wake343();document.addEventListener('visibilitychange'",hooks+"\nwake343();document.addEventListener('visibilitychange'",1)
s=s.replace('<script>',"<script>window.testCatalog="+json.dumps(data,ensure_ascii=False)+";Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(s);p.set_default_timeout(3000)
 def ev(x):return p.evaluate(x)
 def click(t):p.locator('#panel button').filter(has_text=t).first.click()
 def claim(code):p.locator('#serialInput351').fill(code);click('確認兌換');return p.locator('#panel').inner_text()
 if p.locator('#updateDismiss').is_visible():p.locator('#updateDismiss').click()
 assert ev('T351.cache()');ev('T351.init()');before=ev('T351.state()');ev('T351.open()');assert '兌換成功' in claim(' test-gift ');after=ev('T351.state()');assert after['cash']==before['cash']+200 and after['ball']==before['ball']+2 and after['stone']==before['stone']+1 and after['valid'];assert after['source']['src']=='序號獎勵：welcome';print('valid code, reward, ledger source PASS')
 assert '已領取' in claim('TEST-ALIAS');assert '無效' in claim('OFF-GIFT');assert '無效' in claim('NONE');ev('T351.reload()');ev('T351.open()');assert '已領取' in claim('TEST-GIFT');print('alias, disabled, invalid, reload PASS')
 ev('T351.off()');assert '網路時間驗證' in claim('OTHER-GIFT');ev('T351.on()');ev('T351.fail()');assert '未成功' in claim('OTHER-GIFT');st=ev('T351.state()');assert st['cash']==after['cash'] and st['claims']==['serial351:welcome'] and st['valid'];ev('undo()');assert ev('T351.retry()');ev('T351.open()');assert '兌換成功' in claim('OTHER-GIFT');assert ev('T351.state().cash')==after['cash']+100;print('clock gate, primary failure rollback, retry PASS')
 for a in [{**data,'campaigns':data['campaigns']+[data['campaigns'][0]]},{'schema':1,'campaigns':[dict(data['campaigns'][0],reward={'cash':-1,'items':{}})]},{'schema':1,'campaigns':[dict(data['campaigns'][0],reward={'cash':1,'items':{'evil':10}})]},{'schema':1,'campaigns':[dict(data['campaigns'][0],reward={'cash':1,'items':{'leafStone':4}})]}]:assert not p.evaluate('a=>T351.parse(a)',a)
 assert p.locator('a.discord351').get_attribute('href')=='https://discord.gg/MJkVNzEaer';print('validation and Discord PASS')
 for w in [360,768,1280]:
  p.set_viewport_size({'width':w,'height':850});assert ev('document.documentElement.scrollWidth<=innerWidth');assert ev('document.getElementById("panel").scrollWidth<=document.getElementById("panel").clientWidth+1');print('game width',w,'PASS')
 assert not errors,errors
 p2=b.new_page(accept_downloads=True,viewport={'width':360,'height':800});p2.set_content((root/'不需上傳_開發文件與工具'/'serial-manager.html').read_text());p2.locator('#id').fill('welcome');p2.locator('#title').fill('歡迎禮');p2.locator('#codes').fill('SPROUT-GIFT');p2.locator('#cash').fill('200');p2.locator('#item-ball').fill('2');p2.locator('#save').click();assert '已儲存' in p2.locator('#status').inner_text();assert p2.locator('#id').is_disabled()
 with p2.expect_download() as info:p2.locator('#export').click()
 d=info.value;d.save_as('/tmp/serial351-test-export.json');out=json.loads(Path('/tmp/serial351-test-export.json').read_text());assert out['campaigns'][0]['reward']=={'cash':200,'items':{'ball':2}};assert p.evaluate('a=>T351.parse(a)',out);print('manager export and game compatibility PASS')
 for w in [360,768,1280]:p2.set_viewport_size({'width':w,'height':850});assert p2.evaluate('document.documentElement.scrollWidth<=innerWidth');print('manager width',w,'PASS')
 b.close()
