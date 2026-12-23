import { spawn } from 'child_process';
import fs from 'fs';
const CHROME='C:/Program Files/Google/Chrome/Application/chrome.exe'; const PORT=9355;
const URL='file:///'+process.cwd().replace(/\\/g,'/')+'/index.html';
const chrome=spawn(CHROME,['--headless=new','--disable-gpu','--no-sandbox','--disable-dev-shm-usage','--remote-debugging-port='+PORT,'--window-size=1400,1300','about:blank'],{stdio:'ignore'});
const sleep=ms=>new Promise(r=>setTimeout(r,ms)); let ws,id=0; const pending=new Map(); const errs=[];
const send=(m,p)=>new Promise(res=>{const i=++id;pending.set(i,res);ws.send(JSON.stringify({id:i,method:m,params:p||{}}));});
const main=async()=>{
  for(let i=0;i<40;i++){ try{ await fetch('http://127.0.0.1:'+PORT+'/json/version'); break; }catch(e){ await sleep(300); } }
  const tabs=await (await fetch('http://127.0.0.1:'+PORT+'/json/list')).json();
  ws=new WebSocket(tabs.find(x=>x.type==='page').webSocketDebuggerUrl);
  await new Promise(r=>ws.onopen=r);
  ws.onmessage=ev=>{const m=JSON.parse(ev.data); if(m.id&&pending.has(m.id)){pending.get(m.id)(m.result);pending.delete(m.id);}
    else if(m.method==='Runtime.exceptionThrown'){errs.push(m.params.exceptionDetails.text);}};
  await send('Page.enable'); await send('Runtime.enable');
  await send('Page.navigate',{url:URL}); await sleep(1200);
  const ev=async e=>{const r=await send('Runtime.evaluate',{expression:e,returnByValue:true}); if(r.exceptionDetails)return{err:r.exceptionDetails.text}; return r.result.value;};
  const shot=async n=>{const r=await send('Page.captureScreenshot',{format:'png'}); fs.writeFileSync(n,Buffer.from(r.data,'base64'));};
  const views=await ev('Array.from(document.querySelectorAll("#tabs .tab")).map(b=>b.dataset.v)');
  console.log('views',views.length,views.join(','));
  // in 反查
  const r1=await ev(`(()=>{document.querySelector('#tabs .tab[data-v="pidx"]').click(); const sel=document.getElementById('pi-sel'); sel.value='in'; sel.dispatchEvent(new Event('change')); const t=document.getElementById('pi-out').innerText; return {cnt:document.getElementById('pi-cnt').textContent, has:['come in','take in','give in','look in','result in','in time','in front of'].filter(x=>t.includes(x)), rows:document.querySelectorAll('#pi-out tr').length, head:t.slice(0,70)};})()`);
  console.log('in:',JSON.stringify(r1));
  await shot('.tmp-shot-in.png');
  // up / out / off / to
  for(const w of ['up','out','off','to','for','with']){
    const r=await ev(`(()=>{const sel=document.getElementById('pi-sel'); sel.value='${w}'; sel.dispatchEvent(new Event('change')); const t=document.getElementById('pi-out').innerText; return {w:'${w}', n:document.getElementById('pi-cnt').textContent, rows:document.querySelectorAll('#pi-out tr').length};})()`);
    console.log(JSON.stringify(r));
  }
  // 义项
  const r2=await ev(`(()=>{const sel=document.getElementById('pi-sel'); sel.value='in'; sel.dispatchEvent(new Event('change')); document.querySelector('[data-pim="sense"]').click(); const t=document.getElementById('pi-out').innerText; return {rows:document.querySelectorAll('#pi-out tr').length, hasIn:t.includes('在……里面'), hasAt:t.includes('在……之内')};})()`);
  console.log('sense in:',JSON.stringify(r2));
  // 词义项 up
  const r3=await ev(`(()=>{document.querySelector('[data-pim="all"]').click(); const sel=document.getElementById('pi-sel'); sel.value='up'; sel.dispatchEvent(new Event('change')); document.querySelector('[data-pim="sense"]').click(); return {rows:document.querySelectorAll('#pi-out tr').length, txt:document.getElementById('pi-out').innerText.slice(0,40)};})()`);
  console.log('sense up:',JSON.stringify(r3));
  // 自定义输入 take
  const r4=await ev(`(()=>{const q=document.getElementById('pi-q'); q.value='take'; q.dispatchEvent(new Event('input')); return {cnt:document.getElementById('pi-cnt').textContent, rows:document.querySelectorAll('#pi-out tr').length, hasTakeOff:document.getElementById('pi-out').innerText.includes('take off')};})()`);
  console.log('input take:',JSON.stringify(r4));
  // 搜索 in
  const r5=await ev(`(()=>{document.querySelector('#tabs .tab[data-v="home"]').click(); const s=document.getElementById('sq'); s.value='in'; s.dispatchEvent(new Event('input')); return document.getElementById('sres').innerText.slice(0,120);})()`);
  console.log('search in:',JSON.stringify(r5));
  console.log('events:',errs.length?errs.slice(0,5).join(' | '):'none');
  ws.close(); chrome.kill();
};
main().catch(e=>{console.error(e);try{chrome.kill();}catch(_){}process.exit(1);});
