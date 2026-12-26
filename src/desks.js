'use strict';
function monthly(code,v){
  const [a,b,c,d,f,g]=v;
  const num=x=>Number(x.toFixed(2)).toLocaleString('en-MY',{maximumFractionDigits:2});
  const rm=x=>'RM'+num(Math.abs(x));
  const balance=x=>x<0?rm(x)+' short':rm(x)+' left';
  const time=t=>Math.floor(t/60)+'h '+t%60+'m';
  const saving=(x,name)=> x===0?'Same monthly cost':name+(x<0?' costs ':' saves ')+rm(x);
  switch(code){
    case 0:return [rm(a+b+c+d*f)+' a month',rm(b+c+d*f)+' on top of the loan payment.'];
    case 1:return [balance(a-b-c*d-f),num(100*b/a)+'% of pay goes to rent. Travel adds '+rm(c*d)+' a month.'];
    case 2:return [balance((a-b)*c-d-f*g),rm((a-b)*c)+' after Singapore expenses. The commute takes '+rm(f*g)+' a month.'];
    case 3:return [saving(a-b-c*f,'Mainland'),time(d*f)+' extra travel each month. '+(f?rm(a-b)+' rent gap before travel.':'No crossing days.')];
    case 4:{
      const diff=Math.abs(a-b)*c/100;
      return [rm(diff)+' deposit gap',diff?(a>b?'Kulim':'Kuala Muda')+' needs '+Math.ceil(diff/d-1e-10)+' more months of saving at this rate.':'Both deposits are equal.'];
    }
    case 5:return [balance(a-b-c-d-f),rm(b+c+d+f)+' accounted for each month, before other expenses.'];
    case 6:return [saving(a-b-c*d,'Pulau Sebang'),time(82*d)+' more on the train each month. '+rm(c*d)+' extra travel cost.'];
    case 7:return [rm(a*(b+c)+d)+' in total',rm(a*b)+' for rooms and '+rm(a*c+d)+' for extra meals and travel.'];
    case 8:{
      const packs=Math.ceil(a*b/c-1e-10);
      return [rm(packs*d+(packs?f:0))+' in total',packs+' whole packs for '+num(a*b)+' litres. '+num(packs*c-a*b)+' litres spare.'];
    }
    case 9:{
      const towns=[['Miri',390000],['Kuching',454000],['Bintulu',590000]];
      return [towns.filter(([,x])=>a>=x).length+' of 3 medians reached',towns.map(([n,x])=>n+' '+(a===x?'exactly':rm(a-x)+(a>x?' above':' below'))).join(' · ')];
    }
  }
}
(()=>{
 const $=(s,p=document)=>p.querySelector(s), all=(s,p=document)=>Array.from(p.querySelectorAll(s));
 function el(type,text){const item=document.createElement(type);item.textContent=text;return item}
 const {get:read,set:write,allowed}=window.ReaderPrivacy;
 const dialog=$('#library'),open=$('.openlist'),feed=$('.feedLinks'),input=$('input',dialog),notice=$('[role=status]',dialog);
 const versions=all('#versions a'),current=versions.find(a=>a.pathname.replace(/\.html$/,'')===location.pathname.replace(/\.html$/,''));
 const bookmark=$('.bookmark');
 function refresh(){
   const list=$('#savedList'),saved=read('saved');list.replaceChildren();
   let n=0;
   for(const a of versions){
     if(!saved[a.pathname])continue;
     const row=el('div',''),link=el('a',a.textContent),remove=el('button','Remove');
     link.href=a.href;
     if(a.dataset.rev!==saved[a.pathname])link.prepend(el('strong','Updated · '));
     remove.onclick=()=>{const x=read('saved');delete x[a.pathname];if(write('saved',x))refresh();else notice.textContent='Storage unavailable.'};
     row.append(link,remove);list.append(row);n++;
   }
   if(!n)list.append(el('p','Use “Save story” on an article to keep it here.'));
   open.textContent=n?'Saved ('+n+') & follow':'Saved & follow';
   if(current&&bookmark){
     bookmark.hidden=false;
     bookmark.textContent=saved[current.pathname]?'Saved ✓':'Save story';
     bookmark.setAttribute('aria-pressed',String(Boolean(saved[current.pathname])));
   }
 }
 if(bookmark&&current){
   const saved=read('saved');
   if(saved[current.pathname]&&saved[current.pathname]!==current.dataset.rev){saved[current.pathname]=current.dataset.rev;write('saved',saved)}
   bookmark.onclick=()=>{
     const saved=read('saved');
     if(saved[current.pathname])delete saved[current.pathname];else saved[current.pathname]=current.dataset.rev;
     if(write('saved',saved))refresh();else bookmark.textContent='Browser storage unavailable';
   };
 }
 function choose(a){
   input.value=a.href;$('.feedOpen').href=a.href;
   for(const x of all('a',feed))x.setAttribute('aria-current',String(x===a));
   notice.textContent='';
 }
 function show(ix=0){refresh();choose(all('a',feed)[ix]);dialog.showModal()}
 open.hidden=false;open.onclick=()=>show();
 for(const a of all('a',feed))a.onclick=ev=>{ev.preventDefault();choose(a)};
 $('.copyFeed').onclick=async()=>{try{await navigator.clipboard.writeText(input.value);notice.textContent='Address copied'}catch{input.select();notice.textContent='Select and copy the address above.'}};
 for(const btn of all('[data-follow]'))btn.onclick=()=>show(Number(btn.dataset.follow));
 refresh();window.addEventListener('pageshow',refresh);window.addEventListener('storage',refresh);window.addEventListener('readerprivacy',refresh);
 const towns=all('[data-town]');
 if(towns.length){
   $('.towns').hidden=false;
   function pick(id){
     for(const t of towns){
       const active=id===t.dataset.town;
       t.setAttribute('aria-pressed',String(active));
       $('#area-'+t.dataset.town).hidden=!active;
     }
   }
   pick(read('town').id);
   window.addEventListener('readerprivacy',()=>pick(read('town').id));
   for(const t of towns)t.onclick=()=>{const id=t.getAttribute('aria-pressed')==='true'?'':t.dataset.town;pick(id);write('town',{id})};
 }
 const calc=$('.deskcalc');
 if(calc){
   calc.hidden=false;
   const fields=all('input',calc),result=$('output',calc),code=Number(calc.dataset.desk),message=$('[role=status]',calc);
   const values=()=>fields.map(x=>x.valueAsNumber);
   function display(){
     const invalid=fields.find(x=>!x.validity.valid);
     for(const b of all('[data-slot]',calc))b.disabled=!!invalid;
     if(invalid){result.textContent='Check '+invalid.parentNode.textContent+' · '+invalid.validationMessage;return}
     const [title,explain]=monthly(code,values());
     result.replaceChildren(el('strong',title),el('span',explain));
   }
   function update(){
     const scenarios=$('.scenarios',calc),saved=read('scenarios');scenarios.replaceChildren();
     for(const id of ['A','B']){
       const numbers=saved[id];if(!Array.isArray(numbers)||numbers.length!==fields.length||!numbers.every(Number.isFinite))continue;
       const button=el('button','Load '+id),row=el('div',''),[title,explain]=monthly(code,numbers);
       row.append(button,el('b',title),el('p',explain));
       button.onclick=()=>{fields.forEach((x,i)=>x.value=numbers[i]);display();message.textContent='Loaded '+id};
       scenarios.append(row);
     }
   }
   for(const btn of all('[data-slot]',calc))btn.onclick=()=>{
     if(fields.some(x=>!x.validity.valid))return;
     const saved=read('scenarios'),id=btn.dataset.slot;saved[id]=values();
     message.textContent=write('scenarios',saved)?(allowed()?'Saved ':'Held on this page · ')+id:'Storage unavailable.';update();
   };
   $('[data-clear]',calc).onclick=()=>{message.textContent=write('scenarios',{})?'Both comparisons cleared.':'Storage unavailable.';update()};
   window.addEventListener('readerprivacy',()=>{message.textContent='';update()});
   calc.oninput=()=>{message.textContent='';display()};display();update();
 }
 const langLinks=all('[data-lang]');
 if(langLinks.length&&document.documentElement.lang==='en'){
   const original=$('h1').textContent,deck=$('.stand>p').textContent;
   function chooseLang(tag){
     const tr=tag==='ms'?$('#bm'):null;
     document.documentElement.lang=tr?tr.lang:'en';
     $('h1').textContent=tr?$('h2',tr).textContent:original;
     $('.stand>p').textContent=tr?$('p',tr).textContent:deck;
     for(const b of langLinks)b.setAttribute('aria-current',String(b.dataset.lang===tag));
     for(const d of all('.translation')){
       d.hidden=d!==tr;d.open=d===tr;
     }
     for(const x of all('.reading>.copy'))x.hidden=!!tr;
     const table=$('table.breakdown');
     if(table&&tr)tr.after(table);else if(table)$('.copy.rest').prepend(table);
     document.body.classList.toggle('local-language',!!tr);
   }
   const qs=new URLSearchParams(location.search);
   const tag=qs.get('lang')==='ms'&&$('#bm')?'ms':'en';chooseLang(tag);
   for(const b of langLinks)b.href=location.pathname+(b.dataset.lang==='en'?'':'?lang='+b.dataset.lang);
 }
 if(location.hash==='#tool'&&calc)requestAnimationFrame(()=>calc.scrollIntoView());
})();
