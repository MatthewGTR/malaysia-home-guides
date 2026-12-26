/**
 * Offline tests for the ReaderPrivacy storage contract.
 *   node scripts/check_privacy.cjs src/privacy.js
 * No DOM engine, network calls, cookies or persistent files.
 */
'use strict'
const fs = require('node:fs')
const path = require('node:path')
const vm = require('node:vm')
const assert = require('node:assert/strict')
const src = process.argv[2] || path.resolve(__dirname,'../src/privacy.js')
if(!src || !fs.existsSync(src)) throw Error('Expected src/privacy.js, supply the path as the first argument')
const script = new vm.Script(fs.readFileSync(src,'utf8'), {filename: path.basename(src)})
const title='Sarawak River Post'
const other='Sabah & Labuan Signal'
const prefix=(name=title)=>'edition.'+name+'.'
const saved={'/zh/bintulu-kuching-terrace-sales.html':'3f9a8a3e45e3'}
const town={id:'3'}
const scenarios={A:[500000],B:[600000]}
const prefs={saved,town,scenarios}
const keys=Object.keys(prefs)
const stamp=Date.UTC(2026,11,26,12,0,0)
const day=24*3600*1000
const plain=o=>o===undefined?o:JSON.parse(JSON.stringify(o))
function fakeStorage(){
  const bag = new Map()
  const ops=[]
  return {
    bag,ops,
    getItem(k){ ops.push(['get',k]); return bag.get(k)??null },
    setItem(k,v){ ops.push(['set',k,String(v)]);bag.set(String(k),String(v)) },
    removeItem(k){ ops.push(['del',k]);bag.delete(String(k)) },
    clear(){ throw Error('Never use localStorage.clear() on a shared origin') },
    key(n){ return Array.from(bag.keys())[n]??null },
    get length(){ return bag.size }
  }
}
function start(storage,{name=title,time=stamp,blocked=false,ui=null}={}){
  const handlers={}
  function listen(k,fn){(handlers[k]??=[]).push(fn)}
  function dispatch(event){for(const fn of handlers[event.type]||[])fn(event);return true}
  class FakeDate extends Date {
    constructor(...args){super(...(args.length?args:[time]))}
    static now(){return time}
  }
  class Event {constructor(type,props){this.type=type;Object.assign(this,props)}}
  function element(){
    return {
      dataset:{},style:{setProperty(k,v){this[k]=v}},classList:{toggle(){},add(){},remove(){},contains(){return false}},
      setAttribute(){},removeAttribute(){},addEventListener(){},removeEventListener(){},
      insertAdjacentHTML(){},append(){},appendChild(){},remove(){},showModal(){this.open=true},close(){this.open=false},focus(){},
      querySelector(){return null},querySelectorAll(){return []},
    }
  }
  const document={
    ...element(), addEventListener:listen, dispatchEvent:dispatch,
    readyState:'loading',documentElement:{...element(),lang:'en'},body:element(),
    createElement:element,getElementById(){return null},
    querySelector(s){return s.includes('og:site_name')?{content:name,getAttribute(){return name}}:null},
  }
  if(ui){
    const ids={};
    for(const id of ['consent','data-settings','erase-check','storage-options','consent-status','storage-close','storage-clear','erase-no','erase-yes']){
      ids[id]=element();ids[id].offsetHeight=125;ids[id].id=id
    }
    const fields={};
    const register=(key,data={})=>{const btn=element();btn.dataset=data;(fields[key]??=[]).push(btn);return btn}
    const controls={allow:register('[data-consent]',{consent:'allow'}),decline:register('[data-consent]',{consent:'decline'}),
      open:register('[data-storage-open]'),skip:register('[data-dismiss]'),
      ms:register('[data-storelang]',{storelang:'ms'}),zh:register('[data-storelang]',{storelang:'zh'}),heading:register('[data-i18]',{i18:'0'}),
      state:register('[data-consent-state]'),hint:register('[data-storage-hint]'),link:register('[data-privacy-url]')}
    document.getElementById=name=>ids[name]||null
    document.querySelectorAll=key=>fields[key]||[]
    Object.assign(ui,{ids,controls,dispatch})
  }
  Object.defineProperty(document,'cookie',{set(){throw Error('No cookies expected')},get(){return ''}})
  const context={document, Event, CustomEvent:Event, Date:FakeDate, URL, URLSearchParams, location:new URL('https://example.invalid/'),navigator:{},
    addEventListener:listen,dispatchEvent:dispatch,removeEventListener(){},setTimeout(){},clearTimeout(){},setInterval(){},clearInterval(){},
    console:{info(){},warn(){},log(){},error(){}}}
  Object.defineProperty(context,'localStorage',{get(){if(blocked)throw Error('Storage denied');return storage}})
  context.window=context
  vm.createContext(context)
  script.runInContext(context,{timeout:1000})
  const p=context.ReaderPrivacy
  assert(p,'ReaderPrivacy was not defined')
  for(const k of ['get','set','choose','clear','allowed','choice']) assert.equal(typeof p[k],'function',k+'() absent')
  return p
}
function state(p,choice){
  assert.equal(p.choice(),choice)
  assert.equal(p.allowed(),choice==='allow')
}
function setAll(p){
  for(const k of keys) assert.equal(p.set(k,plain(prefs[k])),true,k+' should remain usable')
}
function verify(p,data=prefs){
  for(const k of keys) assert.deepEqual(plain(p.get(k)),data[k]||{},k+' retrieval mismatch')
}
function absent(store,name=title){
  for(const k of keys) assert(!store.bag.has(prefix(name)+k),'persisted '+k)
}
function unchanged(storage){
  assert.equal(storage.ops.filter(x=>x[0]!=='get').length,0,'unprompted localStorage mutation')
}
function seed(store,name=title){
  for(const k of keys)store.bag.set(prefix(name)+k,JSON.stringify(prefs[k]))
}
let passed=0,failed=0
function test(name,run){
  try {run();passed++;console.log('PASS '+name)}
  catch(err){failed++;console.error('FAIL '+name+'\n'+err.stack.split('\n').slice(0,7).join('\n'))}
}
test('fresh page, no implicit storage, temporary data lost on navigation',()=>{
  const s=fakeStorage(),p=start(s)
  state(p,null);verify(p,{})
  setAll(p);verify(p)
  verify(start(s),{});unchanged(s)
})
test('allow moves page-only changes to disk, persists consent and all three preference groups',()=>{
  const s=fakeStorage(),p=start(s)
  setAll(p);unchanged(s)
  p.choose(true);state(p,'allow');verify(p)
  const reopened=start(s);state(reopened,'allow');verify(reopened)
  assert.ok(s.bag.has(prefix()+'privacy'))
  assert.deepEqual([...s.bag.keys()].sort(),[...keys,'privacy'].map(k=>prefix()+k).sort())
})
test('allow, edit on disk, reload',()=>{
  const s=fakeStorage(),p=start(s)
  p.choose(true);setAll(p)
  const next=start(s)
  assert.equal(next.set('scenarios',{B:[520000]}),true)
  assert.equal(next.set('saved',{}),true)
  verify(start(s),{town,scenarios:{B:[520000]}})
})
test('declining records only the privacy choice and prevents preference writes',()=>{
  const s=fakeStorage(),p=start(s)
  p.choose(false);state(p,'decline');absent(s)
  s.ops.length=0;setAll(p);verify(p);unchanged(s)
  const next=start(s);state(next,'decline');verify(next,{})
  assert.deepEqual([...s.bag.keys()],[prefix()+'privacy'])
})
test('revoking prior permission erases persisted preferences, no resurrection on re-allow',()=>{
  const s=fakeStorage(),p=start(s)
  p.choose(true);setAll(p)
  const next=start(s);next.choose(false);absent(s)
  const third=start(s);state(third,'decline');verify(third,{})
  third.choose(true);verify(start(s),{})
})
test('clear erases current publication consent and preferences without affecting another title',()=>{
  const s=fakeStorage(),p=start(s),q=start(s,{name:other})
  s.bag.set('unrelated','protected')
  p.choose(true);setAll(p)
  state(q,null);verify(q,{})
  q.choose(true);q.set('town',{id:'9'})
  p.clear();state(p,null);verify(p,{})
  assert.deepEqual([...s.bag.keys()].sort(),['unrelated',prefix(other)+'town',prefix(other)+'privacy'].sort())
  assert.equal(s.bag.get('unrelated'),'protected')
  const alt=start(s,{name:other});state(alt,'allow');verify(alt,{town:{id:'9'}})
  const reopened=start(s);state(reopened,null);verify(reopened,{})
})
test('pre-existing data remains quarantined until explicit opt-in',()=>{
  const s=fakeStorage();seed(s)
  const p=start(s);state(p,null);verify(p,{});unchanged(s)
  p.choose(true);verify(p);verify(start(s))
})
test('pre-existing data deleted on decline',()=>{
  const s=fakeStorage();seed(s)
  const p=start(s);p.choose(false);absent(s);verify(start(s),{})
})
test('180-day opt-in lifetime, expiry removes stored preferences',()=>{
  const s=fakeStorage(),p=start(s);p.choose(true);setAll(p)
  const still=start(s,{time:stamp+179*day});state(still,'allow');verify(still)
  const expired=start(s,{time:stamp+180*day+1});state(expired,null);verify(expired,{});absent(s)
})
test('180-day decline lifetime',()=>{
  const s=fakeStorage(),p=start(s);p.choose(false)
  state(start(s,{time:stamp+179*day}),'decline')
  state(start(s,{time:stamp+180*day+1}),null)
})
test('blocked storage retains only temporary values',()=>{
  const s=fakeStorage(),p=start(s,{blocked:true})
  state(p,null);setAll(p);verify(p)
  p.choose(true);setAll(p);verify(p)
  p.clear();verify(p,{});state(p,null)
  const q=start(s,{blocked:true});state(q,null);verify(q,{})
  unchanged(s)
})
test('malformed or non-object preference records are ignored',()=>{
  const s=fakeStorage(),p=start(s);p.choose(true)
  for(const v of ['{bad','null','false','123','"string"','[]']){
    for(const k of keys)s.bag.set(prefix()+k,v)
    verify(start(s),{})
  }
})
test('malformed privacy state never grants permission',()=>{
  for(const raw of ['{bad','null','false','123','"allow"','[]','{}']){
    const s=fakeStorage();seed(s);s.bag.set(prefix()+'privacy',raw)
    const p=start(s);state(p,null);verify(p,{})
  }
})
test('staged story and budget merge with earlier quarantined records on allow',()=>{
  const s=fakeStorage()
  s.bag.set(prefix()+'saved',JSON.stringify(saved))
  s.bag.set(prefix()+'scenarios',JSON.stringify({B:[600000]}))
  s.bag.set(prefix()+'town',JSON.stringify({id:'1'}))
  const p=start(s);verify(p,{})
  const additional={'/reports/kuching-miri-bintulu.html':'bbef6eb872ab'}
  p.set('saved',additional);p.set('scenarios',{A:[500000]});p.set('town',town)
  unchanged(s)
  p.choose(true)
  verify(start(s),{saved:{...saved,...additional},scenarios,town})
})
test('UI dismiss and reopen, BM and Chinese labels, allow, clear confirmation and cancellation',()=>{
  const ui={},s=fakeStorage(),p=start(s,{ui}),{ids,controls}=ui
  assert.equal(ids.consent.hidden,false)
  controls.ms.onclick();assert.equal(controls.link.hash,'bm')
  assert.match(controls.heading.textContent,/Kuki/)
  controls.zh.onclick();assert.equal(controls.link.hash,'zh')
  assert.match(controls.heading.textContent,/储存/)
  controls.skip.onclick();assert.equal(ids.consent.hidden,true);state(p,null);unchanged(s)
  controls.open.onclick();assert.equal(ids['data-settings'].open,true)
  controls.allow.onclick();state(p,'allow');assert.equal(ids['data-settings'].open,false);setAll(p)
  controls.open.onclick();ids['storage-clear'].onclick();assert.equal(ids['erase-check'].hidden,false)
  ids['erase-no'].onclick();assert.equal(ids['erase-check'].hidden,true);verify(p)
  ids['storage-clear'].onclick();ids['erase-yes'].onclick();state(p,null);verify(p,{});absent(s)
})
test('other-tab choice changes and history restoration force re-check',()=>{
  const s=fakeStorage(),ui={},p=start(s,{ui})
  const q=start(s);q.choose(true);setAll(q)
  ui.dispatch({type:'storage',key:prefix()+'privacy'});state(p,'allow');verify(p)
  q.choose(false);ui.dispatch({type:'pageshow',persisted:true});state(p,'decline');verify(p,{})
  q.clear();ui.dispatch({type:'storage',key:prefix()+'privacy'});state(p,null)
  assert.equal(ui.ids.consent.hidden,false)
})
console.log(passed+' passed, '+failed+' failed')
process.exitCode=Number(failed!==0)
