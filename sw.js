const CACHE="nexora-news-shimul-merged-v4";
self.addEventListener("install",e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(["./","./index.html","./manifest.json"]))));
self.addEventListener("activate",e=>e.waitUntil(caches.keys().then(keys=>Promise.all(keys.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim())));
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(e.request.method==="GET"&&u.origin===location.origin&&u.pathname.endsWith("/news.json"))return;if(e.request.method==="GET"&&u.origin===location.origin)e.respondWith(caches.match(e.request).then(r=>r||fetch(e.request)));});
