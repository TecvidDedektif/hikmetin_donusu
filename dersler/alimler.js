/* ============================================================
   ÂLİMLER VE ESERLERİ (ana sayfadaki raflar)

   Her ders, ders dosyasındaki  grup  ya da  kitap  alanına göre bir esere bağlanır:
   - Eserde "grup" yazıyorsa, o gruptaki dersler o esere gider.
   - Yoksa "kitap" alanı aynı olan dersler gider.
   Yeni âlim eklemek için listeye bir öğe daha yaz; renk, kartın rengidir.
   ============================================================ */

RISALE.alimler = [
  {
    id: 'bediuzzaman',
    ad: 'Bediüzzaman Said Nursî',
    ar: 'بَدِيعُ الزَّمَانِ',
    lakap: 'Risale-i Nur',
    omur: '1877 – 1960',
    renk: '#1f4a40',
    tanit: 'Kur’ân’ın iman hakikatlerini bu asrın insanına anlatan Risale-i Nur Külliyatı’nın müellifi. Eserlerinde imanı akla ve kalbe birlikte hitap ederek, temsillerle anlatır.',
    eserler: [
      { id: 'sozler', ad: 'Sözler', kitap: 'Sözler', tanit: 'İman hakikatlerini temsil ve hikâyelerle anlatan risaleler.' },
      { id: 'mektubat', ad: 'Mektûbât', kitap: 'Mektûbât', tanit: 'Talebelerinin sorularına cevap olarak yazılmış mektuplar.' }
    ]
  },
  {
    id: 'gazali',
    ad: 'İmam Gazâlî',
    ar: 'الإِمَامُ الْغَزَالِيُّ',
    lakap: 'Hüccetü’l-İslâm',
    omur: '1058 – 1111',
    renk: '#6a2f3b',
    tanit: '“İslâm’ın delili” lakabıyla bilinen büyük âlim. İhyâü Ulûmi’d-Dîn’de ibadetten ahlâka, kalbin hastalıklarından ilaçlarına kadar dini yaşanan bir hikmet olarak anlatır.',
    eserler: [
      { id: 'dilin-afetleri', ad: 'Dilin Âfetleri', alt: 'İhyâü Ulûmi’d-Dîn’den', grup: 'Gazâlî – Dilin Âfetleri', tanit: 'Boş sözden gıybete, dilin yirmi tehlikesi. Arapça aslından kendi çevirimiz.' }
    ]
  },
  {
    id: 'geylani',
    ad: 'Abdülkâdir Geylânî',
    ar: 'عَبْدُ الْقَادِرِ الْجِيلَانِيُّ',
    lakap: 'Gavs-ı Âzam',
    omur: '1078 – 1166',
    renk: '#2b3d63',
    tanit: 'Bağdat’ta yıllarca vaaz ve ders veren büyük fakih ve mürşid. Sohbetleri doğrudan kalbe konuşur: “Ey oğul!” diye başlar; sabrı, tevekkülü ve ihlâsı anlatır.',
    eserler: [
      { id: 'fethur-rabbani', ad: 'Fethu’r-Rabbânî', alt: 'Bağdat sohbetleri', grup: 'Geylânî – Fethu’r-Rabbânî', tanit: 'Şeyh’in Bağdat’ta yaptığı 62 sohbet. Arapça aslından kendi çevirimiz.' }
    ]
  }
];
