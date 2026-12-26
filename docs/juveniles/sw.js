// Primero la red (así siempre llega la última versión); sin conexión, lo guardado. Los audios no se guardan.
const C = "ruta-juveniles-1";
const BASE = ["./", "config.js", "manifest.webmanifest", "icono-192.png", "trimestres.json"]; // las lecciones se guardan solas al abrir el juego
self.addEventListener("install", e => e.waitUntil(caches.open(C).then(c => c.addAll(BASE)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x.startsWith("ruta-juveniles") && x !== C).map(x => caches.delete(x)))).then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url), propio = u.origin === location.origin;
  if (e.request.method !== "GET" || u.pathname.endsWith(".mp3") || !(propio || /^fonts\./.test(u.hostname))) return;
  e.respondWith((propio ? fetch(e.request, { cache: "no-cache" }) : fetch(e.request)).then(r => { if (r.ok) { const k = r.clone(); caches.open(C).then(c => c.put(e.request, k)); } return r; })
    .catch(() => caches.match(e.request, { ignoreSearch: true }).then(r => r || Response.error())));
});
