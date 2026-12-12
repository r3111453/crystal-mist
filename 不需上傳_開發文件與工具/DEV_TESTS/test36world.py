from pathlib import Path
from playwright.sync_api import sync_playwright
s=(Path(__file__).resolve().parents[2]/'index.html').read_text()
import re
s=re.sub(r'<meta http-equiv="Content-Security-Policy" content="[^"]*">','',s)
hooks=r'''
function surfReach393(m,n,land){let q=[],seen=new Set(land);for(let k of land)q.push(k.split(',').map(Number));for(let i=0;i<q.length;i++){let [x,y]=q[i];if(Math.abs(x-n.x)+Math.abs(y-n.y)===1)return true;for(let d of dirs343){let a=x+d[0],b=y+d[1],k=a+','+b;if(!seen.has(k)&&m.tiles[b]?.[a]==='water'&&!m.npcs.some(o=>o.x===a&&o.y===b)){seen.add(k);q.push([a,b])}}}return false}
window.T343={
 init(){let s=fresh(0);s.badges=[1,2,3,4,5,6,7,8];s.champ=true;s.cash=10000;s.won={};for(let i=0;i<17;i++){s.won['r'+i]=true;s.won['rival'+i]=true}load(s);closeUI();return true},
 maps(){let ids=[...Array.from({length:18},(_,i)=>'t'+i),...Array.from({length:17},(_,i)=>'r'+i),...Array.from({length:18},(_,i)=>'h'+i),...Array.from({length:18},(_,i)=>'s'+i),...Array.from({length:17},(_,i)=>i+1).filter(i=>i!==9).map(i=>'g'+i),...Array.from({length:18},(_,i)=>'d'+i),'home','home2','lab','league'];let errors=[],furniture=0,actors=0;for(let id of ids){let m=makeMap(id),seen=reachable343(m),used=new Set();for(let n of m.npcs){let k=n.x+','+n.y;actors++;if(n.fixture343)furniture++;if(used.has(k)||(!n.fixture343&&!freeTile343(m,n.x,n.y))||(!adjacent343(seen,n.x,n.y)&&!(n.marker&&seen.has(k))&&!(n.surf393===true&&id==='t1'&&surfReach393(m,n,seen))))errors.push([id,n.action,k,m.tiles[n.y][n.x]]);used.add(k)}for(let [k,w] of Object.entries(m.warps)){if(!adjacent343(seen,...k.split(',').map(Number)))errors.push([id,'warp',k]);let target=makeMap(w.d);if(!walkable32(target,w.x,w.y)&&!target.warps[w.x+','+w.y])errors.push([id,'arrival',w.d,w.x,w.y])}}return {count:ids.length,actors,furniture,errors}},
 go(id,x=15,y=17){return ledgerScope342('map test',()=>{go(id,x,y);closeUI()})},
 routes(){let out=[];for(let i=0;i<17;i++){let road='r'+i;go(road,7,11);let maps=autoMaps32(road),start=autoPos32(),origin=autoPath32(maps,start,(p,m)=>p.id===road&&m.tiles[p.y][p.x]==='grass',false),h=origin&&autoPath32(maps,origin.goal,autoHealTarget32),back=h&&autoPath32(maps,h.goal,p=>autoSame32(p,origin.goal));out.push([road,!!back])}return out},
 npc(){this.go('t0',15,11);npcTick343();let initial=map.npcs.map(n=>[n.action,n.x,n.y]);for(let i=0;i<80;i++){for(let n of npcActive343)n.due343=0;npcDue343=0;npcTick343()}return {initial,final:map.npcs.map(n=>[n.action,n.x,n.y]),valid:map.npcs.every(n=>n.fixture343||freeTile343(map,n.x,n.y)),unique:new Set(map.npcs.map(n=>n.x+','+n.y)).size===map.npcs.length}},
 state(){return {loop:loopRuns343,cache:!!terrain343,quality:detail28,blocked:ledgerBlocked342,valid:S?ledgerCheck342(inspect341(raw28)):true,loc:S&&S.loc}},
 pc(){let n=map.npcs.find(n=>n.t==='pc343');return ledgerScope342('PC test',()=>interact(n))},
 menu(){menu()},
};for(const k of ['init','routes']){let fn=T343[k];T343[k]=(...args)=>ledgerScope342('world test',()=>fn(...args))}
'''
s=s.replace('wake343();\ndocument.addEventListener', 'wake343();\ndocument.addEventListener') # hook before initial start
s=s.replace('wake343();document.addEventListener(\'visibilitychange\'',hooks+"\nwake343();document.addEventListener('visibilitychange'",1)
assert 'window.T343' in s
s=s.replace('<script>',"<script>Object.defineProperty(window,'localStorage',{value:(()=>{const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()});</script><script>",1)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage']);p=b.new_page(viewport={'width':360,'height':850});errs=[];p.on('pageerror',lambda e:errs.append(str(e)));p.set_content(s);p.wait_for_timeout(200);print('title',p.evaluate('T343.state()'));a=p.evaluate('T343.state().loop');p.wait_for_timeout(1500);assert p.evaluate('T343.state().loop')==a;print('title idle zero');p.evaluate('T343.init()');r=p.evaluate('T343.maps()');print('maps',r);rr=p.evaluate('T343.routes()');print('routes',rr);print('npc',p.evaluate('T343.npc()'));p.evaluate("T343.go('home2',10,8)");p.wait_for_timeout(200);print('home',p.evaluate('T343.state()'));p.evaluate('T343.pc()');print('pc',p.locator('#panel').inner_text());p.wait_for_timeout(200);a=p.evaluate('T343.state().loop');p.wait_for_timeout(1500);assert p.evaluate('T343.state().loop')==a;print('menu idle zero');print('errors',errs);assert not errs;assert not r['errors'];assert all(x[1] for x in rr);b.close()
