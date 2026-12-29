/* Portfolio video wall — offline support.
   Shell pages + posters cache first; clip files cache when fully fetched
   (video element range requests are served by slicing the cached copy,
   otherwise they go to the network). Bump CACHE when videos.js changes. */
var CACHE = "portfolio-videos-v1";
var SHELL = [
  "./videos.html",
  "./video-review.html",
  "./videos.js",
  "./index.html",
  "./photos.js"
];

self.addEventListener("install", function (e) {
  e.waitUntil(
    caches.open(CACHE).then(function (c) { return c.addAll(SHELL); })
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener("activate", function (e) {
  e.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (k) {
        return k !== CACHE ? caches.delete(k) : null;
      }));
    }).then(function () { return self.clients.claim(); })
  );
});

function isMedia(url) {
  return /\.(mp4|webm|jpg|jpeg|png|webp)(\?.*)?$/i.test(url.pathname);
}

self.addEventListener("fetch", function (e) {
  var req = e.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  var range = req.headers.get("Range");
  if (range && isMedia(url)) {
    e.respondWith(
      caches.match(req.url, { ignoreSearch: true }).then(function (hit) {
        if (hit) return serveSlice(hit, range);
        return fetch(req).then(function (res) {
          var copy = res.clone();
          caches.open(CACHE).then(function (c) { c.put(req.url, copy); });
          return res;
        });
      })
    );
    return;
  }

  e.respondWith(
    caches.match(req, { ignoreSearch: true }).then(function (hit) {
      if (hit) {
        // background refresh for shell files so edits still arrive
        if (!isMedia(url)) {
          fetch(req).then(function (res) {
            if (res.ok) caches.open(CACHE).then(function (c) { c.put(req, res.clone()); });
          }).catch(function () {});
        }
        return hit;
      }
      return fetch(req).then(function (res) {
        if (res.ok && isMedia(url)) {
          var copy = res.clone();
          caches.open(CACHE).then(function (c) { c.put(req, copy); });
        }
        return res;
      });
    })
  );
});

function serveSlice(cached, range) {
  return cached.arrayBuffer().then(function (buf) {
    var total = buf.byteLength;
    var m = /bytes=(\d+)-(\d*)/.exec(range);
    if (!m) return cached;
    var start = parseInt(m[1], 10);
    var end = m[2] ? parseInt(m[2], 10) : total - 1;
    end = Math.min(end, total - 1);
    var chunk = buf.slice(start, end + 1);
    return new Response(chunk, {
      status: 206,
      statusText: "Partial Content",
      headers: {
        "Content-Type": cached.headers.get("Content-Type") || "video/mp4",
        "Content-Range": "bytes " + start + "-" + end + "/" + total,
        "Content-Length": String(chunk.byteLength),
        "Accept-Ranges": "bytes"
      }
    });
  });
}
