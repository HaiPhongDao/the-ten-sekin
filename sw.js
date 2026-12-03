// Cho app chạy được khi mất mạng và cài ra màn hình chính.
// Trang chính: lấy bản mới trên mạng trước, mất mạng thì dùng bản đã lưu.
// Font Google: dùng bản đã lưu, cập nhật ngầm.
const KHO = "the-ten-sekin-v3";
const TRUOC = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(KHO).then(c => c.addAll(TRUOC)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== KHO).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin === location.origin){
    e.respondWith(fetch(req).then(r => {
      if (r.ok) { const b = r.clone(); caches.open(KHO).then(c => c.put(req, b)); }
      return r;
    }).catch(() => caches.match(req, { ignoreSearch: true }).then(r => r || caches.match("index.html"))));
  } else if (/fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)){
    e.respondWith(caches.open(KHO).then(async c => {
      const cu = await c.match(req);
      const moi = fetch(req).then(r => { if (r.ok || r.type === "opaque") c.put(req, r.clone()); return r; }).catch(() => cu);
      return cu || moi;
    }));
  }
});
