/* ============================================================
   Fon müziği

   Üst şeritteki nota düğmesiyle açılıp kapanır. Varsayılan kapalı.
   Dosya yalnızca düğmeye basan kişide yüklenir. Sayfa değişse de
   çalmaya devam eder. Ders sesli dinlenirken kendiliğinden kısılır.
   Açık bırakan kişi siteye döndüğünde, ilk dokunuşunda yeniden başlar
   (telefonlar sesin kendiliğinden başlamasına izin vermez).
   ============================================================ */
(function () {
  var R = window.RISALE = window.RISALE || {};
  var DOSYA = 'muzik/fon-piyano-ney.m4a';
  var NORMAL = 0.32, KISIK = 0.06, ANAHTAR = 'risale-fon';
  var ses = null, ctx = null, kazanc = null, acik = false, dersCaliyor = false, solma = null, hedef = 0;

  function T(s) { return R.T ? R.T(s) : s; }
  function tercih() { try { return localStorage.getItem(ANAHTAR) === '1'; } catch (e) { return false; } }
  function kaydet(v) { try { localStorage.setItem(ANAHTAR, v ? '1' : '0'); } catch (e) {} }

  function hazirla() {
    if (ses) return;
    ses = new Audio();
    ses.loop = true; ses.preload = 'auto'; ses.src = DOSYA;
    ses.setAttribute('playsinline', '');
    // Ses düzeyini Web Audio ile ayarla (iPhone'da audio.volume çalışmaz); olmazsa volume kullan
    try {
      var AC = window.AudioContext || window.webkitAudioContext;
      if (AC) {
        ctx = new AC();
        var kaynak = ctx.createMediaElementSource(ses);
        kazanc = ctx.createGain(); kazanc.gain.value = 0;
        kaynak.connect(kazanc); kazanc.connect(ctx.destination);
      }
    } catch (e) { ctx = null; kazanc = null; }
    if (!kazanc) ses.volume = 0;
  }

  function duzey() { return kazanc ? kazanc.gain.value : ses.volume; }
  function duzeyYaz(v) { v = Math.max(0, Math.min(1, v)); if (kazanc) kazanc.gain.value = v; else ses.volume = v; }

  // Yumuşak geçiş: süre (ms) içinde hedefe kay
  function kay(h, sure, bitince) {
    hedef = h;
    if (solma) clearInterval(solma);
    var bas = duzey(), t0 = Date.now();
    solma = setInterval(function () {
      var k = Math.min(1, (Date.now() - t0) / sure);
      duzeyYaz(bas + (h - bas) * (k * k * (3 - 2 * k)));
      if (k >= 1) { clearInterval(solma); solma = null; if (bitince) bitince(); }
    }, 40);
  }

  function hedefDuzey() { return dersCaliyor ? KISIK : NORMAL; }

  function baslat() {
    hazirla();
    acik = true; kaydet(true); yaz();
    if (ctx && ctx.state === 'suspended') ctx.resume();
    var p = ses.play();
    if (p && p.catch) p.catch(function () { acik = false; yaz(); });
    kay(hedefDuzey(), 1800);
  }
  function durdur() {
    acik = false; kaydet(false); yaz();
    if (!ses) return;
    kay(0, 900, function () { if (!acik) ses.pause(); });
  }

  function yaz() {
    var b = document.querySelectorAll('.fon-dugme');
    for (var i = 0; i < b.length; i++) {
      b[i].setAttribute('aria-pressed', acik ? 'true' : 'false');
      b[i].setAttribute('aria-label', acik ? T('Fon müziğini kapat') : T('Fon müziğini aç'));
      b[i].title = b[i].getAttribute('aria-label');
    }
  }

  // Ders sesi çalarken müzik kısılır, durunca geri gelir
  document.addEventListener('risale-ders-sesi', function (e) {
    dersCaliyor = !!(e.detail && e.detail.caliyor);
    if (acik && ses) kay(hedefDuzey(), dersCaliyor ? 600 : 1500);
  });

  // Daha önce açık bırakıldıysa: ilk dokunuşta yeniden başlat
  if (tercih()) {
    var ilk = function (e) {
      document.removeEventListener('pointerdown', ilk, true);
      document.removeEventListener('keydown', ilk, true);
      if (e.target && e.target.closest && e.target.closest('.fon-dugme')) return; // düğmenin kendisi zaten yönetir
      if (!acik && tercih()) baslat();
    };
    document.addEventListener('pointerdown', ilk, true);
    document.addEventListener('keydown', ilk, true);
  }

  document.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('.fon-dugme');
    if (!b) return;
    if (acik) durdur(); else baslat();
  });

  R.fon = {
    dugme: function () {
      var a = acik || tercih();
      var etiket = acik ? T('Fon müziğini kapat') : T('Fon müziğini aç');
      return '<button type="button" class="fon-dugme" aria-pressed="' + (acik ? 'true' : 'false') + '" aria-label="' + etiket + '" title="' + etiket + '"' + (a && !acik ? ' data-bekliyor' : '') + '>' +
        '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M9 18V6l10-2v12"/><circle cx="6.5" cy="18" r="2.5"/><circle cx="16.5" cy="16" r="2.5"/></svg></button>';
    },
    acikMi: function () { return acik; },
    ac: baslat, kapat: durdur
  };
})();
