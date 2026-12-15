// Baumkataster – Offline-Service-Worker
const V='bk-app-v2', TILES='bk-tiles', MAX_TILES=6000;
const CORE=['./','./index.html','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==V&&k!==TILES&&k!=='bk-fonts').map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
let n=0;
async function trim(){const c=await caches.open(TILES);const ks=await c.keys();if(ks.length>MAX_TILES)for(const k of ks.slice(0,ks.length-MAX_TILES))await c.delete(k)}
self.addEventListener('fetch',e=>{
 const r=e.request;if(r.method!=='GET')return;
 const u=new URL(r.url);
 if(u.hostname==='tile.openstreetmap.org'){
  e.respondWith(caches.open(TILES).then(async c=>{const hit=await c.match(r);if(hit)return hit;const res=await fetch(r);if(res.ok){await c.put(r,res.clone());if(++n%100===0)trim()}return res}));return}
 if(u.hostname==='fonts.googleapis.com'||u.hostname==='fonts.gstatic.com'){
  e.respondWith(caches.open('bk-fonts').then(async c=>(await c.match(r))||fetch(r).then(res=>{if(res.ok||res.type==='opaque')c.put(r,res.clone());return res}).catch(()=>new Response('',{status:504}))));return}
 if(u.origin!==location.origin)return;
 // App-Dateien: sofort aus dem Speicher, im Hintergrund aktualisieren
 e.respondWith(caches.open(V).then(async c=>{
  const key=r.mode==='navigate'?'./index.html':r;
  const hit=await c.match(key,{ignoreSearch:true});
  const net=fetch(r).then(res=>{if(res.ok)c.put(key,res.clone());return res}).catch(()=>null);
  if(hit){e.waitUntil(net);return hit}
  return (await net)||new Response('Offline',{status:503});
 }));
});
