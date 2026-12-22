/* ============================================================
   Takip: sesi olmayan (ya da dinlenmeyen) derste gözün takip etmesi için
   kelimeler sırayla sarı olur, sayfa kendiliğinden kayar.

   Ders sayfasındaki "Takip" düğmesiyle açılır. Alttaki küçük panel:
   durdur / devam, yavaşlat, hızlandır, kapat. Hız telefonda saklanır.
   Takip açıkken bir kelimeye dokunmak, takibi o kelimeden sürdürür.
   Elle kaydırmak takibi durdurur; ▶ ile kalınan kelimeden devam edilir.
   İki kelimelik sarı bir işaret satırda yana doğru yumuşakça kayar.
   Ekranda görünen her şey sırayla okunur (Arapça, okunuş, kelime anlamı dahil);
   okunan satır ekranda hep aynı yükseklikte kalır, sayfa satır satır kayar.
   ============================================================ */
(function () {
  var R = window.RISALE;
  var HIZ_EN_AZ = 60, HIZ_EN_COK = 320, ADIM = 10;
  var kayit = { hiz: 150 };
  try { Object.assign(kayit, JSON.parse(localStorage.getItem('risale-takip') || '{}')); } catch (e) {}

  var panel = null, el = {}, kelimeler = [], sira = -1, calisiyor = false, zaman = 0, parEl = null;
  var ekranKilidi = null, anim = 0, acik = false;
  var SVG_DUR = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>';
  var SVG_OYNAT = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M8 5v14l11-7z" fill="currentColor"/></svg>';

  function T(x) { return R.T ? R.T(x) : x; }
  function kaydet() { try { localStorage.setItem('risale-takip', JSON.stringify(kayit)); } catch (e) {} }

  // ---------- Panel ----------
  function kur() {
    if (panel) return;
    panel = document.createElement('div');
    panel.className = 'takip-panel'; panel.hidden = true;
    panel.setAttribute('role', 'group'); panel.setAttribute('aria-label', 'Takip');
    panel.innerHTML =
      '<button type="button" class="takip-oynat" data-t="oynat" aria-label="' + T('Durdur') + '">' + SVG_DUR + '</button>' +
      '<button type="button" class="takip-adim" data-t="yavas" aria-label="' + T('Yavaşlat') + '">−</button>' +
      '<span class="takip-hiz" aria-live="polite"><b id="takip-hiz-say"></b><small id="takip-birim"></small></span>' +
      '<button type="button" class="takip-adim" data-t="hizli" aria-label="' + T('Hızlandır') + '">+</button>' +
      '<button type="button" class="takip-kapat" data-t="kapat" aria-label="' + T('Takibi kapat') + '">✕</button>';
    document.body.appendChild(panel);
    el.oynat = panel.querySelector('[data-t="oynat"]');
    el.hiz = panel.querySelector('#takip-hiz-say');
    panel.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return;
      var t = b.dataset.t;
      if (t === 'oynat') { if (calisiyor) durdur(); else baslat(); }
      else if ((t === 'yavas' || t === 'hizli') && e.detail === 0) hizDegis(t === 'hizli' ? ADIM : -ADIM);   // klavye
      else if (t === 'kapat') kapat();
    });
    // − / + : bir dokunuş 10 değiştirir; basılı tutunca hız kendiliğinden, gittikçe daha çabuk değişir
    var basili = 0, basiliSay = 0;
    function basiliBitir() { clearTimeout(basili); basili = 0; }
    function basiliTekrar(yon) {
      basiliSay++;
      hizDegis(yon * 5);
      var ara = Math.max(55, 170 - basiliSay * 12);
      if ((yon > 0 && kayit.hiz < HIZ_EN_COK) || (yon < 0 && kayit.hiz > HIZ_EN_AZ)) basili = setTimeout(function () { basiliTekrar(yon); }, ara);
    }
    panel.addEventListener('pointerdown', function (e) {
      var b = e.target.closest('[data-t="yavas"], [data-t="hizli"]'); if (!b) return;
      e.preventDefault();
      var yon = b.dataset.t === 'hizli' ? 1 : -1;
      basiliBitir(); basiliSay = 0;
      hizDegis(yon * ADIM);
      basili = setTimeout(function () { basiliTekrar(yon); }, 450);
      try { b.setPointerCapture(e.pointerId); } catch (x) {}
    });
    ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(function (ad) { panel.addEventListener(ad, basiliBitir); });
    panel.addEventListener('contextmenu', function (e) { e.preventDefault(); });
    // Elle kaydırınca dur (panel dışında)
    var elle = function (e) { if (calisiyor && !(e.target.closest && e.target.closest('.takip-panel'))) { if (anim) { cancelAnimationFrame(anim); anim = 0; } durdur(); } };
    window.addEventListener('touchmove', elle, { passive: true });
    window.addEventListener('wheel', elle, { passive: true });
    // Takip açıkken metne dokununca o kelimeden devam
    window.addEventListener('click', function (e) {
      if (!acik || !e.target.closest) return;
      if (e.target.closest('a, button, input, textarea, select, label, summary, .takip-panel, .not, .not-kutu, .pekistir, .bolum-araclar')) {
        if (e.target.closest('[data-dinle]')) kapat();           // sesli dinleme başlıyor: takip çekilir
        return;
      }
      var i = dokunulanKelime(e);
      if (i < 0) return;
      e.stopPropagation(); e.preventDefault();
      sira = i; sonSatir = null; goster(false); if (!calisiyor) baslat(); else { clearTimeout(zaman); zaman = setTimeout(adim, sure(kelimeler[sira])); }
    }, true);
    window.addEventListener('hashchange', function () { if (acik) kapat(); });
    document.addEventListener('visibilitychange', function () {
      if (document.visibilityState === 'visible' && calisiyor) ekranIste();
      if (document.visibilityState === 'hidden' && calisiyor) durdur();
    });
  }

  function hizYaz() { if (el.hiz) el.hiz.textContent = kayit.hiz; var b = document.getElementById('takip-birim'); if (b) b.textContent = T('kelime / dk'); }
  function hizDegis(f) {
    kayit.hiz = Math.max(HIZ_EN_AZ, Math.min(HIZ_EN_COK, kayit.hiz + f));
    kaydet(); hizYaz();
  }
  function dugmeYaz() {
    if (!el.oynat) return;
    el.oynat.innerHTML = calisiyor ? SVG_DUR : SVG_OYNAT;
    el.oynat.setAttribute('aria-label', T(calisiyor ? 'Durdur' : 'Devam et'));
  }

  // ---------- Kelimeler ----------
  function gorunur(p) { return !!(p.offsetParent || p.getClientRects().length); }
  function topla() {
    var out = [];
    var pler = document.querySelectorAll('#govde .bolum .metin p, #govde .bolum .aciklama > p, #govde .bolum .ornek > p');
    Array.prototype.forEach.call(pler, function (p) {
      if (!gorunur(p)) return;
      var w = document.createTreeWalker(p, NodeFilter.SHOW_TEXT, null), n, ilk = out.length;
      while ((n = w.nextNode())) {
        var ust = n.parentElement;
        if (!ust || ust.closest('.kaynak-satir')) continue;
        if (!gorunur(ust)) continue;                        // gizli olan (ör. kapalı kelime anlamı) atlanır
        var t = n.nodeValue, m, re = /\S+/g;
        while ((m = re.exec(t))) {
          if (!/[0-9A-Za-zÀ-ɏ\u0600-\u06FF]/.test(m[0])) continue;      // sadece işaret: atla
          out.push({ n: n, s: m.index, e: m.index + m[0].length, k: m[0], p: p, son: false });
        }
      }
      if (out.length > ilk) out[out.length - 1].son = true;   // paragrafın son kelimesi
    });
    return out;
  }

  // Bir kelimenin süresi: sadece hız ve kelimenin uzunluğu. Nokta, virgül ve
  // paragraf sonunda bekleme yok; işaret baştan sona aynı hızda akar.
  function sure(w) {
    var taban = 60000 / kayit.hiz;
    var harf = w.k.replace(/[^0-9A-Za-zÀ-ɏ\u0600-\u06FF]/g, '').length;
    return taban * Math.max(0.5, Math.min(3, (harf + 2) / 8));
  }

  // ---------- Gösterme ve kaydırma ----------
  function temizle() {
    if (isaret) { isaret.hidden = true; isaretKutu = null; }
    if (parEl) { parEl.classList.remove('takip-par'); parEl = null; }
  }

  // Kayan işaret: iki kelimelik sarı bir şerit satırda yana doğru yumuşakça kayar.
  // Her kelimenin süresi boyunca bir sonraki kelimeye doğru akar; satır sonunda da durmadan kelimenin sonuna akar, sonra alt satırın başına geçer.
  var isaret = null, isaretKutu = null;
  function kutu(w) {
    if (!w) return null;
    var r = document.createRange();
    try { r.setStart(w.n, w.s); r.setEnd(w.n, w.e); } catch (e) { return null; }
    var rs = r.getClientRects(), b = rs.length ? rs[0] : r.getBoundingClientRect();
    return { x: b.left + window.pageXOffset, y: b.top + window.pageYOffset, w: b.width, h: b.height, r: b };
  }
  function ayniSatir(a, b) { return !!(a && b && Math.abs(a.y - b.y) < Math.max(a.h, b.h) * 0.5); }
  function pencere(i) {                  // i. kelime ve (aynı satırdaysa) ardındaki kelime
    var w = kelimeler[i], a = kutu(w);
    if (!a) return null;
    var w2 = kelimeler[i + 1], b = w2 && w2.p === w.p ? kutu(w2) : null;
    if (b && ayniSatir(a, b)) {
      var x1 = Math.min(a.x, b.x), x2 = Math.max(a.x + a.w, b.x + b.w);
      return { x: x1, y: Math.min(a.y, b.y), w: x2 - x1, h: Math.max(a.h, b.h), r: a.r };
    }
    return a;
  }
  function isaretKoy(k, ms) {
    if (!isaret) { isaret = document.createElement('div'); isaret.className = 'takip-isaret'; isaret.setAttribute('aria-hidden', 'true'); document.body.appendChild(isaret); }
    isaret.style.transition = ms ? 'transform ' + ms + 'ms linear, width ' + ms + 'ms linear' : 'none';
    isaret.style.width = (k.w + 8) + 'px';
    isaret.style.height = (k.h + 4) + 'px';
    isaret.style.transform = 'translate(' + (k.x - 4) + 'px,' + (k.y - 2) + 'px)';
    isaret.hidden = false;
    isaretKutu = k;
  }
  function isaretDondur() {              // durunca işaret olduğu yerde kalsın
    if (!isaret || isaret.hidden) return;
    var cs = getComputedStyle(isaret);
    isaret.style.transition = 'none';
    isaret.style.transform = cs.transform; isaret.style.width = cs.width;
    isaretKutu = null;
  }
  function goster(hemen) {
    var w = kelimeler[sira];
    if (!w) return;
    if (!w.n.isConnected) { yenidenTopla(); w = kelimeler[sira]; if (!w) return; }
    if (parEl !== w.p) { if (parEl) parEl.classList.remove('takip-par'); parEl = w.p; parEl.classList.add('takip-par'); }
    var k = pencere(sira);
    if (!k) return;
    // işaret zaten buraya akmıştı; değilse (ilk kelime, satır başı, atlama) oraya hemen konur
    if (!isaretKutu || !ayniSatir(isaretKutu, k) || Math.abs(isaretKutu.x - k.x) > 2) { isaretKoy(k, 0); void isaret.offsetWidth; }
    // bu kelimenin süresi boyunca bir sonrakine doğru ak (aynı satırdaysa)
    var s = pencere(sira + 1);
    if (calisiyor && s && kelimeler[sira + 1].p === w.p && ayniSatir(k, s)) isaretKoy(s, Math.round(sure(w)));
    else if (calisiyor) {                 // satırın son kelimesi: işaret durmasın, kelimenin sonuna doğru aksın
      var a = kutu(w);
      if (a) isaretKoy({ x: a.x + a.w * 0.55, y: a.y, w: Math.max(6, a.w * 0.45), h: a.h, r: a.r }, Math.round(sure(w)));
    }
    kaydir(k.r, hemen);
  }
  function altBosluk() { return panel && !panel.hidden ? panel.getBoundingClientRect().height + 24 : 0; }
  // Okunan satır ekranda hep aynı yükseklikte durur: satır değişince sayfa tam bir satır kayar.
  var sonSatir = null;
  function hedefY() {
    var ust = document.getElementById('ust'), ustAlt = ust ? Math.max(0, ust.getBoundingClientRect().bottom) : 0;
    var h = window.innerHeight - altBosluk();
    return ustAlt + 0.34 * (h - ustAlt);
  }
  function kaydir(rect, hemen) {
    if (!rect) return;
    var y = rect.top + window.pageYOffset;                          // satırın sayfadaki yeri
    if (!hemen && sonSatir !== null && Math.abs(y - sonSatir) < 3) return;   // aynı satır: kaydırma yok
    sonSatir = y;
    var fark = rect.top - hedefY();
    if (Math.abs(fark) < 2) return;
    git(fark, hemen || Math.abs(fark) > window.innerHeight * 0.6);
  }
  function git(fark, hemen) {
    var y0 = window.pageYOffset, y1 = Math.max(0, y0 + fark), t0 = null;
    if (anim) { cancelAnimationFrame(anim); anim = 0; }
    var az = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (hemen || az || Math.abs(fark) > window.innerHeight * 1.5) { window.scrollTo(0, y1); return; }
    var ms = 380;
    function kare(t) {
      if (t0 === null) t0 = t;
      var x = Math.min(1, (t - t0) / ms), e = 1 - Math.pow(1 - x, 3);
      window.scrollTo(0, y0 + (y1 - y0) * e);
      anim = x < 1 ? requestAnimationFrame(kare) : 0;
    }
    anim = requestAnimationFrame(kare);
  }

  // ---------- Akış ----------
  function adim() {
    if (!calisiyor) return;
    if (sira + 1 >= kelimeler.length) { bitti(); return; }
    sira++;
    goster(false);
    zaman = setTimeout(adim, sure(kelimeler[sira]));
  }
  function yenidenTopla() {
    var w = kelimeler[sira];
    kelimeler = topla();
    if (!w) return;
    var i = -1;
    for (var j = 0; j < kelimeler.length; j++) if (kelimeler[j].n === w.n && kelimeler[j].s === w.s) { i = j; break; }
    if (i < 0) for (j = 0; j < kelimeler.length; j++) {       // aynı yer yoksa: ekranda bir sonraki kelime
      if (w.p.compareDocumentPosition(kelimeler[j].p) & Node.DOCUMENT_POSITION_FOLLOWING || kelimeler[j].p === w.p) { i = j; break; }
    }
    sira = i;
  }
  function baslat() {
    // sesli dinleme açıksa kapanır; iki ayrı sarı vurgu üst üste binmesin
    if (R.ses && R.ses.kapat) R.ses.kapat(); else if (R.ses && R.ses.duraklat) R.ses.duraklat();
    yenidenTopla();
    if (!kelimeler.length) return;
    if (sira < 0 || sira >= kelimeler.length) sira = ekrandakiIlk();
    calisiyor = true; dugmeYaz(); ekranIste();
    sonSatir = null; goster(false);
    clearTimeout(zaman);
    zaman = setTimeout(adim, sure(kelimeler[sira]));
  }
  function durdur() {
    calisiyor = false; clearTimeout(zaman); dugmeYaz(); ekranBirak(); isaretDondur();
  }
  function bitti() {
    durdur(); sira = -1;
    if (el.oynat) el.oynat.setAttribute('aria-label', T('Baştan başla'));
  }
  // Ekranda görünen ilk kelime (sayfanın ortasından başlamak için)
  function ekrandakiIlk() {
    var ust = document.getElementById('ust'), ustAlt = ust ? Math.max(0, ust.getBoundingClientRect().bottom) : 0;
    for (var i = 0; i < kelimeler.length; i++) {
      var r = kelimeler[i].p.getBoundingClientRect();
      if (r.bottom > ustAlt + 8) {
        if (r.top >= ustAlt) return i;
        var rr = document.createRange();
        try { rr.setStart(kelimeler[i].n, kelimeler[i].s); rr.setEnd(kelimeler[i].n, kelimeler[i].e); } catch (e) { return i; }
        if (rr.getBoundingClientRect().top >= ustAlt) return i;
      }
    }
    return 0;
  }
  function dokunulanKelime(e) {
    var p = e.target.closest('#govde .bolum .metin p, #govde .bolum .aciklama > p, #govde .bolum .ornek > p');
    if (!p) return -1;
    var sel = window.getSelection && window.getSelection();
    if (sel && !sel.isCollapsed && String(sel).trim()) return -1;
    var node = null, off = 0;
    if (document.caretPositionFromPoint) { var cp = document.caretPositionFromPoint(e.clientX, e.clientY); if (cp) { node = cp.offsetNode; off = cp.offset; } }
    else if (document.caretRangeFromPoint) { var cr = document.caretRangeFromPoint(e.clientX, e.clientY); if (cr) { node = cr.startContainer; off = cr.startOffset; } }
    kelimeler = topla();
    var ilk = -1;
    for (var i = 0; i < kelimeler.length; i++) {
      var w = kelimeler[i];
      if (w.p !== p) { if (ilk >= 0) break; continue; }
      if (ilk < 0) ilk = i;
      if (node && w.n === node && off <= w.e) return i;
      if (node && w.n !== node && (node.compareDocumentPosition(w.n) & Node.DOCUMENT_POSITION_FOLLOWING)) return i;
    }
    return ilk;
  }

  // ---------- Ekran açık kalsın ----------
  function ekranIste() {
    if (!('wakeLock' in navigator) || ekranKilidi) return;
    navigator.wakeLock.request('screen').then(function (k) { ekranKilidi = k; k.addEventListener('release', function () { ekranKilidi = null; }); }).catch(function () {});
  }
  function ekranBirak() { if (ekranKilidi) { ekranKilidi.release().catch(function () {}); ekranKilidi = null; } }

  // ---------- Dışarıya açılan ----------
  function ac() {
    kur(); hizYaz();
    acik = true; panel.hidden = false;
    document.body.classList.add('takip-acik');
    ustYaz();
    sira = -1;
    baslat();
  }
  function kapat() {
    durdur(); temizle(); sira = -1; acik = false;
    if (anim) { cancelAnimationFrame(anim); anim = 0; }
    if (panel) panel.hidden = true;
    document.body.classList.remove('takip-acik');
    ustYaz();
  }
  // Üst şeritteki Takip düğmesi: açıkken altın renkli yanar, basınca kapatır
  function ustYaz() {
    var b = document.querySelectorAll('.ust-takip');
    for (var i = 0; i < b.length; i++) {
      b[i].setAttribute('aria-pressed', acik ? 'true' : 'false');
      b[i].setAttribute('aria-label', acik ? T('Takibi kapat') : T('Takip'));
    }
  }

  R.takip = {
    ac: ac, kapat: kapat,
    acikMi: function () { return acik; },
    ustDugme: function () {
      return '<button type="button" class="ust-takip" data-takip-ac aria-pressed="' + (acik ? 'true' : 'false') + '" aria-label="' + (acik ? T('Takibi kapat') : T('Takip')) + '">' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 7h16M4 12h10M4 17h13"/></svg><span>' + T('Takip') + '</span></button>';
    },
    dugme: function () {
      return '<button type="button" class="dugme takip-dugme" data-takip-ac><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M4 7h16M4 12h10M4 17h13" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg> ' + T('Takip') + '</button>';
    }
  };
  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('[data-takip-ac]');
    if (!b) return;
    if (acik) kapat(); else ac();
  });
})();
