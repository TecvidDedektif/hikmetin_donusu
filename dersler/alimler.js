/* ============================================================
   ÂLİMLER VE ESERLERİ (ana sayfadaki raflar)

   Her ders, ders dosyasındaki  grup  ya da  kitap  alanına göre bir esere bağlanır:
   - Eserde "grup" yazıyorsa, o gruptaki dersler o esere gider.
   - Yoksa "kitap" alanı aynı olan dersler gider.
   Yeni âlim eklemek için listeye bir öğe daha yaz; renk, kartın rengidir.
   kisimlar: eser sayfasında dersleri kitabın kendi sırasıyla, başlık başlık gösterir
   (ör. Birinci Mektup, Yirmi Altıncı Mektup). Yeni bir ders eklenince id’sini doğru kısma yaz;
   hiçbir kısma yazılmayan ders sayfanın sonunda “Diğer dersler” altında çıkar, kaybolmaz.
   ============================================================ */

RISALE.alimler = [
  {
    id: 'peygamberimiz',
    ad: 'Peygamber Efendimiz',
    ar: 'مُحَمَّدٌ رَسُولُ اللّٰهِ',
    lakap: 'Âlemlere Rahmet',
    omur: '571 – 632',
    renk: '#7a5418',
    tanit: 'Allah’ın son peygamberi Hz. Muhammed (s.a.v.). Mekke’deki doğumundan Medine’deki vefatına kadar hayatını, sahih hadis ve ilk siyer kaynaklarından adım adım okuyoruz.',
    nl: { ad: 'De Profeet', lakap: 'Barmhartigheid voor de werelden', tanit: 'De laatste profeet van Allah, Mohammed (vrede zij met hem). We lezen zijn leven stap voor stap, van zijn geboorte in Mekka tot zijn overlijden in Medina, uit authentieke hadith en de eerste biografieën.' },
    eserler: [
      { id: 'efendimizin-hayati', ad: 'Efendimiz’in Hayatı', alt: 'Siyer', grup: 'Siyer – Efendimiz’in Hayatı', tanit: 'Sohbette okuduğumuz sırayla, Kur’ân, sahih hadis ve İbn Hişâm’dan kendi anlatımımız.', nl: { ad: 'Het leven van de Profeet', alt: 'Sira', tanit: 'In de volgorde van onze bijeenkomsten: onze eigen vertelling uit de Koran, authentieke hadith en Ibn Hisham.' } }
    ]
  },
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
      { id: 'sozler', ad: 'Sözler', kitap: 'Sözler', tanit: 'İman hakikatlerini temsil ve hikâyelerle anlatan risaleler.', nl: { ad: 'Sözler (De Woorden)', tanit: 'Verhandelingen die de geloofswaarheden uitleggen met vergelijkingen en verhalen.' },
        kisimlar: [
          { ad: 'Onuncu Söz · Haşir Risalesi', nl: { ad: 'Het Tiende Woord · De Wederopstanding' }, dersler: ['onuncu-soz-1'] }
        ] },
      { id: 'mektubat', ad: 'Mektûbât', kitap: 'Mektûbât', tanit: 'Talebelerinin sorularına cevap olarak yazılmış mektuplar.', nl: { ad: 'Mektûbât (De Brieven)', tanit: 'Brieven, geschreven als antwoord op de vragen van zijn leerlingen.' },
        kisimlar: [
          { ad: 'Birinci Mektup', nl: { ad: 'De Eerste Brief' }, dersler: ['birinci-mektup-1', 'birinci-mektup-2'] },
          { ad: 'Yirmi Altıncı Mektup · Üçüncü Mebhas', nl: { ad: 'De Zesentwintigste Brief · Derde Onderwerp' }, dersler: ['yirmi-altinci-mektup-3-5', 'yirmi-altinci-mektup-3-6', 'yirmi-altinci-mektup-3-7'] },
          { ad: 'Yirmi Altıncı Mektup · Dördüncü Mebhas', nl: { ad: 'De Zesentwintigste Brief · Vierde Onderwerp' }, dersler: ['yirmi-altinci-mektup-4-1', 'yirmi-altinci-mektup-4-2', 'yirmi-altinci-mektup-4-3'] },
          { ad: 'Yirmi Sekizinci Mektup · Şükür Risalesi', nl: { ad: 'De Achtentwintigste Brief · Over dankbaarheid' }, dersler: ['yirmi-sekizinci-mektup-5'] }
        ] },
      { id: 'lemalar', ad: 'Lem’alar', kitap: 'Lem’alar', tanit: 'Sabır, ihlâs, iktisat ve hastalık gibi hayatın içinden konular: kalbe şifa olan parıltılar.', nl: { ad: 'Lem’alar (De Flitsen)', tanit: 'Onderwerpen uit het leven zelf, zoals geduld, oprechtheid, matigheid en ziekte: flitsen die het hart genezen.' },
        kisimlar: [
          { ad: 'Birinci Lem’a', nl: { ad: 'De Eerste Flits' }, dersler: ['birinci-lema'] },
          { ad: 'İkinci Lem’a', nl: { ad: 'De Tweede Flits' }, dersler: ['ikinci-lema-1', 'ikinci-lema-2', 'ikinci-lema-3'] }
        ] },
      { id: 'asa-yi-musa', ad: 'Asâ-yı Mûsâ', kitap: 'Asâ-yı Mûsâ', tanit: 'Okullular ve öğretmenler için derlenen kitap: Birinci kısmı Denizli hapsinin meyvesi Meyve Risalesi, ikinci kısmı imanın kesin delilleri Hüccetullâhi’l-Bâliğa.', nl: { ad: 'Asâ-yı Mûsâ (De Staf van Mozes)', tanit: 'Een bundel voor scholieren en leraren: het eerste deel is de Verhandeling over de Vrucht uit de gevangenis van Denizli, het tweede deel de sluitende bewijzen van het geloof.' },
        kisimlar: [
          { ad: 'Mukaddemât', nl: { ad: 'Inleidingen' }, dersler: ['asa-yi-musa-1'] },
          { ad: 'Birinci Kısım · Meyve Risalesi', nl: { ad: 'Eerste deel · De Verhandeling over de Vrucht' }, dersler: ['asa-yi-musa-2', 'asa-yi-musa-3', 'asa-yi-musa-5'] }
        ] }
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
      { id: 'dilin-afetleri', ad: 'Dilin Âfetleri', alt: 'İhyâü Ulûmi’d-Dîn’den', grup: 'Gazâlî – Dilin Âfetleri', tanit: 'Boş sözden gıybete, dilin yirmi tehlikesi. Arapça aslından kendi çevirimiz.', nl: { ad: 'De kwalen van de tong', alt: 'Uit de Ihya Ulum ad-Din', tanit: 'Van nutteloze praat tot roddel: twintig gevaren van de tong. Onze eigen vertaling uit het Arabisch.' } },
      { id: 'ofke-kin-haset', ad: 'Öfke, Kin ve Haset', alt: 'İhyâü Ulûmi’d-Dîn’den', grup: 'Gazâlî – Öfke, Kin ve Haset', tanit: 'Kalbin üç hastalığı: öfkenin hakikati, kinin kökü ve hasedin ilacı. Arapça aslından kendi çevirimiz.', nl: { ad: 'Woede, wrok en afgunst', alt: 'Uit de Ihya Ulum ad-Din', tanit: 'Drie ziekten van het hart: de werkelijkheid van woede, de wortel van wrok en het medicijn tegen afgunst. Onze eigen vertaling uit het Arabisch.' } }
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
  },
  {
    id: 'sohbet-odasi',
    ad: 'Mecit Kardeşin Sohbet Odası',
    ar: 'مَجْلِسُ الصُّحْبَةِ',
    lakap: 'Gençlerle sohbetler',
    omur: '',
    renk: '#6b4a2b',
    eserBaslik: 'Sohbetler',
    tanit: 'Ailemizin gençleriyle hafta sonu sohbetleri: Risale-i Nur’dan bir konu, bir saatlik sohbet, telefondan okula hayatın içinden örnekler. Kodla açılır.',
    nl: { ad: 'De gesprekskamer van broeder Mecit', lakap: 'Gesprekken met jongeren', tanit: 'Weekendgesprekken met de jongeren uit onze familie: een onderwerp uit de Risale-i Nur, een gesprek van een uur, voorbeelden uit het leven, van de telefoon tot school. Opent met een code.' },
    eserler: [
      { id: 'gencler-ozel', ad: 'Gençler İçin Özel Sohbet', alt: 'Türkçe ve Hollandaca', grup: 'Gençler İçin Özel Sohbet', tanit: 'Düz sohbet: hayatın içinden misaller, ne zaman ne yapılacağı yanında yazılı. Her biri yaklaşık 45 dakika.', nl: { ad: 'Speciaal voor jongeren', alt: 'Turks en Nederlands', tanit: 'Gewoon een gesprek, met voorbeelden uit het leven en aanwijzingen voor wie het leidt. Elk ongeveer 45 minuten.' } },
      { id: 'gencler-hasir', ad: 'Gençlerle Haşir', alt: 'Onuncu Söz’den', grup: 'Gençlerle Haşir', tanit: 'Haşir Risalesi’ni gençlerle, günlük hayattan örneklerle konuşuyoruz: her biri bir saatlik sohbet.', nl: { ad: 'De Wederopstanding met jongeren', alt: 'Uit het Tiende Woord', tanit: 'We bespreken de Verhandeling over de Wederopstanding met jongeren, met voorbeelden uit het dagelijks leven: elk een gesprek van een uur.' } },
      { id: 'gencler-asa', ad: 'Gençlerle Asâ-yı Mûsâ', alt: 'Meyve Risalesi’nden', grup: 'Gençlerle Asâ-yı Mûsâ', tanit: 'Meyve Risalesi’ni gençlerle, telefondan okula hayatın içinden örneklerle konuşuyoruz: her biri bir saatlik sohbet.', nl: { ad: 'De Staf van Mozes met jongeren', alt: 'Uit de Verhandeling over de Vrucht', tanit: 'We bespreken de Verhandeling over de Vrucht met jongeren, met voorbeelden uit het leven, van de telefoon tot school: elk een gesprek van een uur.' } }
    ]
  }
];
