import { spawn } from 'child_process';
import fs from 'fs';
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9353;
const URL = 'file:///' + process.cwd().replace(/\\/g,'/') + '/index.html';
const chrome = spawn(CHROME, ['--headless=new','--disable-gpu','--no-sandbox','--disable-dev-shm-usage','--remote-debugging-port='+PORT,'--window-size=1400,1200','about:blank'],{stdio:'ignore'});
const sleep = ms => new Promise(r=>setTimeout(r,ms));
let ws, id=0; const pending=new Map(); const errs=[];
function send(method, params){ return new Promise(res=>{ const mid=++id; pending.set(mid,res); ws.send(JSON.stringify({id:mid,method,params:params||{}})); }); }
const main = async () => {
  for(let i=0;i<40;i++){ try{ await fetch('http://127.0.0.1:'+PORT+'/json/version'); break; }catch(e){ await sleep(300); } }
  const tabs = await (await fetch('http://127.0.0.1:'+PORT+'/json/list')).json();
  ws = new WebSocket(tabs.find(x=>x.type==='page').webSocketDebuggerUrl);
  await new Promise(r=>ws.onopen=r);
  ws.onmessage = ev => { const m = JSON.parse(ev.data); if(m.id && pending.has(m.id)){ pending.get(m.id)(m.result); pending.delete(m.id); }
    else if(m.method === 'Runtime.exceptionThrown'){ errs.push(m.params.exceptionDetails.text); }
    else if(m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error'){ errs.push(m.params.args.map(a=>a.value||a.description).join(' ')); } };
  await send('Page.enable'); await send('Runtime.enable');
  await send('Page.navigate', {url: URL}); await sleep(1200);
  const ev = async expr => { const r = await send('Runtime.evaluate', {expression: expr, returnByValue:true}); if(r.exceptionDetails) return {err:r.exceptionDetails.text}; return r.result.value; };
  const shot = async (name) => { const r = await send('Page.captureScreenshot', {format:'png'}); fs.writeFileSync(name, Buffer.from(r.data,'base64')); };

  const views = await ev('Array.from(document.querySelectorAll("#tabs .tab")).map(b=>b.dataset.v)');
  console.log('views', views.length, views.join(','));
  let bad = [];
  for(const v of views){
    const res = await ev(`(() => { document.querySelector('#tabs .tab[data-v="${v}"]').click(); const el=document.getElementById('view'); return {len: el.innerHTML.length, bad: /undefined|NaN|\\[object/.test(el.innerText)}; })()`);
    if(res.err || res.bad || res.len < 40) bad.push(v + JSON.stringify(res));
  }
  console.log('view errors:', bad.length ? bad.join(' | ') : 'none');

  // 搭配：look 组
  const look = await ev(`(() => {
    document.querySelector('#tabs .tab[data-v="colloc"]').click();
    const q = document.getElementById('cl-q'); q.value='look'; q.dispatchEvent(new Event('input'));
    const txt = document.getElementById('cl-out').innerText;
    const cnt = document.getElementById('cl-cnt').textContent;
    return {cnt, hasLookInto: txt.includes('look into'), hasLookIn: txt.includes('look in'), hasLookOut: txt.includes('look out'), hasAt: txt.includes('look at'), first: txt.slice(0,80)};
  })()`);
  console.log('colloc look:', JSON.stringify(look));
  await shot('.tmp-shot-colloc.png');
  // 搭配：从句介词
  const cp = await ev(`(() => { document.querySelector('[data-clm="clause"]').click(); const t=document.getElementById('cl-out').innerText; return {len:t.length, inWhat:t.includes('in what'), forWhat:t.includes('for what'), withWhat:t.includes('with what'), inThat:t.includes('in that'), rows:document.querySelectorAll('#cl-out tr').length}; })()`);
  console.log('clause prep:', JSON.stringify(cp));
  // 搭配：形容词
  const adj = await ev(`(() => { document.querySelector('[data-clm="adj"]').click(); return {cnt:document.getElementById('cl-cnt').textContent, groups:document.querySelectorAll('.sec-t').length}; })()`);
  console.log('adj:', JSON.stringify(adj));
  // 句型转换
  const xf = await ev(`(() => { document.querySelector('#tabs .tab[data-v="xform"]').click(); return {rows:document.querySelectorAll('#xf-out tr').length, txt:document.getElementById('xf-out').innerText.slice(0,60)}; })()`);
  console.log('xform:', JSON.stringify(xf));
  await shot('.tmp-shot-xform.png');
  // 组卷台：勾全
  const paper = await ev(`(() => { document.querySelector('#tabs .tab[data-v="paper"]').click(); document.querySelectorAll('.p-tcb').forEach(c=>c.checked=true); document.getElementById('p-n').value=16; document.getElementById('p-gen').click(); return {n:document.querySelectorAll('.pq').length, types:new Set(window.__paper.map(i=>i.type)).size}; })()`);
  console.log('paper:', JSON.stringify(paper));
  await shot('.tmp-shot-paper.png');
  console.log('events:', errs.length ? errs.slice(0,6).join(' | ') : 'none');
  ws.close(); chrome.kill();
};
main().catch(e=>{ console.error('fatal', e); try{chrome.kill();}catch(_){} process.exit(1); });
