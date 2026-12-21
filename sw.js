// Offline-Hülle: App-Dateien zuerst aus dem Netz, bei Funkloch aus dem Speicher.
// Daten (Firestore) laufen nicht über diesen Service Worker.
const C='wk-shell-v1';
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==C)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{
 const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
 // Firebase-SDK: versionierte Dateien, dürfen aus dem Speicher kommen
 if(u.hostname==='www.gstatic.com'&&u.pathname.startsWith('/firebasejs/')){
  e.respondWith(caches.open(C).then(async c=>{const hit=await c.match(r);if(hit)return hit;const res=await fetch(r);if(res.ok)c.put(r,res.clone());return res}));return}
 if(u.origin!==location.origin)return;
 e.respondWith((async()=>{const c=await caches.open(C);
  try{const res=await fetch(r);if(res.ok)c.put(r,res.clone());return res}
  catch(x){const hit=await c.match(r,{ignoreSearch:true})||(r.mode==='navigate'?await c.match('./index.html')||await c.match('./'):null);if(hit)return hit;throw x}})());
});
