const C='wird-19e362c1',F=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','apple-touch-icon.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!=='GET'||(u.origin!==location.origin&&!u.hostname.startsWith('fonts.')))return;
e.respondWith(caches.match(e.request).then(h=>h||fetch(e.request).then(r=>{if(u.hostname.startsWith('fonts.')||(r.ok&&u.pathname.includes('/lib/'))){const x=r.clone();caches.open(C).then(c=>c.put(e.request,x))}return r})))});
