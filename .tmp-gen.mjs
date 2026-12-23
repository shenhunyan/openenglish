import fs from 'fs';
import vm from 'vm';
const html = fs.readFileSync('index.html','utf8');
const code = html.match(/<script>([\s\S]*?)<\/script>/)[1];
function fakeEl(){ return new Proxy({}, { get(t,k){ if(k==='classList') return {add(){},remove(){},toggle(){},contains(){return false}}; if(k==='style') return {}; if(k==='dataset') return {}; if(k==='value'||k==='textContent'||k==='innerHTML') return ''; if(k==='checked') return false; if(k==='length') return 0; return function(){ return fakeEl(); }; }, set(){ return true; } }); }
const sb = { console, Math, JSON, Array, Object, String, Number, Boolean, Date, Set, Map, RegExp, Error, isNaN, parseInt, parseFloat,
  window:{}, navigator:{}, localStorage:{getItem(){return null},setItem(){},removeItem(){}},
  document:{querySelector(){return fakeEl()},querySelectorAll(){return []},addEventListener(){},createElement(){return fakeEl()},body:fakeEl()} };
sb.window = sb; sb.globalThis = sb;
vm.createContext(sb);
vm.runInContext(code + '\n;globalThis.__PT = PAPER_TYPES;globalThis.__VIEWS = VIEWS;', sb);
const OE = sb.OE;
const TYPES = Object.keys(sb.__PT);
let bad = 0, total = 0, issues = [];
const levels = [['小学'], ['初中'], ['高中'], ['小学','初中','高中']];
for(const t of TYPES){
  for(const g of levels){
    for(let k=0;k<40;k++){
      const items = OE.paper({g, n:12, seed: 't-'+t+'-'+g.join('')+'-'+k, types:{[t]:true}});
      total += items.length;
      if(items.length !== 12){ issues.push('LEN '+t+' '+g+' '+items.length); bad++; continue; }
      const sQ = new Set();
      for(const it of items){
        if(sQ.has(it.q)){ issues.push('DUP '+t+' '+it.q); bad++; }
        sQ.add(it.q);
        if(!it.opts || it.opts.length !== 4){ issues.push('OPTS '+t+' '+it.q+' '+(it.opts&&it.opts.length)); bad++; }
        const u = new Set(it.opts); if(u.size !== 4){ issues.push('UNIQ '+t+' '+it.q+' '+JSON.stringify(it.opts)); bad++; }
        if(it.a < 0 || it.a > 3){ issues.push('ANSIDX '+t+' '+it.q); bad++; }
        if(it.ans && it.opts[it.a] !== it.ans){ issues.push('ANSVAL '+t+' '+it.q+' '+it.ans+' != '+it.opts[it.a]); bad++; }
        if(!it.tip){ issues.push('NOTIP '+t+' '+it.q); bad++; }
      }
    }
  }
}
console.log('types', TYPES.length, 'total', total, 'bad', bad);
console.log(issues.slice(0,12).join('\n'));
// 混卷
const mix = OE.paper({g:['小学','初中','高中'], n:30, seed:'mix', types:Object.fromEntries(TYPES.map(t=>[t,true]))});
const cnt = {}; mix.forEach(i => cnt[i.type] = (cnt[i.type]||0)+1);
console.log('mix', mix.length, JSON.stringify(cnt));
console.log('stats', JSON.stringify(OE.stats()));
