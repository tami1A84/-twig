// ── 人の写真（共通部品 pictures） ──
// ページが PICTURES に入れた写真は、ネットワークより先に出す。入っていなければ普通に取りに行く。
// activate で古いキャッシュを消すときは、PICTURES を残す。
const PICTURES = 'twig-pictures-v1';
self.addEventListener('fetch', (event) => {
  const { request } = event;
  if (request.method !== 'GET' || request.destination !== 'image') return;
  if (new URL(request.url).origin === self.location.origin) return;
  event.respondWith(
    caches
      .open(PICTURES)
      .then((cache) => cache.match(request.url, { ignoreVary: true }))
      .catch(() => undefined)
      .then((hit) => hit || fetch(request)),
  );
});
