/* Reglas de ALLENDE 2027: fiscalización solo C1/C2, WhatsApp siempre manual, datos separados de las otras apps, partidos */
const {chromium,rec,mk,asUser,URL}=require('./lib');(async()=>{const b=await chromium.launch();const R='Reglas';
for(const rol of ['c1','c2','c31','c32','c4','c5','c6',null]){const {p,ctx}=await mk(b,{iso:'2027-04-20T10:00:00-06:00'});const boss=rol==='c1'||rol==='c2';
 await p.evaluate(()=>{S.fz.g.push({id:'gz',f:'2027-04-18',con:'GASTOSECRETO',cat:'prop',m:98765,pago:'ef'});save(true)});
 if(rol){await p.evaluate(r=>{if(S.perm[r])S.perm[r].gastos=true},rol);await asUser(p,rol)}
 const v=await p.evaluate(async()=>{const o={};const w=()=>new Promise(r=>setTimeout(r,150));let t='';
  for(const s of ['fz','ev','g','cfg']){openFis(s);await w();t+=panel.innerText;agSeg=s;tab='cal';render();await w();t+=panel.innerText}
  agSeg='rec';tab='hoy';render();await w();t+=panel.innerText;tab='mas';render();await w();document.querySelectorAll('details').forEach(d=>d.open=true);await w();t+=panel.innerText;
  o.t=/GASTOSECRETO|98,765/.test(t);o.ine=/pendientes? INE/.test(t);const bx=document.getElementById('bx');o.bx=!!bx&&!bx.classList.contains('permhide');o.mfis=!!document.getElementById('mfis');o.res=/Fiscalización: /.test(dvText(dvData()));return o});
 rec(R,(rol||'sin usuario')+(boss?' sí':' no')+' ve SIF/gastos/respaldo',boss?v.t&&v.bx&&v.mfis:!(v.t||v.ine||v.bx||v.mfis||v.res),JSON.stringify(v));rec(R,(rol||'sin usuario')+' sin errores',!p._errs.length,p._errs.join('|'));await ctx.close()}
{const {p}=await mk(b,{iso:'2027-06-06T20:00:00-06:00'});await asUser(p,'c1');
 rec(R,'permisos: "gastos" no se puede prestar',await p.evaluate(()=>!PERMS.some(x=>x[0]==='gastos')));
 const req=[];p.on('request',r=>req.push(r.url()));const pops=[];p.context().on('page',x=>pops.push(x.url()));
 await p.evaluate(()=>{const c={id:'w1',k:'Petición',cat:'Agua',t:'x',st:'pend',ts:Date.now(),nom:'Ana',tel:'8110000000',ok:true,sec:21,lon:-100.02,lat:25.29};S.caps.push(c);save(true);c.st='res';c.et='res';save(true);render()});await p.waitForTimeout(2500);
 rec(R,'crear y resolver gestoría no manda nada por WhatsApp',!pops.length&&!req.some(u=>/wa\.me|whatsapp|facebook/.test(u)),req.join());
 rec(R,'19 secciones, 51 casillas, 4 zonas',await p.evaluate(()=>SECS.length===19&&CASL.length===51&&ZN.length===4));
 rec(R,'meta 9,819 y PAN 2024 9,064',await p.evaluate(()=>SECS.reduce((a,x)=>a+x.meta,0)===9819&&SECS.reduce((a,x)=>a+x.fyc,0)===9064));
 rec(R,'votos por partido suman el total en cada sección',await p.evaluate(()=>SECS.every(x=>x.fyc+x.pri+x.mc+x.mo+x.pt+x.pv+x.vi+x.ot+x.nu===x.tot)));
 rec(R,'solo la 25 no la ganó el PAN (MC)',await p.evaluate(()=>SECS.filter(x=>x.cat!=='FyC').map(x=>x.s+x.cat).join()==='25MC'));
 rec(R,'PRI cuenta como contrincante en el Día D',await p.evaluate(()=>{const c=CASL[0];cset(c.id).a={PAN:100,PRI:150,MC:20};const r=ddTot();return r.b.d===100&&r.b.r===150&&r.b.x===0&&(tab='dd',ddv='tab',render(),/Eduardo va (abajo|perdiendo)/.test(panel.textContent))}),await p.evaluate(()=>panel.innerText.slice(0,200)));
 rec(R,'sin nombres de las otras apps',await p.evaluate(()=>{let t='';['hoy','cal','dd','av','cap','mas'].forEach(x=>{tab=x;render();t+=panel.textContent});openBot();t+=$('mbox').textContent;openBot({v:'prop'});t+=$('mbox').textContent;return !/David|DL02|Jorg|Santiago|STGO|Distrito|Monterrey(?!\.)/.test(t.replace(/Agua y Drenaje de Monterrey/g,''))}))}
if(/^http/.test(URL)){const ctx=await b.newContext();const p=await ctx.newPage();await p.goto(URL);await p.evaluate(async()=>{await caches.open('dl02-tiles');await caches.open('stgo27-x');localStorage.setItem('dl02v3','{"x":1}')});await p.evaluate(()=>navigator.serviceWorker&&navigator.serviceWorker.ready.then(()=>1));await p.waitForTimeout(1500);
 const k=await p.evaluate(async()=>[(await caches.keys()).sort().join(),localStorage.getItem('dl02v3')]);rec(R,'no borra datos ni caché de DL02 y STGO',/dl02-tiles/.test(k[0])&&/stgo27-x/.test(k[0])&&/allende27-/.test(k[0])&&k[1]==='{"x":1}',k.join(' ; '));
 await ctx.setOffline(true);await p.reload();await p.waitForTimeout(1500);rec(R,'abre sin internet',await p.evaluate(()=>typeof SECS!=='undefined'&&SECS.length===19))}
await b.close()})();
