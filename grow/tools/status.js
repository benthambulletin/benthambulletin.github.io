// Works out each tent's card colour for the Home Screen widget, by running the garden page's own script outside a browser.
// usage: node status.js GROW_DIR   -> prints the JSON for status.json. It reads index.html, board.json and live.json. It writes nothing.
const fs=require('fs'),path=require('path'),vm=require('vm');
const dir=process.argv[2]||path.join(__dirname,'..');
const html=fs.readFileSync(path.join(dir,'index.html'),'utf8');
const scripts=[...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m=>m[1]);
const NULLS=new Set(['firstChild','lastChild','nextSibling','previousSibling','firstElementChild','nextElementSibling','then','hidden']);
const stub=()=>{const f=function(){};return new Proxy(f,{
  get(_,k){if(k===Symbol.toPrimitive)return()=>'';if(k===Symbol.iterator)return function*(){};if(typeof k==='symbol')return undefined;
    if(NULLS.has(k))return k==='hidden'?false:null;if(k==='length')return 0;return stub()},
  set(){return true},apply(){return stub()},construct(){return stub()},has(){return true}})};
const file=u=>{const n=String(u).split('?')[0].replace(/^\.?\//,'');if(!/^[a-z.]+\.json$/.test(n))throw new Error('not a board file');return fs.readFileSync(path.join(dir,n),'utf8')};
const store={};
const win={console:{log(){},warn(){},error(){}},Intl,Math,JSON,Promise,
  fetch:u=>new Promise((ok,no)=>{try{const t=file(u);ok({ok:true,status:200,json:()=>Promise.resolve(JSON.parse(t))})}catch(e){no(e)}}),
  setTimeout:()=>0,clearTimeout(){},setInterval:()=>0,clearInterval(){},requestAnimationFrame:()=>0,
  addEventListener(){},removeEventListener(){},matchMedia:()=>({matches:false,addEventListener(){},addListener(){}}),
  localStorage:{getItem:k=>k in store?store[k]:null,setItem(k,v){store[k]=String(v)},removeItem(k){delete store[k]}},
  location:{hash:'#tents',href:'',search:'',pathname:'/grow/'},history:{pushState(){},replaceState(){},back(){},state:null},
  navigator:{userAgent:'status',standalone:false},document:stub(),innerHeight:852,innerWidth:393,scrollTo(){},getComputedStyle:()=>stub()};
win.window=win;win.globalThis=win;win.self=win;
const ctx=vm.createContext(win);
const kill=setTimeout(()=>{console.error('status: timed out');process.exit(3)},20000);
try{scripts.forEach(s=>vm.runInContext(s,ctx,{timeout:8000}))}catch(e){console.error('status: page script failed: '+(e&&e.message));process.exit(2)}
// the page loads its two files through promises; give them a few turns, then read the result
(async()=>{for(let i=0;i<50;i++)await null;await new Promise(r=>setImmediate(r));for(let i=0;i<50;i++)await null;
  let rows,next=[];try{rows=vm.runInContext('window.__gardenStatus()',ctx,{timeout:8000});next=vm.runInContext('window.__gardenNext()',ctx,{timeout:8000})}catch(e){console.error('status: '+(e&&e.message));process.exit(2)}
  const L=JSON.parse(fs.readFileSync(path.join(dir,'live.json'),'utf8'));
  if(!Array.isArray(rows)||!rows.length||rows.some(r=>!/^(green|yellow|red)$/.test(r.lvl))){console.error('status: no tents');process.exit(2)}
  const num=v=>typeof v==='number'&&isFinite(v)?v:null;
  rows=rows.map(r=>({id:String(r.id),name:String(r.name).slice(0,24),lvl:r.lvl,note:r.note===true,line:String(r.line||'').slice(0,80),f:num(r.f),h:num(r.h),lit:r.lit==='on'||r.lit==='off'?r.lit:null,st:String(r.st||'').slice(0,16),day:num(r.day),ms:String(r.ms||'').slice(0,10),due:r.due===true}));
  next=(Array.isArray(next)?next:[]).filter(e=>/^\d{4}-\d{2}-\d{2}$/.test(e.d)).map(e=>({d:e.d,t:String(e.t).slice(0,120)}));
  process.stdout.write(JSON.stringify({updated:L.updated||null,tents:rows,next}));clearTimeout(kill)})();
