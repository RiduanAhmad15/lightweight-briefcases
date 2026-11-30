// Lightweight Briefcases — offline cache
const CACHE = "lb-v1.2.0";
const ASSETS = ["./", "index.html", "manifest.webmanifest", "icon.svg", "mascot.svg", "data/index.json", "data/sglegal.json", "data/contract.json", "data/tort.json", "data/criminal.json", "data/crimproc.json", "data/evidence.json", "data/constitutional.json", "data/company.json", "data/property.json", "data/equity.json", "data/civproc.json", "data/family.json", "data/ip.json", "data/adr.json", "data/tech.json", "data/resources.json"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Network-first for data and the page (so updates land), cache-first for static assets.
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  const fresh = url.pathname.includes("/data/") || url.pathname.endsWith("/") || url.pathname.endsWith(".html");
  if (fresh) {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put(e.request, c)); return r; })
      .catch(() => caches.match(e.request, {ignoreSearch: true})));
  } else {
    e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
  }
});
