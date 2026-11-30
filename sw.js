/* SundayLog — 웹 버전 오프라인 캐시
   iPhone 홈 화면 앱을 비행기 모드·전파 약한 예배당에서도 열 수 있도록,
   열 때마다 새 파일을 먼저 받아 두고(network-first) 실패하면 마지막에 받아 둔 파일을 보여 준다.
   기록은 이 캐시가 아니라 브라우저 localStorage 에만 저장된다. */
const CACHE = 'sundaylog-web-v1';
const ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './apple-touch-icon.png',
  './icon-192.png',
  './icon-512.png',
  './assets/cover.jpg',
];

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE).then((cache) => cache.addAll(ASSETS)).catch(() => {})
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', (event) => {
  const req = event.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return; // 바깥 파일은 브라우저에 맡긴다

  event.respondWith((async () => {
    const cache = await caches.open(CACHE);
    try {
      const fresh = await fetch(req);
      if (fresh && fresh.ok) cache.put(req, fresh.clone());
      return fresh;
    } catch (err) {
      const hit = await cache.match(req, { ignoreSearch: true });
      if (hit) return hit;
      const shell = await cache.match('./index.html');
      if (shell) return shell;
      throw err;
    }
  })());
});
