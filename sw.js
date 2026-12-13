/* Calcly HQ service worker — network first so updates show at once, cache as offline fallback */
var CACHE = 'calcly-v1';
var CORE = ['/', '/style.css', '/icon.svg', '/icon-maskable.svg',
  '/one-million-dream.html', '/loan-calculator.html', '/bmi-calculator.html',
  '/percentage-calculator.html', '/unit-converter.html', '/date-calculator.html',
  '/compound-interest.html', '/discount-calculator.html', '/tax-calculator.html',
  '/salary-calculator.html', '/age-calculator.html'];

self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) {
    return Promise.all(CORE.map(function (u) { return c.add(u).catch(function () {}); }));
  }).then(function () { return self.skipWaiting(); }));
});

self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  e.respondWith(
    fetch(req).then(function (res) {
      if (res && res.ok) {
        var copy = res.clone();
        caches.open(CACHE).then(function (c) { c.put(req, copy); });
      }
      return res;
    }).catch(function () {
      return caches.match(req).then(function (hit) {
        return hit || caches.match('/') || new Response('Offline', { status: 503 });
      });
    })
  );
});
