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
  document.addEventListener('mousemove', function () {
    document.body.classList.remove('gizle-fare'); if (acik) $('cubuk').classList.add('acik');
    clearTimeout(zaman); zaman = setTimeout(function () { $('cubuk').classList.remove('acik'); if (acik) document.body.classList.add('gizle-fare'); }, 2200);
  });
  function uyanik() { if (acik && navigator.wakeLock && document.visibilityState === 'visible') navigator.wakeLock.request('screen').catch(function () {}); }
  document.addEventListener('visibilitychange', uyanik);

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
