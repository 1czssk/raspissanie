/* Расписсание v30. Published schedules only. Drafts and personal edits live in localStorage. */
'use strict';
const ROOT = new URL(self.registration.scope);
const urlFor = path => new URL(path, ROOT).href;
const PREFIX = 'raspissanie:' + encodeURIComponent(ROOT.pathname) + ':';
const SHELL = PREFIX + 'shell-v30';
const WEEKS = PREFIX + 'weeks-v1';
const LEGACY = 'raspissanie-html-group-selector-v29-1';
const MANIFEST = urlFor('data/weeks/manifest.json');
const LIMIT = 3;
const DAY = 86400000;
const TTL = 7 * DAY;
const CORE = new Set([
  './','index.html','editor/','editor/index.html','editor/app.js','editor/style.css',
  'assets/pwa.js','assets/i18n.js','assets/themes.css','assets/themes.js',
  'assets/theme-families.css','assets/theme-families.js',
  'manifest.webmanifest','assets/raspissanie-mark.svg',
  'assets/icons/icon-192.png','assets/icons/icon-512.png','assets/icons/favicon-48.png',
  'assets/icons/icon-maskable-512.png','assets/icons/apple-touch-icon.png',
  'data/teachers.json','data/subjects.json','data/room-patterns.json',
  'data/weeks/manifest.json','data/i18n/languages.json','data/i18n/ru.json?v=v29-html-allday-20261215'
].map(urlFor));
const weekUrl = date => urlFor('data/weeks/' + date + '.json');
const localPath = url => url.origin===ROOT.origin && url.pathname.startsWith(ROOT.pathname)
  ? url.pathname.slice(ROOT.pathname.length) : '';
const weekKey = url => /^data\/weeks\/(\d{4}-\d{2}-\d{2})\.json$/.exec(localPath(url))?.[1];
const isLocale = url => /^data\/i18n\/[\w-]+\.json$/.test(localPath(url)) && url.searchParams.has('v');

function monday() {
  const d = new Date();
  d.setHours(12,0,0,0);
  d.setDate(d.getDate() - (d.getDay()+6)%7);
  return [d.getFullYear(),String(d.getMonth()+1).padStart(2,'0'),String(d.getDate()).padStart(2,'0')].join('-');
}

// Serialize writes and eviction across tabs. Never run network requests inside this queue.
let pending = Promise.resolve();
function withWeeks(fn) {
  const task = pending.then(async () => fn(await caches.open(WEEKS)));
  pending = task.catch(() => {});
  return task;
}

async function prune(cache, count=LIMIT) {
  const now=Date.now(), current=monday(), entries=[];
  for(const key of await cache.keys()) {
    const week=weekKey(new URL(key.url));
    const response=await cache.match(key);
    if(!response) continue;
    const at=Number(response.headers.get('X-Week-Access'));
    if(!week || (week!==current && (!at || now-at>=TTL))) {
      await cache.delete(key);
      continue;
    }
    entries.push({week,at,bytes:Number(response.headers.get('X-Week-Bytes'))||0});
  }
  const recent=entries.filter(item=>item.week!==current).sort((a,b)=>b.at-a.at);
  for(const item of recent.slice(count)) await cache.delete(weekUrl(item.week));
  return entries.filter(item=>item.week===current).concat(recent.slice(0,count));
}

function pack(body,at) {
  return new Response(body,{headers:{
    'Content-Type':'application/json; charset=utf-8',
    'X-Week-Access':String(at),
    'X-Week-Bytes':String(new TextEncoder().encode(body).length)
  }});
}
async function remember(cache,week,body) {
  const entries=await prune(cache);
  const recent=entries.filter(item=>item.week!==monday() && item.week!==week);
  const at=Math.max(Date.now(),(recent[0]?.at||0)+1);
  // Make room before adding a fourth temporary schedule.
  if(week!==monday() && recent.length>=LIMIT) await cache.delete(weekUrl(recent.at(-1).week));
  try {
    await cache.put(weekUrl(week),pack(body,at));
  } catch(error) {
    if(error.name!=='QuotaExceededError') throw error;
    // Keep the pinned week and any existing copy of the week being refreshed.
    for(const entry of recent.reverse()) {
      if(!await cache.delete(weekUrl(entry.week))) continue;
      try { await cache.put(weekUrl(week),pack(body,at)); return; }
      catch(retry) { if(retry.name!=='QuotaExceededError') throw retry; }
    }
    throw error;
  }
}
function validWeek(data,week) {
  return data?.weekStart===week && data.groups && typeof data.groups==='object' &&
    !Array.isArray(data.groups) && Object.values(data.groups).every(g=>g?.days &&
      Object.values(g.days).every(day=>Array.isArray(day?.lessons)));
}
async function notify(status) {
  for(const client of await self.clients.matchAll({type:'window'})) {
    if(client.url.startsWith(ROOT.href)) client.postMessage({type:'WEEK_INFO',...status});
  }
}
async function report(warning=false) {
  try {
    const entries=await withWeeks(cache=>prune(cache));
    await notify({current:monday(),entries,limit:LIMIT,days:TTL/DAY,warning});
  } catch { await notify({unavailable:true}); }
}

