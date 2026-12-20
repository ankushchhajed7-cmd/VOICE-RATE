// VOICE RATE (दुकान वाला version) service worker — v2.5.3 — network-first; pages always fetched fresh (no HTTP cache)
const PFX = 'voice-rate-shop-v';                 // दुकान वाले version (voice-rate-shop/) का cache अलग नाम से — उसे नहीं छूते
const CACHE = PFX + '2.5.3';
const CORE = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './apple-touch-icon.png', './favicon-32.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k.startsWith(PFX) && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const host = new URL(req.url).hostname;
  if (/^generativelanguage\.googleapis\.com$|^inputtools\.google\.com$|firebaseio\.com$|firebasedatabase\.app$/.test(host)) return; // AI + sync: always live, never cached
  const sameOrigin = new URL(req.url).origin === self.location.origin;
  // own files: bypass the browser's HTTP cache so a new version shows immediately
  const netReq = sameOrigin ? new Request(req, { cache: 'no-store' }) : req;
  e.respondWith(
    fetch(netReq).then(res => {
      if (res && (res.ok || res.type === 'opaque')) {
        const copy = res.clone();
        caches.open(CACHE).then(c => c.put(req, copy)).catch(() => {});
      }
      return res;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match('./index.html')))
  );
});
