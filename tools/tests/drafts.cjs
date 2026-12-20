/* Small DOM/storage doubles for exercising actual app scripts. Run with Node.js 20+. */
const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict')
const read=path=>fs.readFileSync(path,'utf8'), J=path=>JSON.parse(read(path))
const mf=J('data/weeks/manifest.json'), start=mf[4].weekStart
const mockDate=class extends Date {constructor(...a){super(...(a.length?a:['2026-12-18T12:00:00+03:00']))}}
function el(){return {textContent:'',value:'',classList:{add(){},remove(){},toggle(){}},addEventListener(){},setAttribute(){},querySelectorAll(){return []},querySelector(){return null},closest(){return {}},close(){},showModal(){},scrollIntoView(){},insertAdjacentHTML(){},style:{},dataset:{}}}
const event={preventDefault(){}}
const getBundle=(page,id)=>JSON.parse(read(page).split('id="'+id+'"')[1].split('</script>')[0].replace(/^[^>]*>/,''))
async function boot(editor,storage={},offline=false,customFetch=null){
 const elems={scheduleGrid:{tHead:el(),tBodies:[el()]}}
 if(offline){
   if(editor)elems.embeddedEditorData={textContent:JSON.stringify(getBundle('editor-offline.html','embeddedEditorData'))}
   else elems.embeddedArchive={textContent:JSON.stringify(getBundle('offline.html','embeddedArchive'))}
 }
 const $=key=>['embeddedArchive','embeddedEditorData','switchAll'].includes(key)?elems[key]||null:elems[key]??=el()
 const document={readyState:'loading',getElementById:$,documentElement:el(),addEventListener(){},querySelector:()=>null,querySelectorAll:()=>[]}
 const bundle=J('data/i18n.json')
 if(!offline)bundle.translations={ru:bundle.translations.ru}
 const ctx=vm.createContext({testBundle:bundle,document,customFetch,window:{addEventListener(){}},console:{error:console.error,warn(){}},Date:mockDate,requestAnimationFrame:()=>{},setTimeout(){},clearTimeout(){},confirm(){return true},localStorage:{
    get length(){return Object.keys(storage).length},key:i=>Object.keys(storage)[i],
    getItem:k=>storage[k]||null,
    setItem(k,v){if(storage.full)throw Error('QuotaExceededError');storage[k]=v},
    removeItem:k=>delete storage[k]
  },fetch:customFetch|| (async url=>({ok:true,json:async()=>J(url.replace(/^\.{1,2}\//,''))}))})
 const run=source=>vm.runInContext(source,ctx,{timeout:10000})
 run(read('assets/i18n.js').replaceAll("let language='ru', bundle=null","let language='ru', bundle=testBundle"))
 let source=offline?read(editor?'editor-offline.html':'offline.html').split('<script>').at(-1).split('</script>')[0]:
   editor?read('editor/app.js'):read('index.html').split('  <script>')[1].split('</script>')[0]
 source=source.slice(0,source.lastIndexOf('init()'))+'return {state,init,$,'+(editor?'getWeek,createWeek,saveLesson,checkWeek,chooseWeek,normalizeWeek,validity,fromRows,parseCSV,applyStage,storageKey,markDirty,discardDraft,getDates':'filtered,loadWeekAsync,save,saveEdit,render,teacherForLesson,passes,lessonRows,key,jumpToday')+'}})()'
 const app=run(source)
 await app.init()
 if(editor)assert(app.state.initialized);else assert(app.state.data||customFetch)
 return app
}
async function editorTests(offline) {
  const d='2026-12-28',storage={};
  const a=await boot(true,storage,offline);
  assert.equal(a.state.active,start);
  a.$('newWeekDate').value=d;a.$('newWeekMethod').value='blank';a.createWeek(event);
  a.state.editing={group:'301',date:d,id:null};
  for(const [id,val] of Object.entries({lessonSubject:'Тестовая дисциплина',lessonNumber:'1',lessonKind:'lesson',lessonTeacher:'',lessonRoom:'42'}))a.$(id).value=val;
  a.saveLesson(event);
  assert(a.$('weekSelect').innerHTML.includes(d));
  const b=await boot(true,storage,offline);
  assert.equal(b.state.active,d);
  assert.equal(b.getWeek().groups['301'].days[d].lessons[0].subject,'Тестовая дисциплина');
  assert(b.$('weekSelect').innerHTML.includes('черновик'));
  assert.equal(b.$('discardDraft').hidden,false);
  // Before v30 there was no "last draft" key.
  delete storage['raspissanie-editor-last-draft-v1'];
  storage[b.storageKey('2027-01-04')]='{';
  storage[b.storageKey('2027-01-11')]=storage[b.storageKey(d)];
  const c=await boot(true,storage,offline);
  assert(c.getDates().includes(d));assert(!c.getDates().includes('2027-01-04'));assert(!c.getDates().includes('2027-01-11'));
  await c.chooseWeek(d);assert.equal(c.state.active,d);
  storage['raspissanie-local-v3:'+d]='viewer';
  await c.discardDraft();
  assert(!c.getDates().includes(d));assert.equal(storage['raspissanie-local-v3:'+d],'viewer');
  await c.chooseWeek(start);
  c.getWeek().groups['101'].days[start].lessons[0].room='123';c.markDirty();
  const failWeeks=async url=>{
    if(url.includes('weeks/20'))throw Error('offline');
    return {ok:true,json:async()=>J(url.replace(/^\.{1,2}\//,''))};
  };
  const e=await boot(true,storage,offline,failWeeks);
  assert.equal(e.getWeek().groups['101'].days[start].lessons[0].room,'123');
  storage.full=true;e.getWeek().groups['101'].days[start].lessons[0].room='444';e.markDirty();
  assert.equal(e.$('dirtyBadge').textContent,'Не сохранено');
  assert.equal(JSON.parse(storage[e.storageKey(start)]).groups['101'].days[start].lessons[0].room,'123');
  delete storage.full;e.markDirty();assert.equal(e.$('dirtyBadge').textContent,'Локальный черновик');
  assert.equal(JSON.parse(storage[e.storageKey(start)]).groups['101'].days[start].lessons[0].room,'444');
  console.log(offline?'embedded':'web','editor OK: new/old/malformed drafts, local precedence, deletion, quota retry');
}
async function viewerTests(offline) {
  const storage={},a=await boot(false,storage,offline);
  for(const m of mf){
    await a.loadWeekAsync(m.weekStart);
    assert.equal(a.state.week,m.weekStart);
    assert.equal((a.$('results').innerHTML.match(/<tr class=/g)||[]).length,a.filtered().length);
  }
  await a.loadWeekAsync(start);
  a.state.data.groups['101'].days[start].lessons[0].room='999';assert(a.save());
  const network=async url=>{
    if(url.includes('weeks/20'))throw Error('missing');
    return {ok:true,json:async()=>J(url.replace(/^\.{1,2}\//,''))};
  };
  const b=await boot(false,storage,offline,network);
  assert.equal(b.state.data.groups['101'].days[start].lessons[0].room,'999');
  if(!offline){
    assert.equal(await b.loadWeekAsync(mf[0].weekStart),false);
    assert.equal(b.state.week,start);
    assert(b.$('messageArea').innerHTML.includes('Не удалось открыть неделю'));
  }
  storage.full=true;assert.equal(b.save(),false);b.render();
  assert(b.$('messageArea').innerHTML.includes('Не удалось сохранить'));
  console.log(offline?'embedded':'web','viewer OK: all published weeks, local overrides, unavailable week, storage failure');
}
(async()=>{
  for(const offline of [false,true]){await editorTests(offline);await viewerTests(offline);}
})().catch(err=>{console.error(err);process.exitCode=1;});