// Fall back when a device is connected to Wi-Fi but the server is unreachable.
function requestOptions(policy) {
  const options={cache:policy};
  if(typeof AbortSignal!=='undefined' && AbortSignal.timeout)options.signal=AbortSignal.timeout(8000);
  return options;
}
async function getWeek(week) {
  let body;
  try {
    const res=await fetch(weekUrl(week),requestOptions('no-store'));
    if(res.ok) {
      const data=await res.json();
      if(validWeek(data,week)) body=JSON.stringify(data);
    }
  } catch { /* Offline, a transient server error, or a broken upload. */ }
  if(body) {
    let warning=false;
    try { await withWeeks(cache=>remember(cache,week,body)); }
    catch { warning=true; }
    await report(warning).catch(()=>{});
    return pack(body,Date.now());
  }
  let copy,warning=false;
  try {
    await withWeeks(async cache=>{
      await prune(cache);
      copy=await cache.match(weekUrl(week));
      if(copy) await remember(cache,week,await copy.clone().text());
    });
  } catch { warning=true; }
  await report(warning).catch(()=>{});
  return copy||Response.error();
}

async function shellResource(request,key,locale=false) {
  let cache;
  try {
    cache=await caches.open(SHELL);
    if(locale) {
      const copy=await cache.match(key);
      if(copy) return copy;
    }
  } catch { /* A working network is enough to use the online app. */ }
  try {
    const response=await fetch(request,requestOptions(key===MANIFEST?'no-store':'no-cache'));
    if(response.ok) {
      if(key===MANIFEST && !Array.isArray(await response.clone().json())) throw Error('manifest');
      if(cache) await cache.put(key,response.clone()).catch(()=>{});
      return response;
    }
    return (cache && await cache.match(key)) || response;
  } catch {
    return (cache && await cache.match(key)) || Response.error();
  }
}

// On a fresh visit the page can fetch its JSON before the worker takes control.
let warming;
async function ensureCurrent(refreshManifest=false) {
  if(warming) return warming;
  warming=(async()=>{
    const current=monday();
    const cache=await caches.open(SHELL);
    const index=refreshManifest ? await shellResource(new Request(MANIFEST),MANIFEST) : await cache.match(MANIFEST);
    const list=index?.ok ? await index.json() : [];
    const rows=await withWeeks(c=>prune(c));
    const saved=rows.find(item=>item.week===current);
    if(list.some(row=>row.weekStart===current) && (!saved || Date.now()-saved.at>15*60000)) {
      await getWeek(current);
    } else await report();
  })().catch(()=>notify({unavailable:true})).finally(()=>{warming=null;});
  return warming;
}

self.addEventListener('install',event=>event.waitUntil((async()=>{
  // Never replace a functional installation with an incomplete shell.
  const cache=await caches.open(SHELL);
  await cache.addAll([...CORE].map(url=>new Request(url,{cache:'reload'})));
  await ensureCurrent();
  await self.skipWaiting();
})()));

async function migrate() {
  const names=await caches.keys();
  for(const name of names) {
    if(name.startsWith(PREFIX+'shell-') && name!==SHELL) await caches.delete(name);
  }
  if(!names.includes(LEGACY)) return;
  const old=await caches.open(LEGACY), shell=await caches.open(SHELL);
  const keys=(await old.keys()).filter(key=>key.url.startsWith(ROOT.href));
  const weeks=keys.filter(key=>weekKey(new URL(key.url)));
  const selected=weeks.filter(key=>weekKey(new URL(key.url))!==monday()).slice(-LIMIT);
  const pinned=weeks.find(key=>weekKey(new URL(key.url))===monday());
  if(pinned) selected.unshift(pinned);
  for(const key of selected) {
    const week=weekKey(new URL(key.url));
    const data=await (await old.match(key))?.json().catch(()=>null);
    if(validWeek(data,week)) await withWeeks(async cache=>{
      if(!await cache.match(weekUrl(week))) await remember(cache,week,JSON.stringify(data));
    });
  }
  for(const key of keys) {
    if(isLocale(new URL(key.url)) && !await shell.match(key)) {
      const response=await old.match(key);
      if(response) await shell.put(key,response);
    }
    await old.delete(key);
  }
  if(!(await old.keys()).length) await caches.delete(LEGACY);
}

self.addEventListener('activate',event=>event.waitUntil((async()=>{
  await migrate().catch(error=>console.warn('Legacy cache',error));
  await self.clients.claim();
  await report();
})()));

self.addEventListener('message',event=>{
  if(event.data?.type==='CHECK_WEEK') event.waitUntil(ensureCurrent(!!event.data.refresh));
});
self.addEventListener('fetch',event=>{
  const request=event.request;
  if(request.method!=='GET') return;
  const url=new URL(request.url);
  if(!url.href.startsWith(ROOT.href)) return;
  const week=weekKey(url);
  if(week) { event.respondWith(getWeek(week)); return; }
  const locale=isLocale(url);
  const key=locale ? url.href : url.origin+url.pathname;
  if(CORE.has(key)||locale) event.respondWith(shellResource(request,key,locale));
});
