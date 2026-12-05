// Same-origin files: network first, cache fallback. CDN files (versioned model + library): cache first.
var C='age-guess-v2',SHELL=['./','index.html','manifest.json','icons/icon-192.png','icons/icon-512.png'];
self.addEventListener('install',function(e){e.waitUntil(caches.open(C).then(function(c){return Promise.all(SHELL.map(function(u){return c.add(u).catch(function(){})}))}).then(function(){return self.skipWaiting()}))});
self.addEventListener('activate',function(e){e.waitUntil(caches.keys().then(function(k){return Promise.all(k.filter(function(x){return x!==C}).map(function(x){return caches.delete(x)}))}).then(function(){return self.clients.claim()}))});
function put(r,res){if(res&&res.ok){var cp=res.clone();caches.open(C).then(function(c){c.put(r,cp)})}return res}
self.addEventListener('fetch',function(e){
  var r=e.request;if(r.method!=='GET'||r.url.indexOf('http')!==0)return;
  if(new URL(r.url).origin===location.origin){
    e.respondWith(fetch(r).then(function(res){return put(r,res)}).catch(function(){return caches.match(r).then(function(h){return h||(r.mode==='navigate'?caches.match('index.html'):Response.error())})}));
  }else{
    e.respondWith(caches.match(r).then(function(h){return h||fetch(r).then(function(res){return put(r,res)})}));
  }
});
