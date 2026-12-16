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
    nl: { tanit: 'Schrijver van de Risale-i Nur, die de geloofswaarheden van de Koran uitlegt aan de mens van deze tijd. Hij spreekt verstand en hart tegelijk aan en werkt met vergelijkingen en verhalen.' },
    eserler: [
      { id: 'sozler', ad: 'Sözler', kitap: 'Sözler', tanit: 'İman hakikatlerini temsil ve hikâyelerle anlatan risaleler.', nl: { ad: 'Sözler (De Woorden)', tanit: 'Verhandelingen die de geloofswaarheden uitleggen met vergelijkingen en verhalen.' } },
      { id: 'mektubat', ad: 'Mektûbât', kitap: 'Mektûbât', tanit: 'Talebelerinin sorularına cevap olarak yazılmış mektuplar.', nl: { ad: 'Mektûbât (De Brieven)', tanit: 'Brieven, geschreven als antwoord op de vragen van zijn leerlingen.' } }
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
    nl: { lakap: 'Hujjat al-Islam', tanit: 'De grote geleerde met de bijnaam “het bewijs van de islam”. In de Ihya Ulum ad-Din beschrijft hij de religie als geleefde wijsheid: van aanbidding tot karakter, van de ziekten van het hart tot hun medicijn.' },
    eserler: [
      { id: 'dilin-afetleri', ad: 'Dilin Âfetleri', alt: 'İhyâü Ulûmi’d-Dîn’den', grup: 'Gazâlî – Dilin Âfetleri', tanit: 'Boş sözden gıybete, dilin yirmi tehlikesi. Arapça aslından kendi çevirimiz.', nl: { ad: 'De kwalen van de tong', alt: 'Uit de Ihya Ulum ad-Din', tanit: 'Van nutteloze praat tot roddel: twintig gevaren van de tong. Onze eigen vertaling uit het Arabisch.' } }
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
    nl: { lakap: 'Ghawth al-A’zam', tanit: 'Een groot rechtsgeleerde en geestelijk leraar die jarenlang in Bagdad preekte en les gaf. Zijn toespraken spreken rechtstreeks tot het hart: hij begint met “Mijn zoon!” en spreekt over geduld, godsvertrouwen en oprechtheid.' },
    eserler: [
      { id: 'fethur-rabbani', ad: 'Fethu’r-Rabbânî', alt: 'Bağdat sohbetleri', grup: 'Geylânî – Fethu’r-Rabbânî', tanit: 'Şeyh’in Bağdat’ta yaptığı 62 sohbet. Arapça aslından kendi çevirimiz.', nl: { alt: 'Toespraken in Bagdad', tanit: 'De 62 toespraken van de sjeik in Bagdad. Onze eigen vertaling uit het Arabisch.' } }
    ]
  }
];
