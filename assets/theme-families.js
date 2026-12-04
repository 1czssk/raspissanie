/* Расписсание: standalone light-weight theme variant controls. */
(()=>{'use strict';
 const key='raspissanie-theme-variants-v1';
 const options={petersburg:[['grey','Серый Петербург'],['white','Белые ночи'],['granite','Дождливый гранит'],['lantern','Огни на Неве']],newyear:[['warm','Новогодняя 1'],['frost','Новогодняя 2'],['pine','Новогодняя 3'],['aurora','Новогодняя 4'],['postcard','Новогодняя 5']]};
 const defaultChoices={petersburg:'grey',newyear:'warm'};
 let stored={};try{stored=JSON.parse(localStorage.getItem(key)||'{}')||{}}catch(_){}
 const root=document.documentElement;
 const getTheme=()=>root.dataset.theme||'standard';
 const save=()=>{try{localStorage.setItem(key,JSON.stringify(stored))}catch(_){}};
 const local=s=>window.RaspI18n?.ready?.()?window.RaspI18n.localize(s):s;
 function render(){
  const theme=getTheme(),choices=options[theme],container=document.getElementById('variantControl'),select=document.getElementById('siteVariant');
  if(!container||!select)return;
  container.hidden=!choices;
  if(!choices){delete root.dataset.variant;clearWinterDecorations();return}
  const selected=choices.some(v=>v[0]===stored[theme])?stored[theme]:defaultChoices[theme];
  root.dataset.variant=selected;
  const label=document.getElementById('variantLabel');if(label)label.textContent=local('Вариант оформления');
  select.innerHTML=choices.map(([value,name])=>`<option value="${value}">${local(name)}</option>`).join('');
  select.value=selected;
  if(theme==='newyear')decorateWinterDays();else clearWinterDecorations();
 }
 function selectVariant(id){const theme=getTheme(),items=options[theme];if(!items?.some(v=>v[0]===id))return;stored[theme]=id;save();render()}
 const results=document.getElementById('results');
 function clearWinterDecorations(){const rows=results||document;rows.querySelectorAll('.winter-day-lights').forEach(n=>n.remove())}
 function decorateWinterDays(){if(getTheme()!=='newyear')return;const region=results||document;
  const colors=['var(--w-lamp1)','var(--w-lamp2)','var(--w-lamp3)','var(--w-lamp4)'];
  region.querySelectorAll('.day-head').forEach(head=>{
   if(head.querySelector('.winter-day-lights'))return;
   const deco=document.createElement('span');deco.className='winter-day-lights';deco.setAttribute('aria-hidden','true');
   for(let i=0;i<8;i++){const light=document.createElement('i');light.style.setProperty('--x',(6+i*11.4)+'%');light.style.setProperty('--y',([11,17,20,19,16,12,17,20][i])+'px');light.style.setProperty('--tilt',((i%3-1)*12)+'deg');light.style.setProperty('--bulb',colors[i%4]);deco.append(light)}
   const ball=document.createElement('b');deco.append(ball);head.prepend(deco);
  });
 }
 function mount(){const select=document.getElementById('siteVariant');if(select)select.onchange=()=>selectVariant(select.value);
  document.getElementById('siteTheme')?.addEventListener('change',()=>queueMicrotask(render));
  window.addEventListener('raspissanie-theme-change',render);
  window.addEventListener('raspissanie-language-change',render);
  if(results){let pending=false;const obs=new MutationObserver(()=>{if(getTheme()!=='newyear'||pending)return;pending=true;requestAnimationFrame(()=>{pending=false;decorateWinterDays()})});obs.observe(results,{childList:true,subtree:true})}
  render();
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mount,{once:true});else mount();
 window.RaspThemeVariants={select:selectVariant,options};
})();