/* 항상 인터넷에서 최신 게임을 먼저 받고, 인터넷이 없을 때만 마지막으로 받은 파일을 쓴다. 다른 사이트로 가는 요청과 멀티플레이 연결은 건드리지 않는다 */
const C = 'centuryfall-1', B = '/last-circle/';
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(k => Promise.all(k.filter(n => n.startsWith('centuryfall-') && n!==C).map(n => caches.delete(n)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const q = e.request, u = new URL(q.url);
  if(q.method!=='GET' || u.origin!==location.origin || !u.pathname.startsWith(B) || q.headers.has('range')) return;
  const key = u.pathname===B+'index.html' ? B : u.pathname;
  e.respondWith(fetch(q).then(r => { if(r.status===200){ const c = r.clone(); e.waitUntil(caches.open(C).then(k => k.put(key, c)).catch(() => {})); } return r; }).catch(async x => { const r = await caches.match(key); if(r) return r; throw x; }));
});
