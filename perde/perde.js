/* ============================================================
   Perde: projektörde açılan şekil sayfası (motor)
   Sahneler omrun.js içinde. Her sahnenin adımları vardır; ileri tuşu bir adım ilerletir.
   Parçalar: data-a="2" (2. adımdan sonra görünür), data-a="2-4" (sadece 2–4. adımlarda).
   Sohbetin metni buraya yazılmaz: bu sayfayı gençler görür.
   ============================================================ */
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var svg = $('sahne'), P = window.PERDE = {}, sahneler, s = 0, a = 0, siyah = false, dil = 'nl', acik = false;
  function oku(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function yaz(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  dil = oku('perde-dil') === 'tr' ? 'tr' : 'nl';

  P.t = function (tr, nl) { return dil === 'nl' ? nl : tr; };
  P.nl = function () { return dil === 'nl'; };

  // ---------- Kilit: kod sadece özet olarak durur (araclar/kilit_kodu.js) ----------
  function ozet(id, kod) {
    var s = 'risale-kilit|' + id + '|' + kod, h1 = 0xdeadbeef, h2 = 0x41c6ce57;
    for (var i = 0; i < s.length; i++) { var c = s.charCodeAt(i); h1 = Math.imul(h1 ^ c, 2654435761); h2 = Math.imul(h2 ^ c, 1597334677); }
    h1 = Math.imul(h1 ^ (h1 >>> 16), 2246822507) ^ Math.imul(h2 ^ (h2 >>> 13), 3266489909);
    h2 = Math.imul(h2 ^ (h2 >>> 16), 2246822507) ^ Math.imul(h1 ^ (h1 >>> 13), 3266489909);
    return (4294967296 * (2097151 & h2) + (h1 >>> 0)).toString(36);
  }

  P.baslat = function (ayar) {
    sahneler = ayar.sahneler;
    $('liste').innerHTML = sahneler.map(function (x, i) { return i ? '<button type="button" data-git="' + i + '">' + i + '</button>' : ''; }).join('');
    if (oku('perde-kilit') === ayar.kilit) hazir();
    else {
      $('kod').focus();
      $('kod').addEventListener('input', function () {
        this.value = this.value.replace(/\D/g, '');
        $('durum').textContent = '';
        if (this.value.length < 4) return;
        if (ozet(ayar.id, this.value) === ayar.kilit) { yaz('perde-kilit', ayar.kilit); hazir(); }
        else { this.value = ''; $('durum').textContent = 'Kod tutmadı, bir daha dene.'; }
      });
      $('kilit').addEventListener('submit', function (e) { e.preventDefault(); });
    }
  };
  function hazir() {
    $('kilit').hidden = true; $('hazir').hidden = false; dilGoster();
    internet();
    var y = (oku('perde-yer') || '').split(':');   // sayfa yenilenirse kaldığı yer (2 saat)
    if (y.length === 3 && Date.now() - y[2] < 72e5 && sahneler[+y[0]] && +y[0]) {
      s = +y[0]; a = Math.min(+y[1], sahneler[s].adim); $('basla').textContent = 'Kaldığın yerden devam: ' + s + '. şekil';
    }
    $('basla').focus();
  }
  function internet() {
    var yer = $('internet');
    if (!('serviceWorker' in navigator) || !window.caches) return;
    yer.textContent = 'İnternetsiz kullanım hazırlanıyor…';
    navigator.serviceWorker.register('../sw.js', { scope: '../' }).then(function () { return navigator.serviceWorker.ready; }).then(function () {
      return Promise.all(['./', 'perde.js', 'omrun.js', 'perde.css', '../fonts/amiri-arabic-400-normal.woff2'].map(function (u) { return caches.match(new URL(u, location.href).href); }));
    }).then(function (r) {
      yer.textContent = r.every(Boolean) ? 'İnternet kesilse de çalışır.' : 'İnternetsiz kullanım için sayfayı bir kere yenile.';
    }).catch(function () { yer.textContent = ''; });
  }
  function dilGoster() {
    document.documentElement.lang = dil;
    $('dil').textContent = dil === 'nl' ? 'TR' : 'NL';
    document.querySelectorAll('[data-dil]').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.dil === dil); });
  }
  function dilSec(d) { dil = d; yaz('perde-dil', d); dilGoster(); if (acik) ciz(true); }

  // ---------- Çizim ----------
  function uygula(g, hizli) {
    if (hizli) { g.classList.add('hizli'); }
    g.querySelectorAll('[data-a]').forEach(function (e) {
      var p = e.dataset.a.split('-'), v = a >= +p[0] && (p.length < 2 || a <= +p[1]);
      e.classList.toggle('var', v);
    });
    if (hizli) { g.getBoundingClientRect(); requestAnimationFrame(function () { g.classList.remove('hizli'); }); }
  }
  function ciz(hizli) {
    var S = sahneler[s], g = svg.querySelector('.sahne-g.acik'), yeni = !g || +g.dataset.s !== s || hizli;
    if (yeni) {
      var eski = g;
      if (eski) { eski.classList.remove('acik'); if (hizli) eski.remove(); else setTimeout(function () { eski.remove(); }, 900); }
      var n = document.createElementNS('http://www.w3.org/2000/svg', 'g');
      n.setAttribute('class', 'sahne-g'); n.dataset.s = s; n.innerHTML = S.ciz(P.t);
      svg.appendChild(n); if (hizli) n.classList.add('hizli'); n.getBoundingClientRect(); n.classList.add('acik');
      g = n;
      if (S.kur) S.kur(g);
      uygula(g, hizli || a > 0);
    } else uygula(g);
    if (S.adimda) S.adimda(a, g, hizli || (yeni && a > 0));
    svg.setAttribute('aria-label', P.t.apply(null, S.ad));
    $('sessiz').classList.toggle('acik', (S.sessiz || []).indexOf(a) >= 0);
    $('siyah').classList.toggle('acik', siyah);
    $('no').textContent = s ? s : '';
    su.goster(!!S.su && S.su(a));
    document.querySelectorAll('[data-git]').forEach(function (b) { b.setAttribute('aria-current', +b.dataset.git === s); });
    yaz('perde-yer', s + ':' + a + ':' + Date.now());
  }
  function ileri() { if (siyah) { siyah = false; return ciz(); } if (a < sahneler[s].adim) a++; else if (s < sahneler.length - 1) { s++; a = 0; } ciz(); }
  function geri() { if (siyah) { siyah = false; return ciz(); } if (a > 0) a--; else if (s > 0) { s--; a = sahneler[s].adim; } ciz(); }
  function git(n) { if (!sahneler[n]) return; siyah = false; s = n; a = 0; ciz(); }
  function tam() {
    var e = document.documentElement;
    if (document.fullscreenElement) document.exitFullscreen(); else if (e.requestFullscreen) e.requestFullscreen().catch(function () {});
  }
  P.durum = function () { return { s: s, a: a, dil: dil }; };

  // ---------- Kullanma ----------
  function basla() { $('kapi').hidden = true; acik = true; document.activeElement.blur(); ciz(); uyanik(); }
  $('basla').addEventListener('click', function () { if (!document.fullscreenElement) tam(); basla(); });
  document.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (b && b.dataset.dil) return dilSec(b.dataset.dil);
    if (!acik) return;
    if (b) {
      if (b.dataset.git) git(+b.dataset.git);
      else if (b.dataset.is === 'ileri') ileri(); else if (b.dataset.is === 'geri') geri();
      else if (b.dataset.is === 'siyah') { siyah = !siyah; ciz(); }
      else if (b.dataset.is === 'dil') dilSec(dil === 'nl' ? 'tr' : 'nl');
      else if (b.dataset.is === 'tam') tam();
      b.blur(); return;
    }
    if (e.target.closest('#cubuk, .dugme, .kart')) return;
    ileri();
  });
  document.addEventListener('keydown', function (e) {
    if (!acik || e.ctrlKey || e.metaKey || e.altKey) return;
    var k = e.key, S = sahneler[s];
    if (S.tus && S.tus(k, a)) { e.preventDefault(); return; }
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { if (!e.repeat) ileri(); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { if (!e.repeat) geri(); }
    else if (k === 'b' || k === 'B' || k === '.') { siyah = !siyah; ciz(); }
    else if (k === 'f' || k === 'F' || k === 'F5') tam();
    else if (k === 'l' || k === 'L') dilSec(dil === 'nl' ? 'tr' : 'nl');
    else if (/^[0-9]$/.test(k)) git(+k);
    else return;
    e.preventDefault();
  });
  var zaman;
  document.addEventListener('mousemove', function (e) {
    if (kum && (e.buttons || Date.now() - son < 500)) return;   // kumanda fareyi oynatınca düğmeler çıkmasın
    document.body.classList.remove('gizle-fare'); if (acik) $('cubuk').classList.add('acik');
    clearTimeout(zaman); zaman = setTimeout(function () { $('cubuk').classList.remove('acik'); if (acik) document.body.classList.add('gizle-fare'); }, 2200);
  });
  function uyanik() { if (acik && navigator.wakeLock && document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }
  document.addEventListener('visibilitychange', uyanik);

  // ---------- Kumanda: her düğmenin laptopa gönderdiği işaret öğrenilir ----------
  // İmza: "t:AudioVolumeUp" (tuş), "w:asagi" (tekerlek), "f:0:yukari" (basılı kaydırma), "f:0:tik", "f:0:cift"
  // Kayıt: { ileri, geri, siyah } ya da tek işaretli kumanda için { tek } (bir basış ileri, iki hızlı basış geri)
  var kum = null, adim = '', gecici = {}, ayni = 0, liste = [], topZaman = 0, bekZaman = 0, son = 0, sonTeker = 0, yut = 0, tekZaman = 0, tikZaman = 0, bas = null;
  try { kum = JSON.parse(oku('perde-kumanda')); } catch (e) {}
  var AD = { 't:AudioVolumeUp': 'ses aç', 't:AudioVolumeDown': 'ses kıs', 't:AudioVolumeMute': 'sesi kapat', tik: 'tıklama', cift: 'çift tıklama', yukari: 'yukarı kaydırma', asagi: 'aşağı kaydırma', sol: 'sola kaydırma', sag: 'sağa kaydırma' };
  function imzaAdi(z) { var p = z.split(':'); return AD[z] || (p[0] === 't' ? p.slice(1).join(':') + ' tuşu' : p[0] === 'w' ? 'tekerlek ' + (p[1] === 'asagi' ? 'aşağı' : p[1] === 'yukari' ? 'yukarı' : p[1]) : AD[p[2]] + (p[1] === '0' ? '' : ' (' + p[1] + ')')); }
  function yon(x, y) { return Math.abs(x) > Math.abs(y) ? (x > 0 ? 'sag' : 'sol') : (y > 0 ? 'asagi' : 'yukari'); }
  function dinliyor() { return adim === 'dene' || (acik && !!kum); }
  function ogreniyor() { return !!adim && adim !== 'dene'; }
  function calistir(is) {
    $('cubuk').classList.remove('acik'); if (acik) document.body.classList.add('gizle-fare');
    if (adim === 'dene') { var d = $('tanit-sonuc'); d.textContent = { ileri: 'İLERİ ›', geri: '‹ GERİ', siyah: 'KARART' }[is]; d.classList.remove('vur'); d.getBoundingClientRect(); d.classList.add('vur'); return; }
    if (is === 'ileri') ileri(); else if (is === 'geri') geri(); else { siyah = !siyah; ciz(); }
  }
  // true: bu işaret kumandadan geldi, sayfanın normal davranışı çalışmasın
  function kumanda(z) {
    var n = Date.now(), is = null;
    if (kum.tek) { if (kum.tek === z) is = 'tek'; } else is = ['ileri', 'geri', 'siyah'].filter(function (k) { return kum[k] === z; })[0];
    if (!is) return n - son < 250;   // aynı basışın arkasından gelen ikinci işaret
    son = n;
    if (is !== 'tek') calistir(is);
    else if (tekZaman) { clearTimeout(tekZaman); tekZaman = 0; calistir('geri'); }
    else tekZaman = setTimeout(function () { tekZaman = 0; calistir('ileri'); }, 420);
    return true;
  }
  function dur(e) { e.preventDefault(); e.stopPropagation(); }
  window.addEventListener('keydown', function (e) {
    if (!ogreniyor() && !dinliyor()) return;
    if (adim && e.key === 'Escape') { dur(e); return tanitKapat(); }
    if (/^(Shift|Control|Alt|Meta|AltGraph)$/.test(e.key)) return;
    var z = 't:' + (e.ctrlKey ? 'Ctrl+' : '') + (e.altKey ? 'Alt+' : '') + (e.key && e.key !== 'Unidentified' ? e.key : e.code || 'no ' + e.keyCode);
    if (ogreniyor()) { if (e.target.closest && e.target.closest('#tanit button') && /^(Tab|Enter| )$/.test(e.key)) return; dur(e); if (!e.repeat) topla(z); return; }
    if (e.repeat) { if ([kum.ileri, kum.geri, kum.siyah, kum.tek].indexOf(z) >= 0) dur(e); return; }
    if (kumanda(z)) dur(e);
  }, true);
  window.addEventListener('wheel', function (e) {
    if (!ogreniyor() && !dinliyor()) return;
    var z = 'w:' + yon(e.deltaX, e.deltaY), n = Date.now(), yeni = n - sonTeker > 220;
    sonTeker = n; e.preventDefault();
    if (ogreniyor()) topla(z); else if (yeni) kumanda(z);
  }, { passive: false, capture: true });
  window.addEventListener('pointerdown', function (e) {
    bas = null; if (!ogreniyor() && !dinliyor()) return;
    var h = e.target.closest ? e.target : document.body;
    if (h.closest('#tanit button')) return;
    bas = { x: e.clientX, y: e.clientY, b: e.button, kart: !!h.closest('.kart'), dugme: !!h.closest('#cubuk, .dugme') };
  }, true);
  function birak(e) {
    if (!bas) return;
    var b = bas, x = e.clientX - b.x, y = e.clientY - b.y, kaydi = Math.max(Math.abs(x), Math.abs(y)) > 24, z = 'f:' + b.b + ':' + (kaydi ? yon(x, y) : 'tik');
    bas = null;
    if (ogreniyor()) { yut = Date.now() + 400; return topla(z); }
    if (!dinliyor() || b.kart || (b.dugme && !kaydi)) return;
    var cift = 'f:' + b.b + ':cift', ogr = [kum.ileri, kum.geri, kum.siyah, kum.tek];
    if (!kaydi && ogr.indexOf(cift) >= 0) {   // çift tıklama öğrenildiyse tek tıklama biraz bekler
      yut = Date.now() + 300;
      if (tikZaman) { clearTimeout(tikZaman); tikZaman = 0; kumanda(cift); }
      else tikZaman = setTimeout(function () { tikZaman = 0; if (!kumanda(z) && b.b === 0) calistir('ileri'); }, 340);
    } else if (kumanda(z) || kaydi) yut = Date.now() + 300;
  }
  window.addEventListener('pointerup', birak, true);
  window.addEventListener('pointercancel', birak, true);
  window.addEventListener('click', function (e) { if (Date.now() < yut && !(e.target.closest && e.target.closest('#tanit button'))) { yut = 0; dur(e); } }, true);
  ['contextmenu', 'mousedown', 'mouseup', 'auxclick'].forEach(function (t) {
    window.addEventListener(t, function (e) { if ((ogreniyor() || dinliyor()) && (t === 'contextmenu' || e.button > 0)) e.preventDefault(); }, true);
  });

  // Öğretme ekranı
  function topla(z) {
    liste.push(z); clearTimeout(topZaman); clearTimeout(bekZaman);
    topZaman = setTimeout(function () {
      var l = liste, bul = function (r) { return l.filter(function (q) { return r.test(q); })[0]; }; liste = [];
      var tik = l.filter(function (q) { return /:tik$/.test(q); });
      ogren(bul(/^t:/) || bul(/^w:/) || bul(/^f:.*:(yukari|asagi|sol|sag)$/) || (tik.length > 1 ? tik[0].replace('tik', 'cift') : tik[0]));
    }, 550);
  }
  function ogren(z) {
    if (!ogreniyor()) return;
    var ad = imzaAdi(z);
    if (adim === 'ileri') { gecici = { ileri: z }; ayni = 0; return tanitAdim('geri', 'İleri düğmesi tamam (' + ad + ').'); }
    if (z === gecici.ileri || (adim === 'siyah' && z === gecici.geri)) {
      ayni++;
      tanitAdim(adim, 'Bu düğme de aynı işareti gönderdi (' + ad + '). ' + (adim === 'siyah' ? 'Başka düğme yoksa atla.' : 'Başka bir düğmeye bas.'));
      $('tanit-tek').hidden = !(adim === 'geri' && ayni > 1);
      return;
    }
    gecici[adim] = z; ayni = 0;
    if (adim === 'geri') tanitAdim('siyah', 'Geri düğmesi tamam (' + ad + ').'); else dene('Karartma düğmesi tamam (' + ad + ').');
  }
  function tanitAdim(k, not) {
    adim = k; liste = [];
    $('tanit').hidden = false; document.activeElement.blur();
    $('tanit-bas').textContent = { ileri: 'İleri için kullanacağın düğmeye bir kere bas', geri: 'Şimdi geri için kullanacağın düğmeye bas', siyah: 'Üçüncü düğme perdeyi karartsın mı? Ona bas' }[k];
    $('tanit-not').textContent = not || ''; $('tanit-sonuc').textContent = '';
    $('tanit-atla').hidden = k !== 'siyah'; $('tanit-tek').hidden = true; $('tanit-kaydet').hidden = $('tanit-bastan').hidden = true;
    $('tanit-unut').hidden = !(k === 'ileri' && oku('perde-kumanda'));
    clearTimeout(bekZaman); bekZaman = setTimeout(function () { if (adim === k) $('tanit-not').textContent = 'İşaret gelmedi. Kumanda bu laptopa bağlı mı? Başka bir modu varsa onu dene.'; }, 15000);
  }
  function dene(not) {
    clearTimeout(bekZaman); adim = 'dene'; kum = gecici;
    $('tanit-bas').textContent = kum.tek ? 'Dene: bir kere bas ileri, iki kere hızlı bas geri' : 'Şimdi düğmeleri sırayla dene';
    $('tanit-not').textContent = not || ''; $('tanit-sonuc').textContent = '…';
    $('tanit-atla').hidden = $('tanit-tek').hidden = $('tanit-unut').hidden = true; $('tanit-kaydet').hidden = $('tanit-bastan').hidden = false;
  }
  function tanitKapat() {
    adim = ''; liste = []; bas = null; [topZaman, bekZaman, tekZaman, tikZaman].forEach(clearTimeout); tekZaman = tikZaman = 0;
    kum = null; try { kum = JSON.parse(oku('perde-kumanda')); } catch (e) {}
    $('tanit').hidden = true; tanitYazi();
  }
  function tanitYazi() { $('tanit-ac').textContent = kum ? 'Kumanda tanıtıldı, yeniden tanıt' : 'Kumandayı tanıt'; }
  $('tanit-ac').addEventListener('click', function () { tanitAdim('ileri'); });
  $('tanit-atla').addEventListener('click', function () { dene('Karartma için laptopta B tuşu var.'); });
  $('tanit-tek').addEventListener('click', function () { gecici = { tek: gecici.ileri }; dene('Bu kumandanın düğmeleri aynı işareti gönderiyor.'); });
  $('tanit-bastan').addEventListener('click', function () { kum = null; tanitAdim('ileri'); });
  $('tanit-kaydet').addEventListener('click', function () { yaz('perde-kumanda', JSON.stringify(kum)); tanitKapat(); $('basla').focus(); });
  $('tanit-unut').addEventListener('click', function () { yaz('perde-kumanda', 'null'); tanitKapat(); });
  $('tanit-vazgec').addEventListener('click', tanitKapat);
  tanitYazi();

  // SVG içindeki yer (fare ya da parmak)
  P.nokta = function (e) { var p = svg.createSVGPoint(); p.x = e.clientX; p.y = e.clientY; return p.matrixTransform(svg.getScreenCTM().inverse()); };

  // ---------- Su: üstten görünen durgun göl (WebGL). Olmazsa düz renk kalır. ----------
  var su = P.su = (function () {
    var c = $('su'), gl = null, pr, u = {}, acik = false, t0 = performance.now(), dam = [], raf = 0;
    var VS = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}';
    var FS = 'precision highp float;uniform vec2 r;uniform float t;uniform vec3 d[4];' +
      'float h(vec2 p){float v=.0;' +
      'v+=sin(p.x*4.1+t*.5+sin(p.y*5.7+t*.31)*1.6)*.060;v+=sin(p.y*13.3-t*.53+sin(p.x*5.1-t*.27)*2.1)*.040;v+=sin(p.y*27.+p.x*6.+t*.9+sin(p.x*9.+t*.4)*1.5)*.016;v+=sin(p.y*49.-p.x*13.-t*1.1+sin(p.x*17.-t*.5)*1.2)*.007;' +
      'for(int i=0;i<4;i++){if(d[i].z<0.)continue;float a=d[i].z,q=length(p-d[i].xy),f=a*.42;' +
      'float w=exp(-abs(q-f)*5.5)*exp(-a*.33)*smoothstep(0.,.25,a);v+=sin((q-f)*46.)*w*.55;}' +
      'return v;}' +
      'void main(){vec2 p=(gl_FragCoord.xy-.5*r)/r.y;float e=.004;float a=h(p);vec3 n=normalize(vec3(a-h(p+vec2(e,0.)),a-h(p+vec2(0.,e)),e*7.));' +
      'vec3 c=mix(vec3(.030,.115,.155),vec3(.075,.300,.345),smoothstep(.95,-.05,length(p*vec2(.62,.9))));' +
      'float s=dot(n,normalize(vec3(-.35,.55,.75)));c*=.62+.62*s;' +
      'float g=pow(max(dot(reflect(vec3(0.,0.,-1.),n),normalize(vec3(.35,-.5,.8))),0.),42.);c+=vec3(1.,.83,.5)*g*.55;' +
      'c+=vec3(.35,.75,.78)*pow(max(n.x*.7+n.y*.7,0.),3.)*.35;gl_FragColor=vec4(c,1.);}';
    function kur() {
      try { gl = c.getContext('webgl', { antialias: false, powerPreference: 'low-power' }); } catch (e) {}
      if (!gl) { c.style.background = 'radial-gradient(circle at 50% 50%, #1b5b66, #0b2430 75%)'; return; }
      function sh(tur, k) { var s = gl.createShader(tur); gl.shaderSource(s, k); gl.compileShader(s); return s; }
      pr = gl.createProgram(); gl.attachShader(pr, sh(gl.VERTEX_SHADER, VS)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, FS)); gl.linkProgram(pr);
      if (!gl.getProgramParameter(pr, gl.LINK_STATUS)) { gl = null; c.style.background = '#14424d'; return; }
      gl.useProgram(pr); gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
      gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
      var l = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 2, gl.FLOAT, false, 0, 0);
      ['r', 't', 'd'].forEach(function (k) { u[k] = gl.getUniformLocation(pr, k); });
    }
    function kare() {
      raf = 0; if (!acik || !gl) return;
      var o = Math.min(1, 1100 / innerWidth), w = Math.round(innerWidth * o), h = Math.round(innerHeight * o);
      if (c.width !== w || c.height !== h) { c.width = w; c.height = h; gl.viewport(0, 0, w, h); }
      var n = performance.now(), v = [];
      for (var i = 0; i < 4; i++) { var x = dam[i]; v.push(x ? x.x : 0, x ? x.y : 0, x && n - x.t < 14000 ? (n - x.t) / 1000 : -1); }
      gl.uniform2f(u.r, w, h); gl.uniform1f(u.t, (n - t0) / 1000); gl.uniform3fv(u.d, new Float32Array(v)); gl.drawArrays(gl.TRIANGLES, 0, 3);
      raf = requestAnimationFrame(kare);
    }
    return {
      goster: function (v) { if (v && !gl && !pr) kur(); acik = v; c.classList.toggle('acik', v); if (v && !raf) raf = requestAnimationFrame(kare); },
      damla: function (x, y) {   // x, y: sahne (1600×900) noktası
        var m = svg.getScreenCTM(), px = m.a * x + m.e, py = m.d * y + m.f;
        dam.unshift({ x: (px - innerWidth / 2) / innerHeight, y: (innerHeight / 2 - py) / innerHeight, t: performance.now() }); dam.length = Math.min(dam.length, 4);
      }
    };
  })();
})();
