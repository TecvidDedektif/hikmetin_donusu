/* ============================================================
   Perde sahneleri: "Ömrün Nereye Gidiyor?" / "Wie krijgt jouw tijd?"
   Sadece başlık, birkaç kelime ve şekil. Sohbetin metni buraya yazılmaz.
   Sıra, dersler/gencler-ozel-1.js içindeki "Perde" kutularıyla aynıdır;
   adım eklersen araclar/gencler/yap_ozel1.py içindeki P(...) satırlarını da düzelt.
   ============================================================ */
(function () {
  var P = PERDE, i;
  function rast(n) { var x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }   // hep aynı "rastgele"
  function cok(n, f) { var r = ''; for (var k = 0; k < n; k++) r += f(k); return r; }
  function e(a, ic, sinif, g) { return '<g class="e ' + (sinif || '') + '" data-a="' + a + '"' + (g ? ' style="--g:' + g + 's"' : '') + '>' + ic + '</g>'; }
  function y(x, yy, m, sinif, ek) { return '<text x="' + x + '" y="' + yy + '" class="' + sinif + '" ' + (ek || '') + '>' + m + '</text>'; }
  function bas(m) { return y(80, 108, m, 'bas'); }
  function zemin(r) { return '<rect x="-1200" y="-900" width="4000" height="2700" fill="' + r + '"/>'; }

  // ---------- Ortak parçalar ----------
  function telefon(x, yy, ic) {
    return '<g transform="translate(' + x + ' ' + yy + ')"><rect x="-10" y="-10" width="370" height="720" rx="58" fill="#05090c" stroke="#4d6874" stroke-width="5"/>' +
      '<rect width="350" height="700" rx="46" fill="#10242f"/>' + ic + '<rect x="125" y="14" width="100" height="24" rx="12" fill="#05090c"/></g>';
  }
  function ekranSuresi(t, soru) {
    var h = [150, 210, 120, 190, 240, 170, 225];
    return y(175, 104, t('Ekran süresi', 'Schermtijd'), 'kucuk soluk mer') + y(175, 156, t('dün', 'gisteren'), 'kucuk mer') +
      y(175, 268, soru, 'buyuk altin mer') +
      cok(7, function (k) { return '<rect x="' + (34 + k * 42) + '" y="' + (560 - h[k]) + '" width="28" height="' + h[k] + '" rx="8" fill="' + (k === 6 ? '#ffc857' : '#2f5564') + '"/>'; }) +
      cok(2, function (k) { return '<rect x="34" y="' + (594 + k * 36) + '" width="' + (210 - k * 60) + '" height="16" rx="8" fill="#2f5564"/>'; });
  }
  var KAGIT_GOLGE = '<filter id="kg" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="18" stdDeviation="22" flood-color="#000" flood-opacity=".45"/></filter>';
  function masa() {
    return '<defs>' + KAGIT_GOLGE + '<radialGradient id="ms" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#6b4a30"/><stop offset="1" stop-color="#2a1a10"/></radialGradient></defs>' + zemin('#2a1a10') +
      '<rect x="-1200" y="-900" width="4000" height="2700" fill="url(#ms)"/>' +
      cok(9, function (k) { var yy = 40 + k * 104; return '<path d="M-1200 ' + yy + 'C-200 ' + (yy + 22 * rast(k)) + ' 700 ' + (yy - 26 * rast(k + 9)) + ' 2800 ' + (yy + 10) + '" stroke="#1d110a" stroke-opacity=".38" stroke-width="3" fill="none"/>'; });
  }
  function kalem(x, yy, ac) {
    return '<g transform="translate(' + x + ' ' + yy + ') rotate(' + ac + ')"><rect x="0" y="-13" width="300" height="26" rx="4" fill="#e9a72f"/><rect x="0" y="-4" width="300" height="8" fill="#c98717"/><path d="M0-13L-46 0L0 13Z" fill="#f0d9b0"/><path d="M-46 0l16-4.500v9Z" fill="#1c2b33"/><rect x="300" y="-13" width="22" height="26" fill="#b9c4c8"/><rect x="322" y="-13" width="30" height="26" rx="8" fill="#e2725b"/></g>';
  }
  var YC = [56, 113, 176, 244, 312, 380];            // halkaların yarıçapları (içten dışa)
  var RENK = ['#ffc857', '#f3dc9c', '#bfe3c9', '#8fd3cf', '#5cb6c4', '#3f8ea6'];

  function kapak(t, alt) {
    return y(800, 440, t('Ömrün Nereye Gidiyor?', 'Wie krijgt jouw tijd?'), 'buyuk mer') + (alt ? y(800, 530, alt, 'yazi soluk mer') : '');
  }

  // ---------- 4. sahne: taş ----------
  var CX = 712, CY = 465;
  function halkaYazi(t) {
    return [
      { y: 600, x0: CX + 40, y0: CY + 26, m: t('Kalbin', 'Je hart') },
      { y: 500, x0: CX + 112, m: t('Bedenin', 'Je lichaam') },
      { y: 395, x0: 0, m: t('Evin, ailen', 'Je thuis') },
      { y: 305, x0: 0, m: t('Arkadaşların, okulun', 'Je vrienden, je school') },
      { y: 215, x0: 0, m: t('Ülken', 'Je land') },
      { y: 125, x0: 0, m: t('Bütün dünya', 'De hele wereld') }
    ];
  }
  function kartlar(t) {
    return [
      [384, 330, t('Video 2 saat', 'Video’s 2 uur')], [362, 440, t('Ünlüler 30 dk', 'Bekenden 30 min')], [377, 550, t('Transfer 40 dk', 'Transfers 40 min')],
      [462, 660, t('Diziler 1 saat', 'Series 1 uur')], [712, 187, t('Haber 20 dk', 'Nieuws 20 min')], [726, 675, t('Mesaj 45 dk', 'Appjes 45 min')], [712, 320, t('Anne 2 dk', 'Mama 2 min')]
    ];
  }

  P.baslat({
    id: 'gencler-ozel-1-perde', kilit: 'jexik9n9fc',
    sahneler: [
      // 0. Açılış: gençler gelirken
      { ad: ['Açılış', 'Welkom'], adim: 0, su: function () { return true; },
        ciz: function (t) { return kapak(t, t('Hoş geldiniz', 'Welkom')); },
        kur: function () { P.su.damla(800, 640); } },

      // 1. Kâğıt: 0 boş, 1 üç satır, 2 daireler
      { ad: ['Kâğıt', 'Het papier'], adim: 2,
        ciz: function (t) {
          return masa() +
            '<g transform="rotate(-1.200 800 480)"><rect x="150" y="150" width="1300" height="690" rx="6" fill="#f6eedd" filter="url(#kg)"/>' +
            e('1', y(220, 262, t('En önemli üç şey', 'Drie belangrijke dingen'), 'orta koyu', 'style="font-size:' + t(54, 45) + 'px"')) +
            cok(3, function (k) { var yy = 400 + k * 130; return e('1', y(222, yy, (k + 1) + '.', 'orta koyu') + '<path class="ciz" pathLength="1" style="--g:' + (.5 + k * .7) + 's" d="M300 ' + yy + 'q60 -9 120 0t120 0t120 0" stroke="#1c2b33" stroke-width="5" fill="none" stroke-linecap="round"/>', '', k * .7); }) +
            cok(6, function (k) { var r = [44, 92, 142, 192, 242, 292][k]; return '<g class="e" data-a="2" style="--g:' + k * .75 + 's"><circle class="ciz" pathLength="1" style="--g:' + k * .75 + 's" cx="1080" cy="495" r="' + r + '" fill="none" stroke="#1c2b33" stroke-width="6" transform="rotate(-90 1080 495)"/></g>'; }) +
            '</g>' + e('0-1', kalem(1050, 600, -34)) + e('2', kalem(1398, 250, -58), '', 4.4) + bas(t('Kâğıt', 'Het papier'));
        } },

      // 2. Ayna: 0 telefon, 1 sessiz, 2 üç şeye kaç dakika, 3 sessiz, 4 yılda kaç gün, 5 on yılda, 6 iki nimet
      { ad: ['Ayna', 'De spiegel'], adim: 6, sessiz: [1, 3], saat: 4,
        ciz: function (t) {
          return zemin('#0e222d') +
            e('0-1', telefon(625, 130, ekranSuresi(t, '?'))) +
            e('2-3', cok(3, function (k) { var yy = 330 + k * 180; return '<rect x="330" y="' + (yy - 92) + '" width="940" height="140" rx="20" fill="#f6eedd"/>' + y(380, yy, (k + 1) + '.', 'orta koyu') + '<path d="M470 ' + (yy - 4) + 'q55 -8 110 0t110 0t110 0" stroke="#1c2b33" stroke-width="5" fill="none" stroke-linecap="round" opacity=".55"/>' + y(1220, yy, '<tspan fill="#c8482a">?</tspan> ' + t('dakika', 'minuten'), 'orta koyu', 'text-anchor="end" style="font-size:54px"'); })) +
            e('4-5', '<g class="dugme" data-saat="-1"><circle cx="122" cy="236" r="34"/><path d="M106 236h32" stroke="#a9bfc6" stroke-width="5"/></g><g class="dugme" data-saat="1"><circle cx="210" cy="236" r="34"/><path d="M194 236h32M210 220v32" stroke="#a9bfc6" stroke-width="5"/></g>' + y(272, 252, '', 'orta', 'id="sa"')) +
            e('4', y(1520, 252, '', 'orta altin', 'id="gn" text-anchor="end"') + '<g id="yil">' + cok(365, function (k) { return '<rect x="' + (82 + (k % 37) * 39) + '" y="' + (330 + Math.floor(k / 37) * 50) + '" width="31" height="38" rx="6"/>'; }) + '</g>') .replace('data-a="4"', 'data-a="4-4"') +
            e('5-5', y(1520, 176, t('on yılda', 'in tien jaar'), 'yazi soluk', 'text-anchor="end"') + y(1520, 252, '', 'orta altin', 'id="onyil" text-anchor="end"') + '<g id="aylar">' + cok(120, function (k) { return '<rect x="' + (82 + (k % 20) * 72) + '" y="' + (340 + Math.floor(k / 20) * 82) + '" width="62" height="70" rx="10"/>'; }) + '</g>') +
            e('6', '<g transform="translate(520 330)"><path d="M0 74C-120 -6 -70 -104 0 -44C70 -104 120 -6 0 74Z" fill="#ff7a59"/><path d="M-96 -8h52l20 -36l28 70l22 -34h70" stroke="#fdf8ec" stroke-width="8" fill="none" stroke-linejoin="round" stroke-linecap="round"/></g>' + y(520, 500, t('Sağlık', 'Gezondheid'), 'orta mer')) +
            e('6', '<g transform="translate(1080 320)"><circle r="88" fill="none" stroke="#ffc857" stroke-width="12"/><path d="M0 -50V0L36 24" stroke="#fdf8ec" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>' + y(1080, 500, t('Boş vakit', 'Vrije tijd'), 'orta mer'), '', .5) +
            e('6', t(y(800, 650, '“İki nimet var ki insanların çoğu', 'yazi mer') + y(800, 710, 'onlarda aldanır.”', 'yazi mer'), y(800, 650, '“Er zijn twee gunsten waarin veel mensen', 'yazi mer') + y(800, 710, 'zich laten bedriegen.”', 'yazi mer')) + y(800, 786, t('Buhârî', 'Bukhari'), 'kucuk soluk mer'), '', 1) +
            bas(t('Ayna', 'De spiegel'));
        },
        kur: function (g) {
          var S = this;
          g.querySelectorAll('[data-saat]').forEach(function (b) { b.addEventListener('click', function () { S.degis(+b.dataset.saat); }); });
          this.hesap(g);
        },
        degis: function (n) { this.saat = Math.max(1, Math.min(16, this.saat + n)); this.hesap(document.querySelector('.sahne-g.acik')); },
        tus: function (k, a) { if (a < 4 || a > 5) return false; if (k === 'ArrowUp' || k === '+') this.degis(1); else if (k === 'ArrowDown' || k === '-') this.degis(-1); else return false; return true; },
        hesap: function (g) {
          var t = P.t, h = this.saat, gun = Math.floor(h * 365 / 24), ay = h * 5, yil = Math.floor(ay / 12), k = ay % 12;
          g.querySelector('#sa').textContent = t('Günde ' + h + ' saat', h + ' uur per dag');
          g.querySelector('#gn').textContent = t('yılda ' + gun + ' gün', gun + ' dagen per jaar');
          var yy = yil ? t(yil + ' yıl', yil + ' jaar') : '', aa = k ? t(k + ' ay', k + (k === 1 ? ' maand' : ' maanden')) : '';
          g.querySelector('#onyil').textContent = [yy, aa].filter(Boolean).join(t(' ', ' en '));
          [['#yil', gun, 6], ['#aylar', ay, 25]].forEach(function (z) {
            g.querySelectorAll(z[0] + ' rect').forEach(function (r, i) { r.style.transition = 'fill .5s ' + Math.min(i, z[1]) * z[2] + 'ms'; r.setAttribute('fill', i < z[1] ? '#ff7a59' : '#27485a'); });
          });
        } },

      // 3. Benim hikâyem: 0 gece, 1 gün ağarır
      { ad: ['Benim hikâyem', 'Mijn verhaal'], adim: 1,
        ciz: function (t) {
          var ev = [[-300, 250, 210], [-60, 180, 280], [130, 230, 200], [370, 190, 320], [570, 260, 230], [840, 200, 300], [1050, 240, 210], [1300, 190, 270], [1500, 280, 220], [1790, 240, 260]];
          return '<defs><linearGradient id="gc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#050d18"/><stop offset="1" stop-color="#1c3a55"/></linearGradient><linearGradient id="sb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2d5f8c"/><stop offset=".55" stop-color="#e79a6d"/><stop offset="1" stop-color="#ffd98a"/></linearGradient><radialGradient id="gn2"><stop offset="0" stop-color="#fff3c9"/><stop offset=".3" stop-color="#ffd98a" stop-opacity=".8"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>' +
            zemin('#050d18') + '<rect x="-1200" y="-200" width="4000" height="1100" fill="url(#gc)"/><rect x="-1200" y="895" width="4000" height="900" fill="#07121a"/>' +
            e('0-0', cok(70, function (k) { return '<circle cx="' + (-500 + rast(k) * 2600) + '" cy="' + rast(k + 200) * 520 + '" r="' + (1.5 + rast(k + 400) * 2.6) + '" fill="#fff" opacity="' + (.35 + rast(k + 600) * .6) + '"/>'; }) + '<path d="M1290 130a76 76 0 1 0 76 108a62 62 0 1 1 -76 -108Z" fill="#f6eedd"/>') +
            '<g class="e" data-a="1" style="transition-duration:4s"><rect x="-1200" y="-900" width="4000" height="1800" fill="url(#sb)"/><circle cx="930" cy="640" r="420" fill="url(#gn2)"/></g>' +
            cok(ev.length, function (k) {
              var b = ev[k], ust = 900 - b[2];
              return '<path d="M' + b[0] + ' 900V' + ust + 'l' + b[1] / 2 + ' -70l' + b[1] / 2 + ' 70V900Z" fill="' + (k % 2 ? '#0c1c28' : '#091621') + '"/>' +
                cok(2, function (j) { var acik = k === 5 && j === 0; return '<rect x="' + (b[0] + b[1] * (.2 + j * .38)) + '" y="' + (ust + 50) + '" width="38" height="50" rx="3" fill="' + (acik ? '#ffc857' : '#132c3b') + '"/>'; });
            }) + e('0-0', '<circle class="nefes" cx="899" cy="675" r="150" fill="url(#gn2)"/>') +
            e('0-0', y(80, 260, '1984', 'buyuk altin')) + bas(t('Benim hikâyem', 'Mijn verhaal'));
        } },

      // 4. Taş: 0 radyo, 1 göl, 2 taş düşer, 3–8 halkaların adları, 9 büyük iş/küçük iş, 10 kartlar, 11 sessiz
      { ad: ['Suya atılan taş', 'De steen in het water'], adim: 11, sessiz: [11], su: function (a) { return a >= 1; },
        ciz: function (t) {
          var L = halkaYazi(t);
          return e('0-0', '<defs><linearGradient id="rd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a5a34"/><stop offset="1" stop-color="#5b3820"/></linearGradient></defs>' + zemin('#0e1a22') +
              cok(3, function (k) { return '<circle cx="800" cy="520" r="330" fill="none" stroke="#ff7a59" stroke-width="7" style="animation:dalga 3.6s ' + k * 1.2 + 's infinite linear;transform-box:fill-box;transform-origin:center"/>'; }) +
              '<rect x="520" y="350" width="560" height="350" rx="46" fill="url(#rd)" stroke="#3a2212" stroke-width="8"/><circle cx="672" cy="525" r="112" fill="#2a1a10"/>' + cok(9, function (k) { var dy = -80 + k * 20, w = Math.sqrt(100 * 100 - dy * dy); return '<path d="M' + (672 - w) + ' ' + (525 + dy) + 'h' + 2 * w + '" stroke="#c99a5b" stroke-width="7"/>'; }) +
              '<rect x="820" y="410" width="214" height="104" rx="12" fill="#f3dc9c"/>' + cok(9, function (k) { return '<path d="M' + (842 + k * 21) + ' 440v' + (k % 2 ? 22 : 36) + '" stroke="#5b3820" stroke-width="4"/>'; }) + '<path class="nabiz" d="M938 424v78" stroke="#c8482a" stroke-width="6"/><circle cx="868" cy="604" r="36" fill="#e6c78f" stroke="#3a2212" stroke-width="6"/><circle cx="984" cy="604" r="36" fill="#e6c78f" stroke="#3a2212" stroke-width="6"/><path d="M560 700v26M1040 700v26" stroke="#3a2212" stroke-width="22"/>') +
            // halkalar
            cok(6, function (k) { var j = 5 - k; return '<g class="e buyu" data-a="2" style="--g:' + (1 + j * .5) + 's"><circle id="hk' + j + '" cx="' + CX + '" cy="' + CY + '" r="' + YC[j] + '" fill="' + RENK[j] + '" fill-opacity="0" stroke="' + RENK[j] + '" stroke-width="' + (8 - j * .6) + '" style="transition:fill-opacity .9s, stroke-opacity .9s"/></g>'; }) +
            '<g id="tas" style="transform-box:fill-box;transform-origin:center"><path d="M' + (CX - 34) + ' ' + (CY + 6) + 'c-4 -26 18 -40 42 -36c24 4 36 24 26 42c-10 18 -62 20 -68 -6Z" fill="#cbb9a0"/><path d="M' + (CX - 14) + ' ' + (CY - 16) + 'c10 -9 26 -8 34 0" stroke="#f6eedd" stroke-width="5" fill="none" stroke-linecap="round"/></g>' +
            // adlar
            cok(6, function (k) {
              var l = L[k], r = YC[k], dy = l.y - CY, yol;
              if (k === 0) yol = 'M' + (CX + 34) + ' ' + (CY + 34) + 'L' + (CX + 34 + (l.y - CY - 34)) + ' ' + l.y + 'H1110';
              else yol = 'M' + (CX + Math.sqrt(r * r - dy * dy)) + ' ' + l.y + 'H1110';
              return e(String(3 + k), '<path d="' + yol + '" stroke="' + RENK[k] + '" stroke-width="4" fill="none"/><circle cx="1110" cy="' + l.y + '" r="8" fill="' + RENK[k] + '"/>' + y(1134, l.y + 15, l.m, 'yazi', 'style="font-size:' + (k === 0 ? 54 : 42) + 'px;fill:' + (k === 0 ? '#ffc857' : '#fdf8ec') + '"'));
            }) +
            e('9-9', y(1134, 654, t('en büyük işin', 'je grootste taak'), 'kucuk altin') + y(1134, 173, t('en küçük işin', 'je kleinste taak'), 'kucuk soluk')) +
            // kartlar (sürüklenebilir)
            e('10', y(1134, 780, t('Bir gencin dünü', 'Iemands dag van gisteren'), 'kucuk soluk')) +
            cok(7, function (k) { var c = kartlar(t)[k]; return '<g class="kart" transform="translate(' + c[0] + ' ' + c[1] + ')">' + e('10', '<rect x="-128" y="-34" width="256" height="68" rx="12" fill="#f6eedd" stroke="#1c2b33" stroke-width="3"/>' + y(0, 11, c[2], 'koyu mer', 'style="font:700 31px Figtree,sans-serif"'), 'buyu', .3 + k * .35) + '</g>'; }) +
            e('10', '<g class="nabiz">' + y(CX, CY + 24, '?', 'orta mer koyu', 'style="font-size:76px"') + '</g>', '', 3.6) +
            t(y(80, 108, 'Suya', 'bas') + y(80, 178, 'atılan taş', 'bas'), y(80, 108, 'De steen', 'bas') + y(80, 178, 'in het water', 'bas'));
        },
        kur: function (g) {
          g.querySelectorAll('.kart').forEach(function (k) {
            var bas = null;
            k.addEventListener('pointerdown', function (ev) { var m = k.transform.baseVal.getItem(0).matrix, n = P.nokta(ev); bas = [m.e - n.x, m.f - n.y]; k.setPointerCapture(ev.pointerId); g.appendChild(k); });
            k.addEventListener('pointermove', function (ev) { if (!bas) return; var n = P.nokta(ev); k.setAttribute('transform', 'translate(' + (n.x + bas[0]) + ' ' + (n.y + bas[1]) + ')'); });
            k.addEventListener('pointerup', function () { bas = null; });
            k.addEventListener('pointercancel', function () { bas = null; });
          });
        },
        adimda: function (a, g, hizli) {
          var tas = g.querySelector('#tas'), S = this;
          if (a === 2 && S.son !== 2 && !hizli && tas.animate) {
            tas.style.opacity = 0;
            tas.animate([{ transform: 'translate(140px,-560px) scale(4.200) rotate(-70deg)', opacity: 1 }, { transform: 'scale(.85)', opacity: 1 }], { duration: 850, easing: 'cubic-bezier(.5,0,.9,.6)' }).onfinish = function () {
              tas.animate([{ opacity: 1, transform: 'scale(.85)' }, { opacity: 0, transform: 'scale(.3)' }], { duration: 700 }); P.su.damla(CX, CY);
              setTimeout(function () { P.su.damla(CX, CY); }, 420);
            };
          } else if (a !== 2 || hizli) tas.style.opacity = 0;
          S.son = a;
          for (var k = 0; k < 6; k++) {
            var c = g.querySelector('#hk' + k), dolu = a >= 10 ? (k === 0 ? .92 : .10) : a === 9 ? [.95, .62, .42, .26, .12, .04][k] : a >= 3 && a <= 8 ? (a - 3 === k ? .55 : a - 3 > k ? .16 : 0) : 0;
            c.setAttribute('fill-opacity', dolu); c.style.fillOpacity = dolu;
          }
        } },

      // 5. Derbi: 0 bitmeyen akış, 1 stadyum, 2 ışıklar söner: şehir, 3 yorumlar, 4 dakikalar, 5 yirmi dört saat
      { ad: ['Derbi', 'De derby'], adim: 5,
        ciz: function (t) {
          function akisKart(k) { var r = ['#ff7a59', '#5cc3c9', '#ffc857', '#b58be0'][k % 4]; return '<g transform="translate(24 ' + k * 160 + ')"><rect width="302" height="144" rx="18" fill="#1b3542"/><rect x="16" y="16" width="110" height="112" rx="12" fill="' + r + '"/><path d="M58 52v40l34 -20Z" fill="#fff"/><rect x="142" y="26" width="140" height="16" rx="8" fill="#4d6874"/><rect x="142" y="56" width="104" height="16" rx="8" fill="#37525f"/><rect x="142" y="98" width="70" height="16" rx="8" fill="' + r + '"/></g>'; }
          function tribun(yon) {   // iki yaka: turuncu ve mavi
            return cok(9, function (s) { return cok(26, function (k) { var x = 800 + yon * (24 + k * 29 + (s % 2) * 12), yy = 470 - s * 27 - Math.pow(k / 26, 2) * -70; return '<circle cx="' + x + '" cy="' + yy + '" r="11.500" fill="' + (yon < 0 ? ['#ff8d4d', '#e8662b', '#ffb27a'] : ['#6fa8ff', '#3f7be0', '#a9ccff'])[(k * 7 + s * 3) % 3] + '" style="animation:zipla ' + (.7 + rast(k + s * 31) * .7).toFixed(2) + 's ' + (rast(k * 3 + s)).toFixed(2) + 's infinite ease-in-out"/>'; }); });
          }
          function isikli(x) { return '<path d="M' + x + ' 610V170" stroke="#8fa5ad" stroke-width="12"/><rect x="' + (x - 62) + '" y="118" width="124" height="66" rx="8" fill="#dfe9ec"/>' + cok(6, function (k) { return '<circle cx="' + (x - 40 + (k % 3) * 40) + '" cy="' + (136 + Math.floor(k / 3) * 30) + '" r="12" fill="#fff"/>'; }) + '<path d="M' + (x - 60) + ' 184L' + (x < 800 ? x - 30 : x - 720) + ' 800H' + (x < 800 ? x + 720 : x + 30) + 'L' + (x + 60) + ' 184Z" fill="#fff" opacity=".07"/>'; }
          var bina = cok(17, function (k) {
            var w = 96 + rast(k + 50) * 60, h = 170 + rast(k + 80) * 330, x = -260 + k * 126;
            return '<rect x="' + x + '" y="' + (900 - h) + '" width="' + w + '" height="' + h + '" fill="' + (k % 2 ? '#101c26' : '#0b151d') + '"/>' +
              cok(Math.floor(h / 62) * 3, function (j) { var yan = rast(k * 17 + j) > .45; return yan ? '<rect x="' + (x + 14 + (j % 3) * (w - 28) / 3) + '" y="' + (900 - h + 22 + Math.floor(j / 3) * 60) + '" width="18" height="28" fill="#ffc857" class="pen" style="transition:opacity .5s ' + (2 + rast(k * 5 + j * 3) * 9).toFixed(1) + 's"/>' : ''; });
          });
          function balon(x, yy, w, r, sag, sac) { return '<path d="M' + x + ' ' + yy + 'h' + w + 'a26 26 0 0 1 26 26v52a26 26 0 0 1 -26 26h' + (sag ? '-30l10 34l-54 -34h' + -(w - 74) : -(w - 74) + 'l-54 34l10 -34h-30') + 'a26 26 0 0 1 -26 -26v-52a26 26 0 0 1 26 -26Z" fill="' + r + '"/>' + y(x + w / 2, yy + 69, sac, 'mer', 'style="font:800 52px Figtree,sans-serif;fill:#0e1a22;letter-spacing:4px"'); }
          var sub = [[t('Dua', 'Dua'), 5, '5'], [t('Yardım', 'Helpen'), 10, '10'], [t('Video', 'Filmpjes'), 180, '180']];
          return zemin('#0e1a22') +
            e('0-0', '<defs><clipPath id="tc"><rect width="350" height="700" rx="46"/></clipPath></defs>' + telefon(625, 130, '<g clip-path="url(#tc)"><g style="animation:kay 7s linear infinite">' + cok(10, akisKart) + '</g></g>') + '<path class="suzul" d="M1090 380v190m-46 -48l46 48l46 -48" stroke="#ffc857" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') +
            e('1-1', zemin('#10222d') + '<path d="M-20 560Q800 380 1620 560H2800V1800H-1200V560Z" fill="#1a7a4a"/>' + cok(6, function (k) { return '<path d="M' + (-20 + k * 280) + ' ' + (540 - Math.sin((k + .5) / 6 * 3.14) * 60) + 'L' + (-300 + k * 380) + ' 1500h190L' + (120 + k * 280) + ' 530Z" fill="#fff" opacity=".045"/>'; }) + tribun(-1) + tribun(1) + '<path d="M800 520V1800" stroke="#fff" stroke-width="6" opacity=".8"/><ellipse cx="800" cy="720" rx="230" ry="84" fill="none" stroke="#fff" stroke-width="6" opacity=".8"/><circle cx="800" cy="716" r="20" fill="#fff"/>' + '<g transform="translate(0 70)">' + isikli(110) + isikli(1490) + '</g>') +
            e('2-2', zemin('#060c12') + '<rect x="-1200" y="0" width="4000" height="900" fill="#0a131b"/>' + '<g id="sehir">' + bina + '</g><rect x="-1200" y="899" width="4000" height="900" fill="#060c12"/>') +
            e('3-3', balon(150, 210, 420, '#ff8d4d', false, '!!!') + balon(960, 280, 440, '#6fa8ff', true, '?!')) + e('3-3', balon(250, 400, 500, '#ffb27a', false, '#@%!'), 'alttan', .5) + e('3-3', balon(880, 480, 520, '#a9ccff', true, '!!!'), 'alttan', 1) + e('3-3', balon(160, 610, 460, '#ff8d4d', false, '?!!'), 'alttan', 1.5) + e('3-3', balon(1010, 690, 400, '#6fa8ff', true, '#!%'), 'alttan', 2) +
            cok(3, function (k) { var b = sub[k], yy = 300 + k * 190; return e('4-4', y(330, yy + 52, b[0], 'orta', 'text-anchor="end"') + '<rect x="370" y="' + yy + '" width="' + b[1] * 5 + '" height="76" rx="10" fill="' + (k < 2 ? '#ffc857' : '#ff7a59') + '"/>' + (k < 2 ? y(390 + b[1] * 5, yy + 53, b[2] + ' ' + t('dakika', 'min'), 'yazi') : y(1240, yy + 53, b[2] + ' ' + t('dakika', 'min'), 'yazi koyu', 'text-anchor="end"')), '', k * .6); }) +
            e('5', '<g transform="translate(800 490)">' + cok(24, function (k) { var a1 = (k * 15 - 90 + 1.2) * Math.PI / 180, a2 = (k * 15 - 75 - 1.2) * Math.PI / 180, R = 330, q = 190, w = k === 20; return '<path ' + '' + ' d="M' + R * Math.cos(a1) + ' ' + R * Math.sin(a1) + 'A' + R + ' ' + R + ' 0 0 1 ' + R * Math.cos(a2) + ' ' + R * Math.sin(a2) + 'L' + q * Math.cos(a2) + ' ' + q * Math.sin(a2) + 'A' + q + ' ' + q + ' 0 0 0 ' + q * Math.cos(a1) + ' ' + q * Math.sin(a1) + 'Z" fill="' + (w ? '#ffc857' : '#27485a') + '"/>'; }) + y(0, 4, '24', 'buyuk mer') + y(0, 62, t('saat', 'uur'), 'yazi soluk mer') + '</g><path d="M356 292H526" stroke="#ffc857" stroke-width="5"/>' + t(y(80, 280, 'Bir saat de', 'yazi altin') + y(80, 332, 'kalbin için', 'yazi altin'), y(80, 280, 'Eén uur voor', 'yazi altin') + y(80, 332, 'je hart', 'yazi altin'))) +
            bas(t('Derbi', 'De derby'));
        },
        adimda: function (a, g) { g.querySelectorAll('.pen').forEach(function (p) { p.style.opacity = a === 2 ? 0 : 1; if (a !== 2) p.style.transitionDuration = '0s'; else p.style.transitionDuration = '.5s'; }); } },

      // 6. Asıl dava: 0 mahkeme, 1 bahçe, 2 çiftlik, 3 dünya, 4 okul/iş/sonsuz, 5 paket, 6 açılır, 7 kavşak, 8 soru
      { ad: ['Asıl dava', 'De zaak die er echt toe doet'], adim: 8,
        ciz: function (t) {
          function agac(x, yy, o) { return '<g transform="translate(' + x + ' ' + yy + ') scale(' + o + ')"><rect x="-9" y="-50" width="18" height="52" fill="#7a5230"/><circle cy="-92" r="54" fill="#4fae72"/><circle cx="-34" cy="-66" r="34" fill="#3f9a62"/><circle cx="34" cy="-68" r="36" fill="#5cbd7f"/></g>'; }
          var mahkeme = '<path d="M250 330L560 170L870 330Z" fill="#e9dfc9"/><circle cx="560" cy="272" r="34" fill="#c9a14f"/><rect x="262" y="330" width="596" height="38" fill="#d6c9ac"/>' + cok(6, function (k) { return k === 2 || k === 3 ? '' : '<rect x="' + (290 + k * 98) + '" y="368" width="50" height="300" fill="#f3ead6"/><rect x="' + (280 + k * 98) + '" y="368" width="70" height="20" fill="#d6c9ac"/><rect x="' + (280 + k * 98) + '" y="648" width="70" height="20" fill="#d6c9ac"/>'; }) + '<path d="M478 668V470a82 82 0 0 1 164 0V668Z" fill="#5b3820"/><path d="M560 390V668" stroke="#3a2212" stroke-width="5"/><circle cx="544" cy="560" r="8" fill="#ffc857"/><circle cx="576" cy="560" r="8" fill="#ffc857"/>' + cok(3, function (k) { return '<rect x="' + (240 - k * 24) + '" y="' + (668 + k * 28) + '" width="' + (640 + k * 48) + '" height="28" fill="' + ['#d6c9ac', '#c6b898', '#b5a685'][k] + '"/>'; });
          function et(m) { return y(1190, 800, m, 'yazi mer'); }
          return zemin('#12303b') + '<rect x="-1200" y="752" width="4000" height="1100" fill="#0d232c"/>' +
            e('0-3', mahkeme) +
            e('1-1', '<rect x="1070" y="700" width="240" height="26" rx="8" fill="#4fae72"/>' + agac(1190, 702, 1) + cok(5, function (k) { return '<path d="M' + (1080 + k * 55) + ' 702v-34" stroke="#f3ead6" stroke-width="10"/>'; }) + '<path d="M1074 684h232" stroke="#f3ead6" stroke-width="8"/>' + et(t('küçük bir bahçe', 'een tuintje')), 'buyu') +
            e('2-2', '<path d="M930 728Q1200 560 1500 728Z" fill="#4fae72"/>' + cok(5, function (k) { return '<path d="M' + (990 + k * 90) + ' 728Q' + (1090 + k * 52) + ' 660 ' + (1130 + k * 34) + ' 646" stroke="#d9c26a" stroke-width="12" fill="none"/>'; }) + '<g transform="translate(1190 640)"><path d="M-70 0V-86L0 -140L70 -86V0Z" fill="#c8482a"/><rect x="-24" y="-60" width="48" height="60" fill="#f3ead6"/><path d="M-24 -60L24 0M24 -60L-24 0" stroke="#c8482a" stroke-width="5"/></g>' + agac(1000, 712, .9) + agac(1400, 712, 1.1) + agac(1450, 722, .7) + et(t('koca bir çiftlik', 'een enorme boerderij')), 'buyu') +
            e('3-3', '<defs><radialGradient id="dn" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#7fd6e0"/><stop offset="1" stop-color="#1b6f8d"/></radialGradient><clipPath id="dc"><circle cx="1190" cy="455" r="230"/></clipPath></defs><circle class="nefes" cx="1190" cy="455" r="264" fill="#ffc857" opacity=".18"/><circle cx="1190" cy="455" r="230" fill="url(#dn)"/><g clip-path="url(#dc)" fill="#5cbd7f"><path d="M1010 330q60 -70 130 -50q30 40 -20 70q10 50 -50 70q-30 50 -60 20Z"/><path d="M1090 470q60 0 70 50q-10 80 -50 120q-40 -40 -40 -100Z"/><path d="M1220 290q90 -40 190 40q30 80 -40 90q-50 60 -90 20q-70 0 -80 -60q-10 -60 20 -90Z"/><path d="M1240 470q70 -10 90 40q-20 90 -60 110q-50 -50 -50 -110Z"/></g>' + et(t('bütün dünya, sonsuza kadar', 'de hele wereld, voor altijd')), 'buyu') +
            e('4-4', zemin('#0e222d') +
              '<rect x="100" y="270" width="216" height="92" rx="12" fill="#5cc3c9"/>' + y(340, 332, t('18 yıl okul', '18 jaar school'), 'orta')) +
            e('4-4', '<rect x="100" y="440" width="540" height="92" rx="12" fill="#ffc857"/>' + y(664, 502, t('45 yıl iş', '45 jaar werk'), 'orta'), '', 1.1) +
            e('4-4', '<rect class="sonsuz" x="100" y="610" width="3000" height="92" rx="12" fill="#fdf8ec"/>' + y(140, 674, t('sonsuz hayat', 'een leven zonder einde'), 'orta koyu') + y(100, 790, t('günde kaç dakika?', 'hoeveel minuten per dag?'), 'yazi altin'), '', 2.4) +
            e('5-6', '<defs><radialGradient id="pk" cx=".5" cy=".55" r=".6"><stop offset="0" stop-color="#2c4a55"/><stop offset="1" stop-color="#0e222d"/></radialGradient></defs>' + zemin('#0e222d') + '<rect x="0" y="0" width="1600" height="900" fill="url(#pk)"/>') +
            e('6-6', '<defs><linearGradient id="is2" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ffe6a3"/><stop offset="1" stop-color="#ffc857" stop-opacity="0"/></linearGradient></defs><path d="M610 500L330 40H1270L990 500Z" fill="url(#is2)"/>' + cok(16, function (k) { return '<circle class="nefes" style="animation-delay:-' + (k * .37).toFixed(2) + 's" cx="' + (480 + rast(k) * 640) + '" cy="' + (90 + rast(k + 40) * 330) + '" r="' + (4 + rast(k + 9) * 7) + '" fill="#fff3c9"/>'; })) +
            e('5-6', '<rect x="600" y="500" width="400" height="270" rx="10" fill="#c8482a"/><rect x="770" y="500" width="60" height="270" fill="#ffc857"/>') +
            '<g id="kapak" style="transition:transform 1.4s cubic-bezier(.3,.8,.3,1);transform-origin:1010px 500px">' + e('5-6', '<rect x="576" y="428" width="448" height="80" rx="10" fill="#dd5a39"/><rect x="770" y="428" width="60" height="80" fill="#ffd98a"/><path d="M800 428C740 330 640 350 680 408C700 436 770 432 800 428C860 330 960 350 920 408C900 436 830 432 800 428Z" fill="none" stroke="#ffc857" stroke-width="20" stroke-linejoin="round"/>') + '</g>' +
            e('7-7', zemin('#0a151d') + '<path d="M400 1676L770 480H830L1200 1676Z" fill="#26343d"/><path d="M770 490L230 330L200 380L780 560ZM830 490L1370 330L1400 380L820 560Z" fill="#26343d"/><path d="M770 480L786 320H814L830 480Z" fill="#26343d"/><path d="M800 1180v-80M800 1030v-80M800 880v-60M800 780v-50M800 690v-40M800 610v-30" stroke="#ffc857" stroke-width="9"/><path d="M700 900L560 520H1040L900 900Z" fill="#ffe6a3" opacity=".14"/>' +
              '<g style="animation:yagmur .75s linear infinite">' + cok(120, function (k) { var x = -100 + rast(k) * 1860, yy = -320 + rast(k + 300) * 1240; return '<path d="M' + x + ' ' + yy + 'l-12 60" stroke="#9fc4d0" stroke-width="3" opacity=".5"/>'; }) + '</g>' + ['?', '?', '?'].map(function (q, k) { return y([210, 800, 1390][k], [300, 288, 300][k], q, 'buyuk altin mer nefes', 'style="animation-delay:-' + k * 1.2 + 's"'); }).join('')) +
            e('8', zemin('#0e222d') + t(y(800, 420, 'Sen neden', 'buyuk mer') + y(800, 556, 'inanıyorsun?', 'buyuk mer altin'), y(800, 420, 'Waarom', 'buyuk mer') + y(800, 556, 'geloof jij?', 'buyuk mer altin'))) +
            bas(t('Asıl dava', 'De zaak die er echt toe doet'));
        },
        adimda: function (a, g) { g.querySelector('#kapak').style.transform = a === 6 ? 'translate(120px,-30px) rotate(38deg)' : 'none'; } },

      // 7. İkinci ekran: 0 telefon, 1 defter, 2–4 yazıldı, 5 altına döner, 6 sessiz, 7 kum saati, 8–10 âyetler
      { ad: ['İkinci ekran', 'Het tweede scherm'], adim: 10, sessiz: [6],
        ciz: function (t) {
          var SY = [t('Annene bir bardak su', 'Een glas water voor je moeder'), t('Gece bir dua', 'Een dua in de nacht'), t('Bugün buraya geldin', 'Je bent vandaag gekomen')];
          var AR = ['وَالْعَصْرِ', 'إِنَّ الْإِنْسَانَ لَفِي خُسْرٍ', 'إِلَّا الَّذِينَ آمَنُوا وَعَمِلُوا الصَّالِحَاتِ', 'وَتَوَاصَوْا بِالْحَقِّ وَتَوَاصَوْا بِالصَّبْرِ'];
          return zemin('#0e222d') +
            e('0-5', telefon(170, 165, ekranSuresi(t, '?')), 'alttan') +
            e('1-5', '<g transform="translate(1060 510)"><ellipse cy="318" rx="430" ry="26" fill="#000" opacity=".3"/><path d="M0 -300C-120 -350 -330 -344 -430 -310V290C-330 256 -120 250 0 300C120 250 330 256 430 290V-310C330 -344 120 -350 0 -300Z" fill="#f6eedd" stroke="#8a5a34" stroke-width="10" stroke-linejoin="round"/><path d="M0 -300V300" stroke="#cdbd98" stroke-width="6"/></g>', 'alttan') +
            // sol sayfa: güzel olmayan satırlar, sonra altına döner
            cok(5, function (k) { return e('1-5', '<path class="kotu" d="M690 ' + (330 + k * 92) + 'q40 -10 80 0t80 0t' + (80 - (k % 3) * 24) + ' 0" stroke="#7d868a" stroke-width="13" fill="none" stroke-linecap="round" style="transition:stroke 1.2s ' + k * .45 + 's"/>', '', .5 + k * .15); }) +
            e('5-5', cok(9, function (k) { return '<circle class="nefes" style="animation-delay:-' + (k * .4) + 's" cx="' + (680 + rast(k) * 300) + '" cy="' + (300 + rast(k + 20) * 430) + '" r="' + (5 + rast(k + 3) * 7) + '" fill="#ffc857"/>'; }), '', 1.4) +
            cok(3, function (k) {
              var s = SY[k].split(' '), n = Math.ceil(s.length / 2), yy = 320 + k * 156;
              return e((2 + k) + '-5', '<path d="M1098 ' + (yy - 4) + 'l14 16l28 -34" stroke="#2c8a55" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' + y(1158, yy, s.slice(0, n).join(' '), 'koyu', 'style="font:600 33px Literata,serif"') + y(1158, yy + 44, s.slice(n).join(' '), 'koyu', 'style="font:600 33px Literata,serif"'));
            }) +
            e('7', '<g transform="translate(250 480)"><path d="M-120 -250H120M-120 250H120" stroke="#c9a14f" stroke-width="26" stroke-linecap="round"/><path d="M-90 -236C-90 -90 -14 -60 -14 0C-14 60 -90 90 -90 236H90C90 90 14 60 14 0C14 -60 90 -90 90 -236Z" fill="#9fd4dc" fill-opacity=".16" stroke="#cfe6ea" stroke-width="7"/><path d="M-68 -120C-50 -70 -10 -50 -8 0H8C10 -50 50 -70 68 -120Z" fill="#ffc857"/><path d="M0 0V214" stroke="#ffc857" stroke-width="6" stroke-dasharray="14 10" style="animation:kum .6s linear infinite"/><path d="M-84 230C-76 180 -30 150 0 130C30 150 76 180 84 230Z" fill="#ffc857"/></g>') +
            e('8', y(960, 190, AR[0], 'ar', 'style="font-size:78px"') + y(960, 282, t('Zamana yemin olsun ki', 'Bij de tijd!'), 'yazi mer')) +
            e('9', y(960, 396, AR[1], 'ar', 'style="font-size:78px"') + y(960, 492, t('insan gerçekten ziyandadır.', 'De mens lijdt werkelijk verlies.'), 'yazi mer')) +
            e('10', y(960, 598, AR[2], 'ar', 'style="font-size:66px"') + y(960, 698, AR[3], 'ar', 'style="font-size:66px"') + t(
              y(960, 794, 'Ancak iman edenler, güzel işler yapanlar,', 'kucuk mer') + y(960, 840, 'birbirlerine hakkı ve sabrı tavsiye edenler başka.', 'kucuk mer'),
              y(960, 794, 'Behalve zij die geloven, goede daden doen, en', 'kucuk mer') + y(960, 840, 'elkaar aansporen tot de waarheid en tot geduld.', 'kucuk mer'))) +
            e('0-6', bas(t('İkinci ekran', 'Het tweede scherm'))) + e('7', bas(t('Asr sûresi', 'Soera al-Asr')));
        },
        adimda: function (a, g) { g.querySelectorAll('.kotu').forEach(function (p) { p.setAttribute('stroke', a >= 5 ? '#d99a1c' : '#7d868a'); }); } },

      // 8. Görev: 0 on dakika, 1 soru kutusu, 2 iki yolcu, 3 kapanış
      { ad: ['Görev ve soru kutusu', 'De opdracht en de vragendoos'], adim: 3, su: function (a) { return a === 3; },
        ciz: function (t) {
          var IS = [
            ['<path d="M-46 -20H34V20a40 40 0 0 1 -80 0Z" fill="none"/><path d="M34 -10h16a16 16 0 0 1 0 34h-18M-24 -40q-8 -14 0 -28M8 -40q-8 -14 0 -28" fill="none"/>', t('Annenle çay', 'Thee met je moeder')],
            ['<rect x="-38" y="-56" width="76" height="112" rx="4" fill="none"/><path d="M-20 38V-6a20 22 0 0 1 40 0V38M-38 56v14M-19 56v14M0 56v14M19 56v14M38 56v14" fill="none"/>', t('Bir namaz', 'Een gebed')],
            ['<path d="M0 -34C-20 -48 -44 -48 -60 -42V42C-44 36 -20 36 0 50C20 36 44 36 60 42V-42C44 -48 20 -48 0 -34ZM0 -34V50" fill="none"/>', t('Bir sayfa Kur’ân', 'Een bladzijde Koran')],
            ['<path d="M-52 -34C-52 -50 -30 -58 -22 -46L-12 -26C-8 -16 -24 -8 -22 0C-16 18 0 32 16 38C26 40 32 22 42 26L62 38C70 46 60 64 46 64C0 64 -52 14 -52 -34Z" fill="none"/>', t('Bir arkadaşı ara', 'Een vriend bellen')]
          ];
          function adam(x, r, kol) { return '<g transform="translate(' + x + ' 742)"><circle cy="-128" r="24" fill="' + r + '"/><path d="M-30 -92Q0 -108 30 -92L34 -30H20L16 40H-16L-20 -30H-34Z" fill="' + r + '"/><path d="M-28 -80L-44 -34' + (kol ? 'M26 -82L84 -104' : 'M28 -80L44 -34') + '" stroke="' + r + '" stroke-width="16" stroke-linecap="round"/></g>'; }
          return zemin('#0e222d').replace('/>', ' class="gz"/>') +
            e('0-0', '<circle cx="430" cy="500" r="270" fill="none" stroke="#27485a" stroke-width="34"/><circle class="ciz" pathLength="1" style="--g:.4s;transition-duration:3.500s" cx="430" cy="500" r="270" fill="none" stroke="#ffc857" stroke-width="34" stroke-linecap="round" transform="rotate(-90 430 500)"/>' + y(430, 536, '10', 'buyuk mer', 'style="font-size:230px"') + y(430, 622, t('dakika, her gün', 'minuten per dag'), 'yazi mer')) +
            cok(4, function (k) { var yy = 270 + k * 158; return e('0-0', '<g transform="translate(900 ' + yy + ')" stroke="#ffc857" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">' + IS[k][0] + '</g>' + y(1010, yy + 16, IS[k][1], 'orta', 'style="font-size:52px"'), 'alttan', .8 + k * .45); }) +
            e('1-1', '<path d="M520 480H1080V800H520Z" fill="#8a5a34"/><path d="M520 480L580 410H1140L1080 480Z" fill="#a87546"/><path d="M1080 480L1140 410V730L1080 800Z" fill="#6b4326"/><path d="M730 456L752 432H930L908 456Z" fill="#1a0f08"/>' + y(800, 680, '?', 'buyuk mer', 'style="font-size:190px;fill:#ffc857"')) +
            cok(3, function (k) { return e('1-1', '<g class="suzul" style="animation-delay:-' + k * 1.6 + 's"><g transform="translate(' + [640, 838, 1030][k] + ' ' + [270, 330, 250][k] + ') rotate(' + [-14, 5, 16][k] + ')"><rect x="-74" y="-52" width="148" height="104" rx="6" fill="#f6eedd"/>' + y(0, 24, '?', 'orta koyu mer') + '</g></g>', 'alttan', .4 + k * .4); }) +
            e('1-1', y(80, 190, t('İsim yazmadan', 'Zonder naam'), 'yazi altin')) +
            e('2-2', '<defs><linearGradient id="mz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3c7fa8"/><stop offset="1" stop-color="#ffe0a6"/></linearGradient></defs>' + zemin('#3c7fa8') + '<rect x="-1200" y="0" width="4000" height="900" fill="url(#mz)"/><circle cx="1180" cy="330" r="72" fill="#fff3c9"/><path d="M-1200 620L120 380L330 540L620 300L900 560L1180 400L1500 560L2800 460V1800H-1200Z" fill="#5b8f8f"/><path d="M-1200 700Q300 560 800 660T2800 640V1800H-1200Z" fill="#4b9a68"/><path d="M-1200 780Q500 690 1000 760T2800 740V1800H-1200Z" fill="#2f7a50"/><path d="M930 660Q780 700 860 750T760 900V1700H980V900Q1000 800 950 750T990 660Z" fill="#9fe0ea"/>' +
              '<g transform="translate(1260 600)"><path d="M-90 40V-60H90V40Z" fill="#fdf8ec"/><path d="M-104 -60Q0 -190 104 -60Z" fill="#e0a83a"/><path d="M-20 40V-6a20 20 0 0 1 40 0V40Z" fill="#8a5a34"/></g>' +
              cok(11, function (k) { var x = 60 + rast(k + 70) * 1480; return Math.abs(x - 880) < 130 || (x > 360 && x < 700) ? '' : '<circle cx="' + x + '" cy="' + (800 + rast(k + 30) * 80) + '" r="11" fill="' + ['#ff7a59', '#ffd98a', '#fff'][k % 3] + '"/>'; }) +
              adam(450, '#5b2a1a', false) + adam(590, '#12303b', true) + y(800, 236, t('Buranın sahibi kim?', 'Van wie is dit land?'), 'buyuk mer', 'style="font-size:92px"')) +
            e('3', kapak(t, t('Haftaya görüşürüz', 'Tot volgende week'))) +
            e('0-2', bas(t('Görev', 'De opdracht')).replace('</text>', '</text>'));
        },
        adimda: function (a, g, h) { g.querySelector('.gz').style.cssText = 'transition:opacity 1.2s;opacity:' + (a === 3 ? 0 : 1); if (a === 3 && !h) setTimeout(function () { P.su.damla(800, 640); }, 900); } }
    ]
  });
})();
