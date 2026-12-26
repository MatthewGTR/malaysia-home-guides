'use strict';
// Reading needs no opt-in. Never read a saved preference before checking this title's choice.
(()=>{
 const site=document.querySelector('meta[property="og:site_name"]').content;
 const prefix='edition.'+site+'.',keys=['town','saved','scenarios'],lifetime=180*86400000;
 let memory={},mode=null,expires=0,blocked=false;
 function remove(k){try{localStorage.removeItem(prefix+k)}catch{blocked=true}}
 function put(k,v){try{localStorage.setItem(prefix+k,JSON.stringify(v));return true}catch{blocked=true;return false}}
 function read(k){
   let raw;
   try{raw=localStorage.getItem(prefix+k)}catch{blocked=true;return {}}
   try{const x=JSON.parse(raw);return x&&typeof x==='object'&&!Array.isArray(x)?x:{}}catch{return {}}
 }
 function choice(){
   if(mode&&expires<=Date.now()){clear()}
   return mode;
 }
 function clear(){
   memory={};mode=null;expires=0;blocked=false;
   keys.forEach(remove);remove('privacy');
 }
 function sync(){
   const prev=mode,record=read('privacy');
   mode=null;expires=0;
   if(record.version===1&&['allow','decline'].includes(record.value)&&Number.isSafeInteger(record.time)&&record.time<=Date.now()){
     if(Date.now()-record.time>=lifetime){clear();return}
     expires=record.time+lifetime;mode=record.value;
   }
   if(prev!==mode)memory={};
 }
 function allowed(){return choice()==='allow'}
 function get(k){
   if(!keys.includes(k))return {};
   const persist=allowed();
   if(Object.prototype.hasOwnProperty.call(memory,k))return memory[k];
   return persist?read(k):{};
 }
 function set(k,v){
   if(!keys.includes(k)||!v||typeof v!=='object'||Array.isArray(v))return false;
   if(allowed()&&put(k,v)){delete memory[k];return true}
   memory[k]=v;return true;
 }
 function choose(accept){
   blocked=false;
   const now=Date.now(),next=accept===true?'allow':'decline';
   if(next==='decline'){memory={};keys.forEach(remove)}
   if(!put('privacy',{version:1,time:now,value:next})){
     remove('privacy');mode=null;expires=0;
     return false;
   }
   mode=next;expires=now+lifetime;
   if(allowed())for(const k of keys)if(Object.prototype.hasOwnProperty.call(memory,k))set(k,k==='town'||Object.keys(memory[k]).length===0?memory[k]:{...read(k),...memory[k]});
   return !blocked;
 }
 sync();
 window.ReaderPrivacy={get,set,choose,clear,allowed,choice};
 const bar=document.getElementById('consent'),panel=document.getElementById('data-settings');
 if(!bar||!panel)return;
 const all=s=>Array.from(document.querySelectorAll(s));
 let lang=document.documentElement.lang.startsWith('zh')?'zh':(location.hash==='#bm'||new URLSearchParams(location.search).get('lang')==='ms'?'ms':'en');
 const labels={
 en:['Cookies & storage','Allow this browser to remember your area, saved stories and saved budgets for 180 days? Declining removes earlier saves. No ad or analytics cookies in our code.','Allow saving','Decline saving','Privacy notice','How it works','Read without choosing','Cookie settings','Your choice applies to this publication in this browser. Either choice is remembered for 180 days. Reading and calculating work without optional storage.','Saving is on','Saving is off','No choice yet','Clear this site’s saved data','Delete the choice, saved stories, selected area and saved budgets for this publication?','Delete data','Cancel','Close','Saved only on this page.','Cleared this publication’s saved data.','Your browser restricted storage. Check its site data controls.','Saving is on for this browser.','Saving is off. Earlier saves were removed.','Change settings','Optional storage is off. Saves last until you leave this page.','Saving is enabled on this device.','Allowing restores earlier saves and keeps any saves made on this page. Declining deletes this title’s saved data.'],
 ms:['Kuki dan storan','Benarkan pelayar ini mengingati kawasan, artikel dan bajet yang disimpan selama 180 hari? Jika ditolak, simpanan lama dipadam. Kod kami tiada kuki iklan atau analitik.','Benarkan simpanan','Tolak simpanan','Notis privasi','Cara storan berfungsi','Baca tanpa memilih','Tetapan kuki','Pilihan ini hanya untuk penerbitan ini dalam pelayar ini. Pilihan anda disimpan selama 180 hari. Anda masih boleh membaca dan mengira tanpa storan pilihan.','Simpanan dibenarkan','Simpanan dimatikan','Belum memilih','Padam data laman ini','Padam pilihan, artikel tersimpan, kawasan dan bajet tersimpan bagi penerbitan ini?','Padam data','Batal','Tutup','Disimpan untuk halaman ini sahaja.','Data penerbitan ini telah dipadam.','Storan disekat. Semak tetapan pelayar anda.','Simpanan dibenarkan pada pelayar ini.','Simpanan dimatikan. Simpanan lama dipadam.','Ubah tetapan','Storan pilihan dimatikan. Simpanan hilang apabila anda meninggalkan halaman ini.','Simpanan dibenarkan pada peranti ini.','Jika dibenarkan, simpanan lama dipulihkan dan simpanan halaman ini dikekalkan. Jika ditolak, data tersimpan bagi penerbitan ini dipadam.'],
 zh:['Cookie 与本机储存','允许浏览器将所选地区、收藏文章和已保存的预算保留180天吗？拒绝将删除之前的记录。本站代码不使用广告或分析 Cookie。','允许保存','拒绝保存','隐私声明','了解详情','暂不选择，继续阅读','Cookie 设置','选择仅适用于当前浏览器内的本刊网站，有效期为180天。即使关闭储存，仍能阅读和使用计算器。','已允许保存','已关闭保存','尚未选择','清除本站保存的数据','确定清除本刊的设置、收藏文章、所选地区和预算记录吗？','确认清除','取消','关闭','仅在本页临时保存。','已清除本刊保存的数据。','浏览器限制了储存，请检查网站设置。','已允许在本浏览器内保存。','已关闭保存，之前的记录已删除。','更改设置','已关闭储存，离开本页后记录会消失。','已启用本机保存。','允许后将恢复旧记录并保留本页所做的保存。拒绝将移除本刊保存的数据。']
 };
 const ask=document.getElementById('erase-check'),options=document.getElementById('storage-options'),toast=document.getElementById('consent-status');
 const t=i=>labels[lang][i];
 function layout(){
   document.documentElement.style.setProperty('--notice-height',bar.hidden?'0px':(bar.offsetHeight+18)+'px');
 }
 function draw(){
   bar.lang=panel.lang=lang==='zh'?'zh-Hans':lang;
   all('[data-i18]').forEach(x=>{x.textContent=t(+x.dataset.i18)});
   all('[data-storelang]').forEach(x=>x.setAttribute('aria-pressed',String(x.dataset.storelang===lang)));
   all('[data-consent-state]').forEach(x=>{x.textContent=t(blocked?19:allowed()?9:choice()?10:11)});
   all('[data-storage-hint]').forEach(x=>{x.textContent=t(blocked?19:allowed()?24:23)});
   all('[data-privacy-url]').forEach(x=>x.hash=lang==='ms'?'bm':lang==='zh'?'zh':'en');
   all('[data-dismiss]').forEach(x=>x.setAttribute('aria-label',t(6)));
   layout();
 }
 function resetPanel(){ask.hidden=true;options.hidden=false}
 function notify(index){
   toast.textContent=t(index);toast.hidden=false;
   clearTimeout(notify.timer);notify.timer=setTimeout(()=>toast.hidden=true,4200);
 }
 function changed(){
   draw();window.dispatchEvent(new Event('readerprivacy'));
 }
 function finish(index){
   bar.hidden=true;
   if(panel.open)panel.close();
   resetPanel();changed();notify(blocked?19:index);
 }
 for(const button of all('[data-storelang]'))button.onclick=()=>{lang=button.dataset.storelang;draw()};
 for(const button of all('[data-storage-open]')){
   button.hidden=false;
   button.onclick=()=>{resetPanel();draw();panel.showModal()};
 }
 for(const button of all('[data-consent]'))button.onclick=()=>{
   const yes=button.dataset.consent==='allow';choose(yes);finish(yes?20:21)
 };
 all('[data-dismiss]').forEach(x=>x.onclick=()=>{bar.hidden=true;layout()});
 document.getElementById('storage-close').onclick=()=>panel.close();
 const erase=document.getElementById('storage-clear'),cancel=document.getElementById('erase-no');
 erase.onclick=()=>{options.hidden=true;ask.hidden=false;cancel.focus()};
 cancel.onclick=()=>{resetPanel();erase.focus()};
 document.getElementById('erase-yes').onclick=()=>{clear();finish(18)};
 function reload(){sync();bar.hidden=choice()!==null||document.body.classList.contains('legal');changed()}
 window.addEventListener('storage',e=>{if(!e.key||e.key===prefix+'privacy')reload()});
 window.addEventListener('pageshow',e=>{if(e.persisted)reload()});
 window.addEventListener('resize',layout);
 bar.hidden=choice()!==null||document.body.classList.contains('legal');
 draw();
})();
