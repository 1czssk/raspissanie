/* Run from the project root using Node.js 20+. No network or browser storage. */
'use strict';
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict');
const root='https://example.test/raspissanie/';
const absolute=s=>new URL(s,root).href;
const week=date=>absolute('data/weeks/'+date+'.json');
const fixtures=JSON.parse(fs.readFileSync('data/weeks/manifest.json')).map(w=>w.weekStart);
const [a,b,c,d,now,next]=fixtures;
let time=Date.parse(now+'T12:00:00'),online=true,quota=Infinity,bad=false,notice;
const D=class extends Date{constructor(...args){super(...(args.length?args:[time]));}static now(){return time;}};
const self={registration:{scope:root},clients:{claim(){},matchAll:async()=>[{url:root,postMessage(info){notice=info;}}]},skipWaiting(){},addEventListener(key,fn){this[key]=fn;}};
const urlOf=req=>req.url||req;
const store=new Map();
async function network(req){
  if(!online)throw Error('offline');
  const url=urlOf(req);
  if(!url.startsWith(root))throw Error('external request');
  const file=url.slice(root.length).split('?')[0];
  if(bad&&file.match(/weeks\/20/))return new Response('broken');
  const path=(!file||file.endsWith('/'))?file+'index.html':file;
  return fs.existsSync(path)?new Response(fs.readFileSync(path)):new Response(null,{status:404});
}
class MemoryCache{
  constructor(name){this.name=name;this.rows=new Map();}
  async addAll(reqs){for(const req of reqs){const res=await network(req);assert(res.ok,urlOf(req));await this.put(req,res);}}
  async put(req,res){
    if(this.name.endsWith('weeks-v1') && (quota===0||(!this.rows.has(urlOf(req))&&this.rows.size>=quota)))throw new DOMException('Full','QuotaExceededError');
    this.rows.set(urlOf(req),res.clone());
  }
  async match(req){return this.rows.get(urlOf(req))?.clone();}
  async keys(){return [...this.rows.keys()].map(k=>new Request(k));}
  async delete(req){return this.rows.delete(urlOf(req));}
}
const caches={
  keys:async()=>[...store.keys()],
  open:async name=>{if(!store.has(name))store.set(name,new MemoryCache(name));return store.get(name);},
  delete:async name=>store.delete(name)
};
const context=vm.createContext({self,caches,URL,Request,Response,TextEncoder,console,Date:D,fetch:network});
vm.runInContext(fs.readFileSync('sw.js','utf8'),context);
async function event(name,data={}){
  const waits=[]; let value;
  self[name]({...data,waitUntil:p=>waits.push(p),respondWith:p=>value=p});
  const result=await value;
  await Promise.all(waits);
  return result;
}
const load=url=>event('fetch',{request:new Request(url)});
const check=()=>event('message',{data:{type:'CHECK_WEEK',refresh:true}});
const saved=()=>[...store.get(vm.runInContext('WEEKS',context)).rows.keys()].sort();
function matches(...dates){assert.deepEqual(saved(),dates.map(week).sort());}
async function run(){
  await event('install');await event('activate');
  matches(now);
  online=false;
  for(const key of ['./','index.html','editor/','editor/app.js','data/weeks/manifest.json','assets/themes.css']){
    assert((await load(absolute(key))).ok,key);
  }
  assert.equal((await (await load(week(now))).json()).weekStart,now);
  assert.equal((await load(week(a))).type,'error');
  online=true;
  for(const date of [a,b,c]){time+=1000;assert((await load(week(date))).ok);}
  matches(now,a,b,c);
  time+=1000;online=false;assert((await load(week(a))).ok);
  online=true;time+=1000;await load(week(d));matches(now,a,c,d);
  bad=true;assert.equal((await (await load(week(d))).json()).weekStart,d);bad=false;
  assert.equal(notice.entries.length,4);
  quota=3;time+=1000;await load(week(b));matches(now,b,d);
  quota=0;time+=1000;assert((await load(week(c))).ok);assert(notice.warning);matches(now);
  quota=Infinity;
  for(const date of [a,b,next]){time+=1000;await load(week(date));}
  time=Date.parse(next+'T00:01:00');online=false;
  await check();matches(a,b,now,next);
  time+=86400000;await check();matches(next);
  online=true;time=Date.parse(now+'T15:00:00');
  await check();assert(saved().includes(week(now)));
  await Promise.all([a,b,c,d,next].map(x=>load(week(x))));
  assert.equal(saved().length,4);assert(saved().includes(week(now)));
  const old=await caches.open('raspissanie-html-group-selector-v29-1');
  for(const date of fixtures)await old.put(week(date),await network(week(date)));
  const other='https://example.test/other/app.js';
  await old.put(other,new Response('other project'));
  await event('activate');assert.equal(saved().length,4);assert(saved().includes(week(now)));
  assert.equal((await old.keys()).length,1);assert(await old.match(other));
  await store.get(vm.runInContext('WEEKS',context)).delete(week(next));
  time=Date.parse(next+'T10:00:00');await check();
  assert(saved().includes(week(next)));
  online=false;assert((await load(week(next))).ok);
  console.log('OK: initial offline load, missing archive, LRU, quota, expiration, bad JSON, concurrency, migration, Monday');
}
run().catch(error=>{console.error(error);process.exitCode=1;});
