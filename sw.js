/* Расписсание: lean offline-first PWA. Weeks and other locales are cached on demand. */
const CACHE_NAME='raspissanie-html-all-day-archive-lsd-v29';
const CORE=[
 './','./index.html','./editor/','./editor/index.html','./editor/app.js','./editor/style.css',
 './assets/pwa.js','./assets/i18n.js','./assets/themes.css','./assets/themes.js',
 './assets/theme-families.css','./assets/theme-families.js',
 './manifest.webmanifest','./assets/raspissanie-mark.svg',
 './assets/icons/icon-192.png','./assets/icons/icon-512.png',
 './assets/icons/icon-maskable-512.png','./assets/icons/apple-touch-icon.png',
 './data/teachers.json','./data/subjects.json','./data/room-patterns.json',
 './data/weeks/manifest.json','./data/i18n/languages.json','./data/i18n/ru.json?v=v29-html-allday-20261215'
];
const BASE=new URL(self.registration.scope);
const scoped=rel=>new URL(rel,BASE).href;
const inScope=url=>url.origin===self.location.origin&&url.pathname.startsWith(BASE.pathname);
const archivePath=url=>/\/data\/weeks\/\d{4}-\d{2}-\d{2}\.json$/.test(url.pathname);
const languagePath=url=>/\/data\/i18n\/[^/]+\.json$/.test(url.pathname)&&url.searchParams.has('v');
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const cache=await caches.open(CACHE_NAME);
 await Promise.allSettled(CORE.map(rel=>cache.add(scoped(rel))));
 await self.skipWaiting();
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{
 const dest=await caches.open(CACHE_NAME);
 for(const name of (await caches.keys()).filter(x=>x.startsWith('raspissanie-')&&x!==CACHE_NAME)){
  const prev=await caches.open(name);
  for(const request of await prev.keys()){
   const url=new URL(request.url);
   if(!(archivePath(url)||languagePath(url)))continue;
   if(!await dest.match(request)){const response=await prev.match(request);if(response)await dest.put(request,response)}
  }
  await caches.delete(name);
 }
 await self.clients.claim();
})()));
self.addEventListener('fetch',event=>{
 const request=event.request;if(request.method!=='GET')return;
 const url=new URL(request.url);if(!inScope(url))return;
 event.respondWith((async()=>{
  const cache=await caches.open(CACHE_NAME);
  // Immutable versioned locale packs never re-download once fetched.
  if(languagePath(url)){const hit=await cache.match(request);if(hit)return hit}
  try{const response=await fetch(request);
   if(response.ok)event.waitUntil(cache.put(request,response.clone()));
   return response;
  }catch(_){
   const cached=await cache.match(request);if(cached)return cached;
   if(request.mode==='navigate'){
    const fallback=url.pathname.includes('/editor/')?'./editor/index.html':'./index.html';
    const page=await cache.match(scoped(fallback));if(page)return page;
   }
   return Response.error();
  }
 })());
});
