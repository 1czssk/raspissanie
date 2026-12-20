/* Shared PWA installation/registration; works under a GitHub Pages subfolder. */
(() => {
  'use strict';
  const isWeb = location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  if (!isWeb || !('serviceWorker' in navigator)) return;
  const isEditor = location.pathname.replace(/\/$/,'').endsWith('/editor') || location.pathname.includes('/editor/');
  const swPath = isEditor ? '../sw.js' : './sw.js';
  // Only the hosted app registers a worker. Standalone HTML already embeds every week.
  const panel=document.getElementById('weekCache');
  const title=document.getElementById('cacheTitle');
  const body=document.getElementById('cacheDetails');
  let lastInfo;
  const text=(ru,en)=>['ru','ru-pre','ru-old','bxr','ns84'].includes(window.RaspI18n?.language()||'ru')?ru:en;
  const label=iso=>iso.slice(8,10)+'.'+iso.slice(5,7);
  function display(info) {
    if(!panel || !info) return;
    lastInfo=info;
    panel.hidden=false;
    const entries=info.entries||[];
    const pinned=entries.some(row=>row.week===info.current);
    const kb=Math.ceil(entries.reduce((sum,row)=>sum+row.bytes,0)/1024);
    panel.classList.toggle('cache-warning',!!(info.unavailable||info.warning));
    if(info.unavailable) {
      title.textContent=text('Офлайн-кэш недоступен','Offline cache unavailable');
      body.textContent=text('Проверьте свободное место и разрешения браузера. Для работы без сети можно открыть автономный HTML.','Check storage space and browser permissions. You can also use the standalone HTML offline.');
      return;
    }
    const current=pinned?text('Текущая неделя сохранена офлайн','Current week available offline'):
      text('Текущей недели пока нет в кэше','Current week not cached yet');
    title.textContent=info.warning?text('Не удалось обновить кэш. Проверьте свободное место.','Cache update failed. Check free space.'):
      current+' · '+kb+text(' КБ',' KB');
    const dates=entries.map(item=>label(item.week)).join(', ')||'—';
    body.textContent=text(
      'Недели без сети (даты начала) — '+dates+'. Храним текущую неделю и до '+info.limit+' других. Временные копии удаляются через '+info.days+' дней без просмотра при следующем запуске или обращении к расписанию. Размер указан только для данных недель. Правки и черновики хранятся отдельно.',
      'Offline weeks (start dates) — '+dates+'. We keep this week and up to '+info.limit+' others. Temporary copies expire after '+info.days+' days without a visit and are cleaned on the next launch or schedule request. Size covers week data only. Local edits and drafts are separate.'
    );
  }
  const sw=navigator.serviceWorker;
  sw.addEventListener('message',event=>{
    if(event.data?.type==='WEEK_INFO') display(event.data);
  });
  const check=(refresh=false)=>sw.controller?.postMessage({type:'CHECK_WEEK',refresh});
  sw.addEventListener('controllerchange',()=>check());
  window.addEventListener('raspissanie-language-change',()=>display(lastInfo));
  window.addEventListener('online',()=>check(true));
  let day=new Date().toDateString();
  function checkDate(){
    const today=new Date().toDateString();
    if(today!==day){day=today;check(true);}
  }
  document.addEventListener('visibilitychange',()=>{
    if(!document.hidden){checkDate();check();}
  });
  function midnight(){
    const next=new Date();
    next.setHours(24,0,2,0);
    setTimeout(()=>{checkDate();midnight();},next.getTime()-Date.now());
  }
  midnight();
  sw.register(swPath,{updateViaCache:'none'}).then(reg=>{
    const incoming=reg.installing;
    if(incoming && !reg.active)incoming.addEventListener('statechange',()=>{
      if(incoming.state==='redundant' && !reg.active)display({unavailable:true});
    });
    return sw.ready;
  }).then(reg=>{
    reg.active?.postMessage({type:'CHECK_WEEK',refresh:true});
  }).catch(()=>display({unavailable:true}));
  let deferredPrompt = null;
  const installBtn = document.getElementById('installAppBtn');
  window.addEventListener('beforeinstallprompt', event => {event.preventDefault();deferredPrompt=event;});
  window.addEventListener('appinstalled', () => {deferredPrompt=null;if(installBtn) installBtn.textContent='Приложение установлено';});
  if(installBtn) installBtn.addEventListener('click',async () => {
    if(deferredPrompt) {
      const ev=deferredPrompt;deferredPrompt=null;await ev.prompt();
    } else {
      const msg=/iPad|iPhone|iPod/.test(navigator.userAgent)
        ? 'iPhone/iPad: откройте «Поделиться» → «На экран Домой» в Safari.'
        : 'В меню браузера выберите «Установить приложение» или «Добавить на главный экран». Для установки откройте опубликованный HTTPS-сайт.';
      alert(msg);
    }
  });
})();
