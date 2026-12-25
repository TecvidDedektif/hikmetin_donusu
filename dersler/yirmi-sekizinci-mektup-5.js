/* ============================================================
   DERS: Yirmi Sekizinci Mektup, Beşinci Risale (Şükür Risalesi)

   Yazım kuralı:
     metin     : Risale'nin kendi metni. Zor kelimenin anlamını hemen
                 arkasına (( )) içinde yaz. Örnek:  merâtib‑i hayat ((hayatın mertebeleri))
     aciklama  : sade açıklama (her paragraf ayrı bir satır)
     ornek     : günlük hayattan örnek (her paragraf ayrı bir satır)
   Daha önce bir derste anlamı yazılmış kelimede (()) yazman yeter,
   anlam lügatten kendiliğinden gelir. Örnek:  tenvir (())
   Anlamı sayfada göstermek ve sesli okumak istemezsen başına ~ koy: ((~sınırlı)).
   Lügatte ve kelime kartlarında yine çıkar.
   Sayfa numarası (eRisale'deki gibi): kitapta yeni sayfa hangi bölümle başlıyorsa
   o bölüme  sayfa: 26,  yaz. Numara bölümün üstünde kesik çizgiyle görünür.
   Bir bölümde olmayan kısmı yazmayabilirsin.
   ============================================================ */

RISALE.dersEkle({
  id: 'yirmi-sekizinci-mektup-5',    // dosya adıyla aynı olmalı
  kitap: 'Mektûbât',
  // Kilit: kodu bilen açar. Herkese açmak için bu satırı sil. Yeni kod için: node araclar/kilit_kodu.js 1234 yirmi-sekizinci-mektup-5
  kilit: { kod: 'bq8p2lyj8k', not: 'Mecit kardeş bu ders üzerinde çalışıyor. Çay gibi demleniyor; kıvamına gelince açılacak inşallah.' },
  baslik: 'Yirmi Sekizinci Mektup: Şükür Risalesi',
  ozet: 'Allah’ın kullarından istediği en mühim iş neden şükürdür? Daire daire kurulan kâinat, dildeki teraziler, karınca ile arı, elmas ile kömür.',

  // Sohbet planı: ders sayfasının başında görünür. Sohbette telefondan tek bakış için.
  plan: {
    acilis: 'Bugün en son neye “Elhamdülillah” dediniz?',
    noktalar: [
      { mesaj: 'Allah’ın kullarından istediği en mühim iş şükürdür; şükürsüzlük nimeti yok saymaktır.', hikaye: 'Kapıya ekmek bırakan komşuya “o zaten kendiliğinden gelirdi” demek.', bolum: 1 },
      { mesaj: 'Kâinat daire daire kurulmuş: merkezde hayat, onun ortasında insan, onun ortasında rızık; rızık da şükürle ayakta.', hikaye: 'Eve yeni doğan bebek: bütün ev ona göre döner.', bolum: 3 },
      { mesaj: 'Aynı nimet şükürle elmas olur, şükürsüz kömür.', hikaye: 'Telefona bakarak yenen yemek ile “Elhamdülillah” diyerek yenen yemek.', bolum: 14 },
    ],
    kapanis: 'Bu hafta her yemeğin ilk lokmasında bir an durun: tadına bakın, “Elhamdülillah” deyin.',
  },

  // Pekiştirme: bütün derse ait etkinlikler. Bölümlerin kendi etkinlikleri bölümlerin içinde.
  pekistir: {
    esles: { baslik: 'Günlük örneği anlattığı fikirle eşleştir', ciftler: [
      ['Kapıya bırakılan ekmek', 'Şükürsüzlük nimeti yok saymaktır'],
      ['Yeni doğan bebek', 'Kâinatın merkezinde hayat var'],
      ['Annenin tadına baktığı tencere', 'Dil, rahmet mutfaklarının müfettişi'],
      ['Yeni model telefon', 'Kanaat şükrün ölçüsü'],
      ['Kuryenin getirdiği paket', '“Elhamdülillah”ta tevhid var'],
      ['Elmas ile kömür', 'Şükür nimetin özünü değiştirir'],
    ] },
    zincir: { baslik: 'Dersin akışını sırala: önce hangisi gelir?', adimlar: [
      'Kur’an tekrar tekrar şükre çağırır',
      'Kâinat da yaratılışın meyvesinin şükür olduğunu gösterir',
      'Daire daire: hayat, insan, rızık',
      'Rızık şükürle ayakta durur',
      'Dil ya rahmet mutfağının müfettişi olur ya mide kapısının bekçisi',
      'Şükrün ölçüsü kanaat; karınca ile arı',
      'Bir “Elhamdülillah” bir iman beyanıdır',
      'Şükürle nimet elmas, şükürsüz kömür olur',
      'Kulluk yolunun dört esası: en büyüğü şükür',
    ] },
  },

  // Arapça ibarelerin Latin harfli okunuşu: Arapçanın altında görünür (seste ve takipte atlanır).
  // Anahtar, metindeki Arapçayla harfi harfine aynı olmalı.
  okunus: {
    "بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّح۪يمِ": "Bismillâhirrahmânirrahîm.",
    "وَاِنْ مِنْ شَيْءٍ اِلَّا يُسَبِّحُ بِحَمْدِهِ": "Ve in min şey’in illâ yüsebbihu bi-hamdih.",
    "اَفَلَا يَشْكُرُونَ اَفَلَا يَشْكُرُونَ": "Efelâ yeşkürûn, efelâ yeşkürûn.",
    "وَسَنَجْزِي الشَّاكِر۪ينَ": "Ve se-neczi’ş-şâkirîn.",
    "لَئِنْ شَكَرْتُمْ لَاَز۪يدَنَّكُمْ": "Lein şekertüm le-ezîdenneküm.",
    "بَلِ اللّٰهَ فَاعْبُدْ وَكُنْ مِنَ الشَّاكِر۪ينَ": "Belillâhe fa’büd ve kün mine’ş-şâkirîn.",
    "فَبِاَىِّ اٰلَٓاءِ رَبِّكُمَا تُكَذِّبَانِ": "Fe-bi-eyyi âlâi rabbikümâ tükezzibân.",
    "اَللّٰهُمَّ اجْعَلْنَا مِنَ الشَّاكِر۪ينَ بِرَحْمَتِكَ يَا اَرْحَمَ الرَّاحِم۪ينَ": "Allâhümme’c’alnâ mine’ş-şâkirîn, bi-rahmetike yâ erhame’r-râhimîn.",
    "سُبْحَانَكَ لَا عِلْمَ لَنَٓا اِلَّا مَا عَلَّمْتَنَٓا اِنَّكَ اَنْتَ الْعَل۪يمُ الْحَك۪يمُ": "Sübhâneke lâ ilme lenâ illâ mâ allemtenâ, inneke ente’l-alîmü’l-hakîm.",
    "اَللّٰهُمَّ صَلِّ وَسَلِّمْ عَلٰى سَيِّدِنَا مُحَمَّدٍ سَيِّدِ الشَّاكِر۪ينَ وَالْحَامِد۪ينَ وَعَلٰى اٰلِهِ وَصَحْبِهِ اَجْمَع۪ينَ اٰم۪ينَ": "Allâhümme salli ve sellim alâ seyyidinâ Muhammedin seyyidi’ş-şâkirîne ve’l-hâmidîn, ve alâ âlihî ve sahbihî ecmaîn. Âmîn.",
    "وَاٰخِرُ دَعْوٰيهُمْ اَنِ الْحَمْدُ لِلّٰهِ رَبِّ الْعَالَم۪ينَ": "Ve âhiru da’vâhüm eni’l-hamdü lillâhi rabbi’l-âlemîn."
  },

  bolumler: [
    {
      baslik: 'Başlık',
      mecitNotu: [
        "Kardeşlerim, Üstad bu risaleye bir âyetle başlıyor: “Hiçbir şey yoktur ki O’nu hamd ile tesbih etmesin.” Dikkat edin, âyet sadece “tesbih eder” deyip bırakmıyor, “hamd ile” diyor. Yani kâinattaki her şey hem “Allah’ım, Sen her kusurdan uzaksın” diyor, hem de “Hamd Sana” diyor. Şükür Risalesi’nin bütün dersi bu âyetin içinde saklı: Her şey hamd ediyor; acaba bir tek biz mi susuyoruz?",
        "Şükür kelimesine bir bakalım. Arapçada az yemle çabuk semiren hayvana “şekûr” denir. Az verilene karşı çok karşılık vermek demektir. Allah’ın isimlerinden biri de eş-Şekûr’dur: Kulun küçük amelini büyük mükâfatla karşılayan. Biz şükrettiğimizde, aslında bu ismin küçük bir gölgesini taşımış oluyoruz.",
        "Sohbete başlarken arkadaşlara şunu sorabiliriz: “Bugün kaç defa Elhamdülillah dedik? Kaçını gerçekten hissederek dedik?” Herkes içinden cevap versin, sonra risaleye geçelim."
      ],
      metin: [
        'Beşinci Risale Olan Beşinci Mesele',
        'Şükür Risalesi',
        'بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّح۪يمِ ((Rahmân ve Rahîm olan Allah’ın adıyla))',
        'وَاِنْ مِنْ شَيْءٍ اِلَّا يُسَبِّحُ بِحَمْدِهِ ((“Hiçbir şey yoktur ki O’nu hamd ile tesbih etmesin.” İsrâ 44))',
      ],
      aciklama: [
        'Yirmi Sekizinci Mektup’un beşinci risalesi; konusu tek kelime: şükür. Baştaki âyet, her şeyin kendi diliyle Allah’a hamd ettiğini söylüyor. Risale boyunca bunun nasıl olduğunu, ekmekten elmaya, karıncadan arıya kadar göreceğiz.',
      ],
    },
    {
      baslik: 'En mühim iş: şükür',
      mecitNotu: [
        "Kardeşlerim, bir öğretmen bir soruyu derste bir kere sorarsa pek önemsemeyiz. Ama aynı soruyu her derste tekrar ediyorsa, bilin ki sınavda o soru çıkacak. Kur’an şükrü işte böyle tekrar ediyor. Rahmân Sûresi’nde her nimet sayıldıktan sonra aynı soru geliyor: Kur’an’ı öğretmesi, insana konuşmayı öğretmesi, güneş, ay, yıldızlar, denizler, inciler, mercanlar… Ve her birinin arkasından: “Rabbinizin hangi nimetlerini yalanlayabilirsiniz?”",
        "Üstad’ın burada “tekzip”, yani yalanlama kelimesini seçmesi çok manidar. Neden “unutmak” değil de “yalanlamak”? Çünkü her nimet bir mesajdır: “Seni düşünüyorum, seni seviyorum” der. Şükretmeyen insan, bu mesajı okumamış, hatta “böyle bir mesaj yok” demiş olur. Hediye paketini açıp içindeki kartı okumadan çöpe atmak gibi.",
        "Peygamber Efendimiz geceleri ayakları şişinceye kadar namaz kılardı. Hz. Âişe validemiz, “Ya Resûlallah, Allah senin geçmiş ve gelecek bütün günahlarını bağışlamışken neden bu kadar yoruyorsun kendini?” diye sorunca şöyle buyurdu: “Şükreden bir kul olmayayım mı?” (Kaynak: Buhârî, Teheccüd; Müslim, Sıfatü’l-Kıyâme) Bakın, Efendimiz ibadeti bir borç ödemek gibi değil, bir teşekkür gibi görüyordu.",
        "Kur’an, Hz. Nûh’u da şöyle anar: “O çok şükreden bir kuldu.” (İsrâ 3) Peygamberlerin övüldüğü sıfatlardan biri şükürdür."
      ],
      sekil: {"anlatim": "Şekle bakalım. Komşu her sabah kapımıza sıcak bir ekmek bırakıyor. Sonra yol ikiye ayrılıyor. Biri omuz silkip, bilmem, hep oluyor işte der; bu, vereni yok saymaktır. Öbürü, sağ ol, sen verdin der; bu da şükürdür. Kur’an’ın, nimetleri yalanlıyorsunuz demesi işte bu yüzdendir.", "tur": "yol", "baslik": "Kapıdaki ekmek", "adimlar": [{"ad": "Kapıda sıcak ekmek", "simge": "ekmek"}], "dallar": [{"simge": "soru", "ad": "“Bilmem, hep oluyor”", "not": "Vereni yok saymak", "ton": "soluk"}, {"simge": "kalp", "ad": "“Sağ ol, Sen verdin”", "not": "Şükür", "ton": "parlak"}], "alt": "Âyet “unutuyorsunuz” değil, “yalanlıyorsunuz” diyor."},
      metin: [
        'Kur’ân-ı Mu’cizü’l-Beyân ((sözü mucize olan Kur’an)) tekrar ile, اَفَلَا يَشْكُرُونَ اَفَلَا يَشْكُرُونَ ((“Hâlâ şükretmeyecekler mi?” Yâsîn 35, 73)) وَسَنَجْزِي الشَّاكِر۪ينَ ((“Şükredenleri elbette mükâfatlandıracağız.” Âl-i İmrân 145)) لَئِنْ شَكَرْتُمْ لَاَز۪يدَنَّكُمْ ((“Şükrederseniz elbette size nimetimi artırırım.” İbrâhim 7)) بَلِ اللّٰهَ فَاعْبُدْ وَكُنْ مِنَ الشَّاكِر۪ينَ ((“Bilakis yalnız Allah’a ibadet et ve şükredenlerden ol.” Zümer 66)) gibi âyetlerle gösteriyor ki; Hâlık-ı Rahmân’ın ((~rahmeti sonsuz Yaratıcı’nın)) ibâdından ((~kullarından)) istediği en mühim iş, şükürdür. Furkân-ı Hakîm’de ((~hakkı bâtıldan ayıran hikmetli Kur’an’da)) gayet ehemmiyetle ((~önemle)) şükre dâvet eder ve şükür etmemekliği, nîmetleri tekzip ((yalanlama)) ve inkâr sûretinde gösterip, فَبِاَىِّ اٰلَٓاءِ رَبِّكُمَا تُكَذِّبَانِ ((“Rabbinizin hangi nimetlerini yalanlayabilirsiniz?” Rahmân 13)) fermânıyla ((~buyruğuyla)) Sûre-i Rahmân’da şiddetli ve dehşetli bir sûrette otuz bir defa şu âyetle tehdit ediyor. Şükürsüzlüğün, bir tekzip ((~yalanlama)) ve inkâr olduğunu gösteriyor.',
      ],
      aciklama: [
        'Kur’an şükrü defalarca soruyor: “Hâlâ şükretmeyecekler mi?” Bir şey bu kadar tekrar ediliyorsa, Allah’ın kullarından istediği en mühim iş odur.',
        'Rahmân Sûresi’nde otuz bir kere “Rabbinizin hangi nimetlerini yalanlayabilirsiniz?” deniyor. Dikkat: “unutuyorsunuz” değil, “yalanlıyorsunuz”. Şükürsüzlük küçük bir eksiklik değil; nimeti Veren’i yok saymaktır.',
      ],
      ornek: [
        'Komşunuz her sabah kapınıza sıcak bir ekmek bırakıyor. Bir gün biri soruyor: “Bu ekmek nereden geliyor?” Siz de omuz silkiyorsunuz: “Bilmem, hep oluyor işte.” O an sadece teşekkürü unutmuş olmuyorsunuz; o komşuyu, o sabah erkenden kalkışını, fırına gidişini yok saymış oluyorsunuz. Âyetin “yalanlıyorsunuz” demesi bundandır.',
        'Bir de şöyle düşünün: çocuğunuza her gün bir şey alıyorsunuz, o hiç dönüp bakmıyor. Bir gün yanınıza sokulup “sağ ol baba” diyor. O tek söz, aldığınız bütün hediyelerden kıymetli gelir. Allah’ın bizden istediği de bu: nimeti görüp “Sen verdin” demek.',
      ],
      pekistir: {
        mesaj: 'Kur’an tekrar tekrar şükre çağırır: Allah’ın kullarından istediği en mühim iş şükürdür. Şükürsüzlük nimeti yalanlamak, yok saymaktır.',
        anahtar: ['“Hâlâ şükretmeyecekler mi?”', 'en mühim iş', 'otuz bir defa', 'tekzip ve inkâr'],
        kisa: 'Her sabah kapıya bırakılan ekmeğe “kendiliğinden geliyor” demek.',
        bosluk: [
          { cumle: 'Hâlık-ı Rahmân’ın ibâdından istediği en mühim iş, {{şükürdür}}.', yanlis: ['oruçtur', 'sabırdır'] },
        ],
        soru: [
          { s: 'Üstad’a göre şükretmemek nasıl bir şeydir?', sec: ['Küçük bir unutkanlık', 'Nimetleri yalanlamak ve inkâr etmek', 'Sadece bir görgü eksikliği'], dogru: 1, not: 'Rahmân Sûresi’nde otuz bir defa tekrarlanan âyet şükürsüzlüğü yalanlama olarak gösterir.' },
        ],
      },
    },
    {
      baslik: 'İki kitap aynı şeyi söylüyor',
      mecitNotu: [
        "Âlimlerimiz Allah’ın iki kitabından bahseder: Biri indirdiği Kur’an, diğeri yarattığı kâinat. Birini okuyup ötekini okumayan eksik kalır. Kur’an’ın cümlelerine “âyet” denir; kâinattaki eserlere de Kur’an “âyet” der: “Göklerin ve yerin yaratılışında, gece ile gündüzün birbiri ardınca gelişinde akıl sahipleri için âyetler vardır.” (Âl-i İmrân 190) Yani bir yaprak da bir âyettir, bir damla da.",
        "Üstad burada “şecere-i hilkat”, yaratılış ağacı diyor. Bir ağacın kökü, gövdesi, dalları, yaprakları hep meyve için çalışır; bahçıvan da meyveye bakar. Kâinat ağacının meyvesi insandır, insanın meyvesi de şükürdür. Düşünün kardeşlerim: Bir mümin samimiyetle “Elhamdülillah” dediğinde, bütün kâinat ağacının emeğinden çıkan meyveyi toplamış oluyor. Bu küçük bir şey değil.",
        "Arkadaşlara şöyle sorabiliriz: Bir fabrika düşünün; bütün bantlar çalışıyor, elektrik yanıyor, işçiler koşturuyor, ama sonunda hiçbir ürün çıkmıyor. O fabrikaya ne dersiniz? Şükürsüz bir hayat da böyle: Bütün kâinat o insana çalışıyor, ama sonunda ürün yok."
      ],
      sekil: {"anlatim": "Şekle bakalım. Bir bardak suyun yolculuğunu zincir gibi çizdik. Güneş denizi ısıtır. Rüzgâr bulutu dağa taşır. Yağmur toprağa düşer, süzülür. Pınardan fışkırır ve sana ulaşır. Sen içersin, ferahlarsın. Bu uzun zincirin meyvesi tek kelime: Elhamdülillah. Altta yazdığı gibi, her şey bir derece şükre bakıyor.", "tur": "akis", "baslik": "Bir bardak suyun zinciri", "adimlar": [{"ad": "Güneş denizi ısıtır", "simge": "gunes"}, {"ad": "Rüzgâr bulutu dağa taşır", "simge": "ruzgar"}, {"ad": "Yağmur toprağa düşer, süzülür", "simge": "yagmur"}, {"ad": "Pınardan fışkırır, sana ulaşır", "simge": "su"}, {"ad": "İçersin, ferahlarsın", "simge": "bardak"}, {"ad": "Zincirin meyvesi: “Elhamdülillah”", "simge": "kalp"}], "alt": "Her şey bir derece şükre bakıyor."},
      metin: [
        'Evet, Kur’ân-ı Hakîm nasıl ki, şükrü netice-i hilkat ((yaratılışın neticesi, gayesi)) gösteriyor; öyle de, Kur’ân-ı Kebîr ((büyük Kur’an, yani kâinat)) olan şu kâinât dahi gösteriyor ki, netice-i hilkat-i âlemin ((~âlemin yaratılış gayesinin)) en mühimmi, şükürdür.',
        'Çünkü, kâinâta dikkat edilse görünüyor ki, kâinâtın teşkilâtı ((~kuruluşu, düzeni)) şükrü intaç edecek ((netice verecek)) bir sûrette, herbir şey bir derece şükre bakıyor ve ona müteveccih oluyor ((~yöneliyor)). Güyâ ((~sanki)) şu şecere-i hilkatin ((yaratılış ağacının)) en mühim meyvesi, şükürdür. Ve şu kâinât fabrikasının çıkardığı mahsulâtın ((~ürünlerin)) en âlâsı ((~en üstünü)), şükürdür.',
      ],
      aciklama: [
        'Elimizde iki kitap var: biri okuduğumuz Kur’an, öbürü etrafımızdaki kâinat. Üstad kâinata “büyük Kur’an” diyor. Biri sözle, öbürü hâliyle aynı şeyi söylüyor: yaratılışın en kıymetli meyvesi şükürdür.',
        'Kâinattaki her şey, güneş de karınca da yağmur damlası da, bir yönüyle şükre çalışıyor. Ağacın bütün emeği meyve içindir; bu ağacın meyvesi şükür. Fabrikanın bütün bantları en iyi ürün içindir; bu fabrikanın en iyi ürünü de şükür.',
      ],
      ornek: [
        'Elinizdeki bir bardak suyun hikâyesini düşünün. Güneş denizi ısıtır, su buhar olup yükselir. Rüzgâr bulutları dağlara taşır. Yağmur düşer, toprağın ve taşların arasından süzülür, yıllarca yer altında dinlenir. Sonra bir pınardan fışkırır ve yol bulup sizin bardağınıza gelir. Bu koca zincirin ucunda siz varsınız: susadınız, içtiniz, ferahladınız. O ferahlığın ağzınızdan çıkan adı “Elhamdülillah”tır. Zincirin meyvesi işte o.',
        'Bir ceviz ağacına bakın. Kökü toprağın derinliklerinden su çeker, gövdesi yılların yükünü taşır, yaprakları güneşi toplar. Bu emeğin hepsi bir avuç ceviz içindir. Kimse ceviz ağacını “gövdesi için” dikmez. Kâinatın gövdesi de dalları da çok büyük, ama hepsinin ucunda asılı duran meyve şükür.',
      ],
      pekistir: {
        mesaj: 'Kur’an sözle, kâinat hâliyle aynı şeyi söyler: yaratılışın en mühim neticesi şükürdür. Kâinat ağacının meyvesi, kâinat fabrikasının en iyi ürünü şükür.',
        anahtar: ['iki kitap', 'büyük Kur’an: kâinat', 'ağacın meyvesi', 'fabrikanın ürünü'],
        kisa: 'Bir bardak suyun arkasındaki güneş, bulut, yağmur ve pınar.',
        bosluk: [
          { cumle: 'Güyâ şu şecere-i hilkatin en mühim {{meyvesi}}, şükürdür.', yanlis: ['kökü', 'dalı'] },
        ],
        soru: [
          { s: 'Üstad kâinata ne diyor?', sec: ['Büyük bir saray', 'Kur’ân-ı Kebîr, yani büyük Kur’an', 'Geçici bir misafirhane'], dogru: 1, not: 'Kur’an sözle, kâinat hâliyle aynı hakikati gösterir.' },
        ],
      },
    },
    {
      baslik: 'Dairenin merkezinde hayat',
      mecitNotu: [
        "Kardeşlerim, insanlık bugün milyarlarca lira harcayıp Mars’a araçlar gönderiyor. Yüz milyonlarca kilometre yol, binlerce mühendis, yıllarca emek… Ne arıyorlar? Bir damla su, bir hayat izi. Bütün bu emek, “Acaba orada hayat var mı?” sorusu için. Demek ki insan da biliyor: Kâinatta en kıymetli şey hayattır.",
        "Oysa bizim dünyamızda hayat her köşeden fışkırıyor. Bir avuç toprağın içinde milyonlarca canlı yaşıyor. Bir damla göl suyunda gözle görülmeyen bir şehir var. Mars’ta bir damla hayat bulunsa bütün dünya haberini yapar; burada her bahar milyarlarca hayat diriliyor, biz fark etmiyoruz bile.",
        "Ve ince bir nokta: Üstad “intihap ediyor”, yani seçiyor diyor. Seçilmek bir şereftir, ama yanında bir sorumluluk da getirir. Bir takıma seçilen oyuncu, onu seçen hocaya mahcup olmamak için çalışır. Hayat verilmiş olmak, o hayatı Veren’e teşekkürle yaşamayı gerektirir."
      ],
      sekil: {"anlatim": "Şekle bakalım. Ortada hayat var; küçük bir fidan gibi. Etrafında güneş, hava, su ve toprak duruyor. Hepsi hayata bakar, ona hizmet eder, ihtiyacını yetiştirir. Bütün düzen ortadaki misafir için kurulmuş.", "tur": "cevre", "baslik": "Ortadaki misafir: hayat", "merkez": {"ad": "Hayat", "simge": "fidan"}, "cevre": [{"ad": "Güneş", "simge": "gunes"}, {"ad": "Hava", "simge": "ruzgar"}, {"ad": "Su", "simge": "su"}, {"ad": "Toprak", "simge": "toprak"}], "alt": "Hepsi hayata bakar, hizmet eder, ihtiyacını yetiştirir."},
      metin: [
        'Çünkü, hilkat-i âlemde ((~âlemin yaratılışında)) görüyoruz ki; mevcûdât-ı âlem ((~âlemdeki bütün varlıklar)) bir dâire tarzında teşkil edilip içinde nokta-i merkeziye ((~merkez noktası)) olarak hayat halkedilmiş ((~yaratılmış)). Bütün mevcûdât ((~varlıklar)) hayata bakar, hayata hizmet eder, hayatın levâzımatını ((~gereklerini, ihtiyaçlarını)) yetiştirir. Demek kâinâtı halkeden ((~yaratan)) Zât, ondan, o hayatı intihap ediyor ((seçiyor)).',
      ],
      aciklama: [
        'Üstad kâinatı bir daireye benzetiyor; dairenin tam ortasında hayat var. Güneş, hava, su, toprak; hepsi hayata bakar, ona hizmet eder, ihtiyacını yetiştirir. Bir şeyin etrafında bütün düzen kurulmuşsa, o şey seçilmiştir: Yaratıcı, yarattıkları içinden hayatı seçmiş.',
      ],
      ornek: [
        'Bir eve yeni bir bebek geldiğini düşünün. Birden bütün ev ona göre dönmeye başlar: uyku saatleri, yemek saatleri, odanın sıcaklığı, hatta evdeki ses. Herkes ona bakar, ona hizmet eder, ihtiyacını yetiştirir. Üstad’ın üç kelimesi tam bu: bakar, hizmet eder, yetiştirir. Ev söylemese de herkes bilir: o bebek evin en kıymetlisidir.',
        'Dünyamıza da böyle bakın. Güneşten uzaklığı tam ayarında: biraz yakın olsa yanardık, biraz uzak olsa donardık. Havası nefes almaya, suyu içmeye, toprağı ekmeye göre. Bu kadar ince ayar, ortadaki misafir içindir: hayat.',
      ],
      pekistir: {
        mesaj: 'Kâinat bir daire gibi kurulmuş, ortasında hayat var. Her şey hayata bakar, hizmet eder, ihtiyacını yetiştirir. Demek Yaratıcı hayatı seçmiş.',
        anahtar: ['daire', 'merkezde hayat', 'bakar, hizmet eder, yetiştirir', 'seçilmiş'],
        kisa: 'Eve gelen bebek: bütün ev ona göre döner.',
        bosluk: [
          { cumle: 'Bütün mevcûdât hayata bakar, hayata {{hizmet}} eder, hayatın levâzımatını yetiştirir.', yanlis: ['zarar', 'yük'] },
        ],
        soru: [
          { s: 'Kâinat dairesinin merkezinde ne var?', sec: ['Güneş', 'Hayat', 'Toprak'], dogru: 1, not: 'Güneş de toprak da hayata hizmet eder; merkezde hayat durur.' },
        ],
      },
    },
    {
      baslik: 'Canlıların ortasında insan',
      mecitNotu: [
        "Kur’an şöyle buyurur: “Görmediniz mi, Allah göklerde ve yerde ne varsa hepsini sizin hizmetinize verdi; açık ve gizli nimetlerini üzerinize bolca serdi.” (Lokmân 20) Üstad’ın “musahhar” dediği bu. İneğin sütü, arının balı, koyunun yünü, ipek böceğinin ipeği… Hepsi bizim için ücretsiz çalışan işçiler gibi.",
        "Fakat dikkat edelim: “Hâkim kılınmak” bize zorbalık izni vermez. Efendimiz, bir kediyi hapsedip aç bırakan bir kadının bu yüzden azaba uğradığını haber vermiştir. (Kaynak: Buhârî, Bed’ü’l-Halk; Müslim, Selâm) Susuzluktan dili dışarı sarkmış bir köpeğe su veren bir adamın da bu yüzden bağışlandığını haber vermiştir. (Kaynak: Buhârî, Müsâkât; Müslim, Selâm) Demek hâkimiyet bir emanettir. Hayvanlara iyi davranmak da şükrün bir parçasıdır.",
        "Sohbette şunu yapabiliriz: “Bu sabahki kahvaltı sofranıza kaç canlı hizmet etti?” diye soralım. Peynir için inek, yumurta için tavuk, bal için binlerce arı, zeytin için ağaç, ekmek için buğday… Saydıkça insan şaşırıyor."
      ],
      sekil: {"anlatim": "Şekle bakalım. Ortada sofraya oturan insan var. Etrafında güneş, buğday, inek, arı, tavuk ve zeytin ağacı duruyor. Güneş buğdayı büyütür, inek otu süte çevirir, arı çiçekten bal toplar, tavuk yumurtlar, zeytin ağacı yıllarca meyve verir. Bütün okların ucu ortadaki insana çıkıyor. Bu kadar ikram edilen misafirin ilk vazifesi de teşekkürdür.", "tur": "cevre", "baslik": "Bir sofranın etrafı", "merkez": {"simge": "insan", "ad": "İnsan"}, "cevre": [{"simge": "gunes", "ad": "Güneş"}, {"simge": "bugday", "ad": "Buğday"}, {"simge": "inek", "ad": "İnek: süt"}, {"simge": "ari", "ad": "Arı: bal"}, {"simge": "yumurta", "ad": "Tavuk: yumurta"}, {"simge": "agac", "ad": "Zeytin ağacı"}], "alt": "Hepsinin ucu sofraya oturan insana çıkıyor. İlk vazifesi: teşekkür."},
      metin: [
        'Sonra görüyoruz ki; zîhayat ((canlı)) âlemlerini bir dâire sûretinde icâd edip, insanı nokta-i merkeziyede ((~merkez noktasında)) bırakıyor. Âdeta zîhayatlardan ((~canlılardan)) maksûd olan ((~istenen)) gayeler onda temerküz ediyor ((toplanıyor)); bütün zîhayatı ((~canlıları)) onun etrafına toplayıp ona hizmetkâr ve musahhar ((emrine verilmiş)) ediyor; onu onlara hâkim ediyor. Demek Hâlık-ı Zülcelâl ((~celâl sahibi Yaratıcı)), zîhayatlar ((~canlılar)) içinde insanı intihap ediyor ((~seçiyor)), âlemde onu irâde ve ihtiyar ediyor ((~diliyor ve seçiyor)).',
      ],
      aciklama: [
        'Dairenin içinde bir daire daha: canlılar âleminin ortasında insan var. Bitkiler, hayvanlar onun hizmetine verilmiş, o da onlara hâkim kılınmış. Demek Allah canlılar içinden insanı seçmiş.',
        'Bu bir kibir sebebi değil, bir borç: bu kadar ikram edilen misafirin ilk vazifesi teşekkürdür.',
      ],
      ornek: [
        'Bir kahvaltı sofrasına bakın. Ekmeğin buğdayı tarlada güneşle büyüdü, inek otu süte çevirdi, arı çiçekten bal topladı, tavuk yumurtladı, zeytin ağacı yıllarca meyve verdi. Tek bir sofranın etrafında kaç canlı, kaç mevsim çalışmış. Hepsinin ucu bir yere çıkıyor: o sofraya oturan insana.',
        'Bir dostunuz sizi evinde misafir etse, en güzel odayı açsa, sofrayı kursa, “her şey senin hizmetinde” dese, ilk işiniz ne olur? Elbette teşekkür. Hâkim olmak, eşyayı istediğimiz gibi harcamak değil; emanete sahip çıkmak ve sahibine minnettar olmaktır.',
      ],
      pekistir: {
        mesaj: 'Canlılar âleminin ortasında insan var; bütün canlılar ona hizmetkâr kılınmış. Demek Allah insanı seçmiş; bu seçilmenin borcu şükürdür.',
        anahtar: ['canlıların ortasında insan', 'hizmetkâr ve musahhar', 'seçilmiş', 'borcu şükür'],
        kisa: 'Kahvaltı sofrasına çalışan buğday, inek, arı, zeytin ağacı.',
        bosluk: [
          { cumle: 'Hâlık-ı Zülcelâl, zîhayatlar içinde insanı {{intihap}} ediyor.', yanlis: ['ihmal', 'terk'], not: 'İntihap: seçmek.' },
        ],
        soru: [
          { s: 'Canlıların insana hizmet etmesi ne gösteriyor?', sec: ['İnsanın istediği gibi harcayabileceğini', 'Allah’ın canlılar içinden insanı seçtiğini', 'Bunun bir tesadüf olduğunu'], dogru: 1, not: 'Bu seçilme bir kibir değil, şükür borcudur.' },
        ],
      },
    },
    {
      baslik: 'İnsanın ortasında rızık',
      mecitNotu: [
        "Kardeşlerim, rızık deyince sadece ekmek aklımıza gelmesin. Risale-i Nur’da rızkın maddi ve manevi çeşitleri anlatılır: Göze rızık güzellikler, kulağa rızık güzel sesler, akla rızık ilim, kalbe rızık imandır. Ama Üstad burada özellikle dildeki tat alma cihazına dikkat çekiyor.",
        "Dilimizde binlerce tat tomurcuğu var. Her biri küçük bir laboratuvar gibi: tatlıyı, tuzluyu, ekşiyi, acıyı ayırıyor. Üstad bunlara “mîzancıklar”, yani küçük teraziler diyor. Bir terazi düşünün ki ağzınıza aldığınız lokmanın şekerini, tuzunu, baharatını bir anda ölçüp size rapor veriyor. Hem de her yiyecek için ayrı ayrı.",
        "Burada güzel bir nükte var: Allah bizi sadece doyurmak isteseydi, her şeyi aynı tatta, aynı renkte bir hap gibi yaratabilirdi. Ama hurmayı ayrı, elmayı ayrı, karpuzu ayrı tatta yaratmış. Bu, bir annenin çocuğuna sadece karnı doysun diye değil, sevinsin diye yemek pişirmesine benzer. Her farklı tat, ayrı bir “seni sevindirmek istedim” demektir."
      ],
      sekil: {"anlatim": "Şekle bakalım. Bu sefer ortada rızık var. Etrafında insan, kedi, serçe ve karınca duruyor. Kedi sabah kalkar kalkmaz mama kabına koşar, serçe bütün gün tane arar, karınca bütün yaz yük taşır, insan da rızık peşindedir. Bütün canlıların günü rızkın etrafında döner.", "tur": "cevre", "baslik": "Her şey rızkın etrafında", "merkez": {"ad": "Rızık", "simge": "ekmek"}, "cevre": [{"ad": "İnsan", "simge": "insan"}, {"ad": "Kedi", "simge": "kedi"}, {"ad": "Serçe", "simge": "kus"}, {"ad": "Karınca", "simge": "karinca"}], "alt": "Canlıların günü rızkın etrafında döner."},
      metin: [
        'Sonra görüyoruz ki; âlem-i insaniyet ((~insanlık âlemi)) de, belki hayvan âlemi de, bir dâire hükmünde teşkil olunuyor. Ve nokta-i merkeziyede ((~merkez noktasında)) rızık vaz’edilmiş ((~konmuş)). Bütün nev-i insanı ((~insan türünü)) ve hattâ hayvanatı rızka âdeta taaşşuk ettirip ((âşık edip)), onları umumen ((~hepsini)) rızka hâdim ((~hizmetçi)) ve musahhar ((~boyun eğmiş)) etmiş. Onlara hükmeden rızıktır. Rızkı da o kadar geniş ve zengin bir hazine yapmış ki, hadsiz ((~sayısız)) nîmetleri câmi’dir ((~içine almıştır)). Hattâ rızkın çok envâından ((~çeşitlerinden)) yalnız bir nev’inin ((~çeşidinin)) tatlarını tanımak için, lisânda kuvve-i zâika ((tat alma duyusu)) nâmında bir cihâz ile mat’ûmât ((yiyecekler)) adedince manevî ince ince mîzancıklar ((küçük teraziler)) konulmuştur. Demek kâinât içinde en acip ((~en hayret verici)), en zengin, en garip, en şirin, en câmi’ ((~en kapsamlı)), en bedî ((~eşsiz güzellikte)) hakikat rızıktadır.',
      ],
      aciklama: [
        'Daire bir kez daha daralıyor: insanlığın, hatta hayvanların hayatının ortasında rızık var. Bütün canlılar âdeta rızka âşık edilmiş; günleri onun etrafında döner.',
        'Asıl dikkat çeken nokta dil: Allah dilimize, her yiyeceğin tadını tartacak sayısız küçük terazi koymuş. Yani bize sadece karın doyuracak yakıt verilmemiş; tadılsın diye bir ikram sunulmuş.',
      ],
      ornek: [
        'Arabaya benzin koyarsınız; araba benzinin tadını almaz, kimse “bu benzin bugün ne güzel olmuş” demez. Yemek sadece yakıt olsaydı bize de öyle olurdu. Ama biz taze ekmeğin kokusunu, demlenmiş çayın tadını, annemizin yemeğindeki o bilindik lezzeti ayırt ediyoruz. Dilde binlerce ince terazi var: tatlıyı, ekşiyi, tuzu, acıyı, hatta “biraz eksik olmuş” dediğimiz farkı tartıyor.',
        'Kapıdaki mama kabının başında bekleyen kediyi hepimiz biliriz; sabahları kalkar kalkmaz oraya koşar. Bir serçe bütün gün tane arar, karınca bütün yaz yük taşır. Canlıların günü rızkın etrafında döner. Üstad diyor ki: kâinatın en hayret verici, en zengin hakikati işte bu sofrada.',
      ],
      pekistir: {
        mesaj: 'İnsanlığın ortasında rızık var; canlılar ona âşık edilmiş. Dile, her tadı tartan ince teraziler konmuş: rızık yakıt değil, ikramdır.',
        anahtar: ['ortada rızık', 'taaşşuk: âşık etmek', 'kuvve-i zâika', 'ince teraziler'],
        kisa: 'Araba benzinin tadını almaz; biz ekmeğin tadını ayırt ederiz.',
        bosluk: [
          { cumle: 'Lisânda kuvve-i zâika nâmında bir cihâz ile mat’ûmât adedince manevî ince ince {{mîzancıklar}} konulmuştur.', yanlis: ['kapılar', 'perdeler'], not: 'Mîzancık: küçük terazi.' },
        ],
        soru: [
          { s: 'Dildeki tat alma duyusu neyi gösteriyor?', sec: ['Yemeğin sadece yakıt olduğunu', 'Rızkın tadılsın diye verilmiş bir ikram olduğunu', 'İnsanın hayvandan farkı olmadığını'], dogru: 1, not: 'Her tat için ayrı bir terazi konması, özenli bir ikramın işaretidir.' },
        ],
      },
    },
    {
      baslik: 'Rızık şükürle ayakta',
      mecitNotu: [
        "Üstad çok güzel bir şey söylüyor: İştah bile bir şükürdür. Hastalandığınızda iştahınız kaçar; en sevdiğiniz yemek önünüze gelse bakmak istemezsiniz. İşte o zaman iştahın ne büyük nimet olduğunu anlarız. Hastanede yatan birine sorun: Bir tabak çorbayı iştahla içebilmek onun için ne demektir?",
        "“Hâlen ve kàlen”, yani hâl diliyle ve söz diliyle. Bir baba küçük çocuğuna bir oyuncak getiriyor. Çocuk henüz “teşekkür ederim” demeyi bilmiyor; ama gözlerinin parlaması, koşup babasına sarılması en güzel teşekkürdür. Hayvanların nimetten lezzet alması da böyle bir hâl şükrüdür.",
        "Şükürden şirke kayma nasıl olur? İnsan bazen “Bu ekmeği ben kazandım, alnımın teriyle” der. Çalışmak elbette lazım. Ama tohumu yaratan, yağmuru yağdıran, toprağı bereketlendiren, bize çalışacak sağlığı veren kim? Kârûn’un hatası buydu: “Bu servet bana ancak bendeki bilgi sayesinde verildi” dedi. (Kasas 78) Nimeti kendine mal etmek, şükrün yönünü değiştirmektir."
      ],
      sekil: {"anlatim": "Şekle bakalım. İç içe daireler var. En dışta bütün varlıklar, onun içinde canlılar, onun içinde insan, onun içinde de rızık. En ortada ise şükür duruyor. Her daire bir içtekine hizmet ediyor; bütün bu düzenin kalbinde şükür var.", "tur": "halka", "baslik": "Daire daire kâinat", "halkalar": [{"ad": "Bütün varlıklar", "simge": "evren"}, {"ad": "Canlılar", "simge": "agac"}, {"ad": "İnsan", "simge": "insan"}, {"ad": "Rızık", "simge": "ekmek"}], "merkez": {"ad": "Şükür", "simge": "kalp"}, "alt": "Her daire bir içtekine hizmet eder; en içte şükür var."},
      metin: [
        'Şimdi görüyoruz ki; her şey nasıl ki, rızkın etrafında toplanmış, ona bakıyor; öyle de, rızık dahi bütün envâıyla ((~çeşitleriyle)) mânen ve maddeten, hâlen ve kàlen ((~hâliyle ve sözüyle)) şükür ile kàimdir ((ayakta durur)), şükür ile oluyor, şükrü yetiştiriyor, şükrü gösteriyor. Çünkü rızka iştihâ ((~iştah)) ve iştiyak ((~özlem, istek)), bir nev’i şükr-ü fıtrîdir ((yaratılıştan gelen şükürdür)). Ve telezzüz ((~lezzet almak)) ve zevk dahi gayr-ı şuûrî ((farkında olmadan)) bir şükürdür ki, bütün hayvanatta bu şükür vardır. Yalnız insan dalâlet ((~doğru yoldan sapma)) ve küfür ile, o fıtrî şükrün mâhiyetini ((~özünü)) değiştiriyor, şükürden şirke gidiyor.',
      ],
      aciklama: [
        'Her şey rızkın etrafında toplanmışsa, rızık da şükrün etrafında toplanmış. İştah bile bir çeşit şükürdür: vücudun kendi diliyle “bu nimeti istiyorum” demesi. Yerken aldığımız lezzet de farkında olmadan yapılan bir şükürdür; hayvanlarda da vardır.',
        'Bu doğal şükrü bozabilen tek varlık insandır: nimeti Veren’in yerine kendini, şansı ya da sebepleri koyunca şükür yön değiştirir, şirke kayar.',
      ],
      ornek: [
        'Acıkmış bir çocuğu düşünün. Annesi sofrayı kurunca gözleri parlar, koşarak gelir. “Rabbim, şükürler olsun” demez belki, ama o koşuş, o parlayan göz, “bu nimeti istiyorum, değerini biliyorum” hâlidir. Bahar gelince arıların çiçeğe koşması da, kuşun suya kanat çırpması da bu sessiz şükürdür.',
        'Peki insan bunu nasıl bozar? Sofranın başına oturup “bunu ben kazandım, kendi alın terim” der. Çalışmak elbette güzel; mesele o değil. Çalışacak sağlığı, düşünecek aklı, kapıyı açan fırsatı kim verdi? Nimeti Veren’i aradan çıkarıp her şeyi kendine ya da şansa bağlayınca, fıtrattaki o tertemiz şükür başka yere akar.',
      ],
      pekistir: {
        mesaj: 'Rızık şükürle ayakta durur: iştah fıtri bir şükür, lezzet farkında olmadan yapılan bir şükürdür. Bu şükrü bozan tek varlık insandır; nimeti kendine ya da sebebe bağlarsa şükürden şirke gider.',
        anahtar: ['iştah: fıtri şükür', 'lezzet: şuursuz şükür', 'hayvanlarda da var', 'şükürden şirke'],
        kisa: 'Acıkmış çocuğun sofraya koşması.',
        bosluk: [
          { cumle: 'Rızka iştihâ ve iştiyak, bir nev’i şükr-ü {{fıtrîdir}}.', yanlis: ['sunîdir', 'zâhirîdir'], not: 'Fıtrî: yaratılıştan gelen.' },
        ],
        soru: [
          { s: 'Üstad’a göre insan fıtri şükrü nasıl bozar?', sec: ['Çok yemek yiyerek', 'Dalâlet ve küfürle, nimeti Veren’den başkasına bağlayarak', 'Yemeği beğenmeyerek'], dogru: 1, not: 'Nimeti kendine, şansa ya da sebeplere bağlamak, şükrü şirke çevirir.' },
        ],
      },
    },
    {
      baslik: 'Şükrün davetçileri',
      mecitNotu: [
        "Bir düğün davetiyesi düşünün: Güzel bir zarf, özenli bir yazı, belki hoş bir koku… Davetiyenin süsü, “Gel, seni bekliyoruz” demek içindir. Üstad nimetlerdeki güzelliğe “şükrün davetçileri” diyor. Bir çileğin kırmızısı, bir portakalın kokusu birer davetiyedir: “Gel, beni gönderene bak.”",
        "Efendimiz buyurur: “Allah güzeldir, güzeli sever.” (Kaynak: Müslim, Îmân) Nimetlerdeki güzellik, O’nun güzelliğinin yansımalarıdır. Biz o güzelliği fark edip “Mâşâallah, ne güzel yaratmış” dediğimizde davete icabet etmiş oluruz.",
        "Sohbette küçük bir deneme yapılabilir: Bir meyve getirip arkadaşlara bir dakika sadece bakmalarını, koklamalarını, sonra yemelerini söyleyelim. Sonra soralım: “Bunu yerken hiç bu kadar dikkat etmiş miydiniz?” Şükür biraz da dikkat etmektir."
      ],
      sekil: {"anlatim": "Şekle bakalım. Nimetin üç davetiyesi var: renk, koku ve tat. Kirazın kırmızısı, çorbanın kokusu, dilin aldığı tat. Sonra yol ikiye ayrılır. Hayvan bu davete içgüdüyle koşar. İnsan ise fark eder, takdir eder ve şükreder.", "tur": "yol", "baslik": "Nimetin davetiyeleri", "adimlar": [{"ad": "Renk", "simge": "kiraz"}, {"ad": "Koku", "simge": "koku"}, {"ad": "Tat", "simge": "dil"}], "dallar": [{"simge": "kedi", "ad": "Hayvan", "not": "İçgüdüyle koşar", "ton": "soluk"}, {"simge": "kalp", "ad": "İnsan", "not": "Fark eder, takdir eder, şükreder", "ton": "parlak"}], "alt": "Her güzellik bir davetiye: “Dur, bak, fark et.”"},
      metin: [
        'Hem, rızık olan nîmetlerde gayet güzel süslü sûretler, gayet güzel kokular, gayet güzel tatmaklar, şükrün dâvetçileridir. Zîhayatı ((~canlıyı)) şevke dâvet eder ve şevk ile bir nev’i istihsân ((beğenip güzel bulma)) ve ihtirama ((~saygıya)) sevkeder ((~yöneltir)), bir şükr-ü manevî ettirir. Ve zîşuûrun ((~şuur sahibinin, insanın)) nazarını dikkate celbeder ((~çeker)), istihsâna ((~güzel bulmaya)) terğîb eder ((~özendirir)). Nîmetleri ihtirama ((~saygıya)) onu teşvik eder. Onun ile kàlen ((~sözle)) ve fiilen şükre irşat eder ((~yol gösterir)) ve şükür ettirir ve şükür içinde en àlî ((~en yüce)) ve tatlı lezzeti ve zevki ona tattırır.',
      ],
      aciklama: [
        'Vücudun ihtiyacı besindir; renge, kokuya, güzel tada mecbur değil. Ama Allah nimetleri bilerek süslemiş. Bu güzellikler birer davetiye: “Dur, bak, fark et.”',
        'Hayvan bu davete içgüdüyle koşar. İnsan ise bilerek karşılık verir: güzelliği fark eder, takdir eder, diliyle ve hâliyle şükreder. Hayatın en tatlı zevki de o şükrün içindedir.',
      ],
      ornek: [
        'Bir kış akşamı eve giriyorsunuz; mutfaktan mercimek çorbasının kokusu geliyor. Daha kaşığı ağzınıza götürmeden içinizden bir “Maşallah” geçiyor. O koku, kapınıza bırakılmış, üzerinde “buyurun” yazan bir davetiyedir.',
        'Bahçede bir kiraz ağacına bakın: meyveyi sadece besleyici yapmak yeterdi. Ama kırmızıya boyanmış, parlatılmış, yaprakların arasına küpe gibi asılmış. Bir karpuzu açtığınızda yeşilin içinden çıkan o kırmızı, siyah çekirdeklerle süslenmiş. Kimse karpuzu “kalori” diye yemez; o güzellik sizi tebessüme, oradan da teşekküre çağırır.',
      ],
      pekistir: {
        mesaj: 'Nimetlerdeki güzel renk, koku ve tat şükrün davetçileridir. Canlıyı şevke, insanı fark etmeye, beğenmeye ve şükre çağırırlar; en tatlı zevk de şükrün içindedir.',
        anahtar: ['süslü sûretler, kokular, tatlar', 'davetçi', 'istihsân: güzel bulmak', 'en tatlı zevk şükürde'],
        kisa: 'Kış akşamı mutfaktan gelen çorba kokusu.',
        bosluk: [
          { cumle: 'Gayet güzel süslü sûretler, gayet güzel kokular, gayet güzel tatmaklar, şükrün {{dâvetçileridir}}.', yanlis: ['düşmanlarıdır', 'engelleridir'] },
        ],
        soru: [
          { s: 'Nimetlerin güzel renk, koku ve tatta yaratılması neyi gösterir?', sec: ['Bunların gereksiz bir süs olduğunu', 'Bizi fark etmeye ve şükre çağıran birer davetiye olduğunu', 'Sadece hayvanlar için yapıldığını'], dogru: 1, not: 'Vücut sadece besine muhtaçtır; güzellik, şükre davettir.' },
        ],
      },
    },
    {
      baslik: 'Geçici lezzet, kalıcı lezzet',
      mecitNotu: [
        "Bir misal: Çok sevdiğiniz biri size bir kutu çikolata gönderiyor, içinde de el yazısıyla bir not: “Seni düşündüm.” Çikolatalar birkaç günde biter. Ama o not? Yıllarca saklarsınız. Çünkü asıl kıymetli olan çikolata değil, sizi düşünmüş olmasıdır. Üstad’ın “iltifat-ı Rahmânî” dediği işte bu: Lokma biter, ama Rahmân’ın bizi düşünmüş olması bitmez.",
        "Efendimiz buyurur: “Allah, kulunun bir lokma yiyip ona hamd etmesinden, bir yudum içip ona hamd etmesinden razı olur.” (Kaynak: Müslim, Zikir) Düşünün kardeşlerim: Bir lokma ve bir “Elhamdülillah” ile Allah’ın rızası kazanılıyor. Üstad’ın “bu dünyada Cennet zevkinden bir tat” dediği budur."
      ],
      sekil: {"anlatim": "Şekle bakalım. Bir lokma ağza girer, dil onu tadar. Sonra yol ikiye ayrılır. Sadece tat için yenirse, lezzet birkaç saniyede geçer. Şükürle yenirse, tadın arkasında onu gönderenin ilgisi görünür ve o ilgi kalır. Tıpkı incir gibi: incir biter, seni düşündüm notu kalır.", "tur": "yol", "baslik": "Bir lokmanın iki yolu", "adimlar": [{"simge": "ekmek", "ad": "Lokma"}, {"simge": "dil", "ad": "Dil tadar"}], "dallar": [{"simge": "saat", "ad": "Sadece tat", "not": "Birkaç saniyede geçer", "ton": "soluk"}, {"simge": "nur", "ad": "Şükürle", "not": "Gönderenin ilgisi kalır", "ton": "parlak"}], "alt": "İncir biter, “seni düşündüm” notu kalır."},
      metin: [
        'Yani gösterir ki: Şu lezzetli rızık ve nîmet; kısa ve muvakkat ((geçici)) bir lezzet-i zâhiriyesiyle ((~dış lezzetiyle)) beraber dâimî, hakîki, hadsiz bir lezzeti ve zevki taşıyan iltifat-ı Rahmânî’yi ((Rahmân’ın ilgisini, ikramını)) şükür ile kazandırır. Yani rahmet hazinelerinin Mâlik-i Kerîm’inin ((~cömert sahibinin)) hadsiz lezzetli olan iltifatını ((~ilgisini)) düşündürüp, şu dünyada dahi Cennet’in bâkî ((~kalıcı)) bir zevkini mânen tattırır.',
      ],
      aciklama: [
        'Bir lokmanın tadı ağızda birkaç saniye kalır. Ama şükürle yenince arkasında daha büyük bir şey görünür: o tadı gönderenin bize olan ilgisi. Asıl kalıcı lezzet o ilgiyi fark etmektir. Üstad bunu “bu dünyada Cennet’in kalıcı zevkinden bir tat” diye anlatıyor.',
      ],
      ornek: [
        'Uzaktaki bir dostunuz size bir kutu kuru incir göndermiş. İnciri yersiniz, tadı birkaç saniyede geçer. Ama kutunun üstündeki “seni düşündüm” notu aylarca aklınızda kalır. İncir biter, düşünülmüş olmanın sevinci bitmez.',
        'Rızık da Rabbimizden gelen böyle bir hediye. Bir dilim karpuzu “bunu bana Rabbim gönderdi” diyerek yediğinizde, tadın arkasındaki o ilgiyi de hissedersiniz. Lokma midede kaybolur, o ilgi kalır. Şükür geçici bir tadı, bitmeyen bir zevke çeviren anahtardır.',
      ],
      pekistir: {
        mesaj: 'Şükür, geçici lokmanın arkasındaki kalıcı lezzeti, yani Rahmân’ın ilgisini kazandırır. Bu, dünyada tadılan Cennet zevkinden bir paydır.',
        anahtar: ['muvakkat lezzet', 'iltifat-ı Rahmânî', 'kalıcı zevk', 'Cennet’ten bir tat'],
        kisa: 'Kutu biter, “seni düşündüm” notu kalır.',
        bosluk: [
          { cumle: 'Şu dünyada dahi Cennet’in {{bâkî}} bir zevkini mânen tattırır.', yanlis: ['fâni', 'acı'], not: 'Bâkî: kalıcı.' },
        ],
        soru: [
          { s: 'Şükürle yenen nimetteki kalıcı lezzet nedir?', sec: ['Yemeğin tadının uzun sürmesi', 'Nimeti gönderen Rahmân’ın ilgisini fark etmek', 'Daha çok yemek'], dogru: 1, not: 'Tat geçer; iltifatı fark etmenin zevki kalır.' },
        ],
      },
    },
    {
      baslik: 'Dil: müfettiş mi, kapıcı mı?',
      mecitNotu: [
        "Bu bölüm risalenin en sevilen yerlerinden. Üstad Altıncı Söz’e atıf yapıyor. Orada, Allah’ın bize verdiği her şeyin bir emanet olduğu ve bu emanetleri O’nun hesabına kullanmanın büyük bir kâr olduğu anlatılır. Dil de bu emanetlerden biridir.",
        "Bir misal: Büyük bir otel, mutfağındaki yemekleri denetlemesi için bir müfettiş tutar. Müfettiş her yemeği tadar, not alır, “Çok güzel yapılmış” der. Saygın bir makamdır. Şimdi aynı adam, kimin pişirdiğini hiç sormadan, sadece tadına bakmak için bir lokanta kapısında bekleyen biri olsa… Aynı dil, aynı tat; ama niyet değişince makam yerle bir olur.",
        "Pratik bir tavsiye: Yemeğe “Bismillah” ile başlamak, sonunda “Elhamdülillah” demek, dilimizi kapıcılıktan müfettişliğe terfi ettirir. Efendimiz küçük bir çocuğa şöyle öğretmiştir: “Evladım, Allah’ın adını an, sağ elinle ye, önünden ye.” (Kaynak: Buhârî, Et’ime; Müslim, Eşribe)"
      ],
      sekil: {"anlatim": "Şekle bakalım. Aynı dil, iki farklı makamda. Şükür niyetiyle kullanılırsa dil, rahmet mutfaklarının müfettişi olur; nefis hesabına kullanılırsa mide ahırının kapıcısı olur. Müfettiş tadar, takdir eder, hamd eder; kapıcı sadece içeri alır ve geçer. Birinde rızık yüksek bir makama çıkar, ötekinde en aşağıya düşer. Altta yazdığı gibi: fark nimette değil, niyette.", "tur": "ikiyan", "baslik": "Aynı dil, iki makam", "solBaslik": "Şükür niyetiyle", "sagBaslik": "Nefis hesabına", "satirlar": [["Rahmet mutfaklarının müfettişi", "Mide ahırının kapıcısı"], ["Tadar, takdir eder, hamd eder", "İçeri alır, geçer"], ["Rızık yüksek makamda", "Rızık en aşağıya düşer"]], "perde": "Fark nimette değil, niyette", "solSimge": "buyutec", "sagSimge": "kapi"},
      metin: [
        'İşte rızık, şükür vâsıtasıyla o kadar kıymettar ve zengin bir hazine-i câmia ((~her şeyi içine alan hazine)) olduğu hâlde, şükürsüzlük ile nihâyet derecede sukùt eder ((düşer)).',
        'Altıncı Söz’de beyân edildiği gibi; lisândaki kuvve-i zâika ((~tat alma duyusu)), Cenâb-ı Hak hesabına, yani manevî vazife-i şükrâniye ((~şükür vazifesi)) ile rızka müteveccih olduğu ((~yöneldiği)) vakit, o dildeki kuvve-i zâika, rahmet-i bînihâye-i İlâhiye’nin ((~Allah’ın sonsuz rahmetinin)) hadsiz matbahlarına ((~mutfaklarına)) şâkir ((~şükreden)) bir müfettiş, hâmid ((~hamd eden)) bir nâzır-ı âlî-kadr ((yüksek rütbeli denetçi)) hükmündedir.',
        'Eğer nefis hesabına olsa; yani rızkı in’âm edenin ((~nimet verenin)) şükrünü düşünmeyerek müteveccih olsa, o dildeki kuvve-i zâika, bir nâzır-ı âlî-kadr makamından, batn fabrikasının ((karın fabrikasının)) yasakçısı ((~bekçisi)) ve mide tavlasının ((mide ahırının)) bir kapıcısı derecesine sukùt eder ((~düşer)). Nasıl rızkın şu hizmetkârı, şükürsüzlük ile bu dereceye sukùt eder; öyle de, rızkın mâhiyeti ((~özü)) ve sâir hademeleri ((~diğer hizmetçileri)) dahi sukùt ediyorlar. En yüksek makamdan, en ednâ ((~en aşağı)) makama inerler. Kâinât Hâlık’ının hikmetine zıt ve muhâlif ((~aykırı)) bir vaziyete düşerler.',
      ],
      aciklama: [
        'Aynı dil, niyete göre iki ayrı makamda olur. Şükür niyetiyle yerse, Allah’ın sonsuz rahmet mutfaklarını gezen, tadına bakıp “ne güzel yapılmış” diye hamd eden yüksek rütbeli bir müfettiştir.',
        'Sadece nefis için, Veren’i hiç düşünmeden yerse, mide ahırının kapısında bekleyen bir kapıcı derecesine düşer. Bu düşüş dilde kalmaz: yemek de, onu getiren bütün sebepler de değerini yitirir.',
      ],
      ornek: [
        'Mutfakta annenizi düşünün: tencerenin kapağını açar, kaşığın ucuyla tadına bakar, gözlerini kapar, “hım, tuzu tam olmuş” der. O an dili bir müfettiştir: tadı tartar, emeği takdir eder, eksikse fark eder. Üstad diyor ki, şükür niyetiyle yiyen herkesin dili böyledir; ama denetlediği mutfak Allah’ın rahmet mutfağıdır ve raporu “Elhamdülillah”tır.',
        'Bir de televizyon karşısında ya da telefona bakarak yenen yemeği düşünün. Tabak biter, ne yediğimizi hatırlamayız. Dil o an müfettiş değil, kapıdan geleni içeri alan bir bekçidir: ne geldiğine, nereden geldiğine, kimin gönderdiğine bakmaz. Aynı dil, aynı tat duyusu; değişen tek şey niyet.',
      ],
      pekistir: {
        mesaj: 'Şükür niyetiyle yiyen dil, Allah’ın rahmet mutfaklarının hamd eden müfettişidir. Nefis hesabına yiyen dil, mide ahırının kapıcısı derecesine düşer; rızık da onunla birlikte değerini kaybeder.',
        anahtar: ['hazine-i câmia', 'şâkir müfettiş', 'mide tavlasının kapıcısı', 'fark niyette'],
        kisa: 'Kaşığın ucuyla tadına bakıp “tuzu tam” diyen anne.',
        bosluk: [
          { cumle: 'O dildeki kuvve-i zâika, rahmet-i İlâhiye’nin hadsiz matbahlarına şâkir bir {{müfettiş}} hükmündedir.', yanlis: ['misafir', 'kapıcı'] },
        ],
        soru: [
          { s: 'Nefis hesabına, Veren’i düşünmeden yiyen dil neye benzetiliyor?', sec: ['Yüksek rütbeli bir müfettişe', 'Mide ahırının bir kapıcısına', 'Bir aşçıya'], dogru: 1, not: 'Şükürsüzlükle dil en yüksek makamdan en aşağıya düşer.' },
        ],
        esles: { baslik: 'Aynı dil: hangi niyetle hangi makam?', ciftler: [['Şükür niyetiyle', 'Rahmet mutfaklarının müfettişi'], ['Nefis hesabına', 'Mide ahırının kapıcısı'], ['Şükürsüzlükle rızık', 'En aşağı makama iner']] },
      },
    },
    {
      baslik: 'Şükrün ölçüsü',
      mecitNotu: [
        "Kardeşlerim, bu iki cümle bir terazidir; herkes kendini bu teraziye koyabilir. Şükür dilde “Elhamdülillah” demekle başlar, ama asıl ölçüsü hayatta görünür.",
        "Kanaat hakkında Efendimiz buyurur: “Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.” (Kaynak: Buhârî, Rikak; Müslim, Zekât) Ve: “Müslüman olan, kendisine yetecek kadar rızık verilen ve Allah’ın, verdiğine kanaat ettirdiği kimse kurtuluşa ermiştir.” (Kaynak: Müslim, Zekât)",
        "İsraf: Yarısı yenip çöpe atılan ekmek, boşuna akan musluk… Kur’an, “Yiyin, için, fakat israf etmeyin” buyurur. (A’râf 31) “Haram-helâl demeden yemek” ise şükrün en büyük düşmanıdır. Haramla gelen lokmaya “Elhamdülillah” demek, çalınmış bir hediye için teşekkür etmeye benzer.",
        "Bir de Efendimiz’in şu tavsiyesi var: “Kendinizden aşağıda olana bakın, sizden yukarıda olana bakmayın. Bu, Allah’ın size verdiği nimeti küçümsememeniz için daha uygundur.” (Kaynak: Müslim, Zühd) Sosyal medyada hep başkalarının en güzel anlarını görüp kendi hayatımızı küçümsediğimiz bir zamanda bu hadis ne kadar yerinde!"
      ],
      sekil: {"anlatim": "Şekle bakalım. Bir terazinin iki kefesi. Şükür tarafında kanaat, iktisat, rıza ve memnuniyet var. Şükürsüzlük tarafında hırs, israf, hürmetsizlik, bir de haram helâl demeden yemek var. Kendimizi bu teraziye koyup bakabiliriz: hangi kefe ağır basıyor?", "tur": "ikiyan", "baslik": "Şükrün terazisi", "solBaslik": "Şükür", "sagBaslik": "Şükürsüzlük", "satirlar": [["Kanaat", "Hırs"], ["İktisat", "İsraf"], ["Rıza", "Hürmetsizlik"], ["Memnuniyet", "Haram-helâl demeden yemek"]], "solSimge": "kalp", "sagSimge": "kirik"},
      metin: [
        'Şükrün mikyâsı ((ölçüsü)); kanâattir ve iktisattır ((~tutumluluktur)) ve rızâdır ve memnuniyettir.',
        'Şükürsüzlüğün mîzanı ((~ölçüsü, terazisi)); hırstır ve isrâftır, hürmetsizliktir. Haram-helâl demeyip rastgeleni yemektir.',
      ],
      aciklama: [
        'Şükür sadece söz değil, hayatta görünen bir hâldir. Ölçüsü dört şey: elindekiyle yetinmek, savurmamak, verilene razı olmak, memnun olmak.',
        'Şükürsüzlüğün terazisinde de dört şey var: hırs, israf, nimete saygısızlık ve haram-helâl demeden önüne geleni yemek.',
      ],
      ornek: [
        'Telefonumuz gayet iyi çalışıyor, ama yeni model çıkınca elimizdeki bir anda “eski” görünüyor. Kanaat, elindekine yeniden bakabilmektir. İktisat, tabağa yiyebileceğin kadar koymaktır; yere düşen ekmeği öpüp kenara koyan dedelerimizin hâli de hürmettir.',
        'Komşunun yeni arabasına bakıp “bizde neden yok” demek yerine, kapının önündeki eski ama bizi her gün işe, camiye götüren arabaya “Elhamdülillah” diyebilmek: rıza ve memnuniyet budur. Markette bir ürünün içindekilere bakmak, kazandığımız paranın helâl olmasına dikkat etmek de şükrün ölçüsüne girer; çünkü nimeti Veren’in razı olduğu yerde kullanmak da şükürdür.',
      ],
      pekistir: {
        mesaj: 'Şükrün ölçüsü kanaat, iktisat, rıza ve memnuniyettir. Şükürsüzlüğün ölçüsü hırs, israf, hürmetsizlik ve haram-helâl demeden yemektir.',
        anahtar: ['kanaat', 'iktisat', 'rıza ve memnuniyet', 'hırs, israf, hürmetsizlik'],
        kisa: 'Yere düşen ekmeği öpüp kenara koyan dede.',
        bosluk: [
          { cumle: 'Şükrün mikyâsı; {{kanâattir}} ve iktisattır ve rızâdır ve memnuniyettir.', yanlis: ['zenginliktir', 'şöhrettir'] },
        ],
        soru: [
          { s: 'Hangisi Üstad’ın saydığı şükürsüzlük ölçülerinden biri değildir?', sec: ['Hırs', 'İsraf', 'Az yemek'], dogru: 2, not: 'Şükürsüzlüğün mîzanı: hırs, israf, hürmetsizlik ve haram-helâl demeden yemek.' },
        ],
        esles: { baslik: 'Şükür ile karşılığı', ciftler: [['Kanaat', 'Hırs'], ['İktisat', 'İsraf'], ['Rıza', 'Hürmetsizlik']] },
      },
    },
    {
      baslik: 'Karınca ve arı',
      mecitNotu: [
        "Burada bir incelik var: Üstad karıncaya “mübarek” diyor, onu kötülemiyor. Karınca Kur’an’da bir sûreye adını vermiş, Hz. Süleyman’ın ordusunu görüp arkadaşlarını uyaran bir canlıdır. (Neml 18) Üstad sadece hırs yönünü ders olarak alıyor ve “güyâ”, yani “sanki” diyor. Bu bir ibret bakışıdır.",
        "Arıya gelince, Kur’an’da onun da adını taşıyan bir sûre var: Nahl. Allah ona vahyetti, yani ilham etti; karnından da “insanlar için şifa olan” bal çıkar. (Nahl 68-69) Arı çiçekten çiçeğe konar, hiçbir çiçeği kırmaz, azıcık alır; karşılığında insanlara bal ikram eder.",
        "Hırs hakkında Efendimiz buyurur: “Âdemoğlunun iki vadi dolusu malı olsa, üçüncüsünü ister. Onun gözünü ancak toprak doyurur.” (Kaynak: Buhârî, Rikak; Müslim, Zekât)",
        "Arkadaşlara soralım: Bizim hayatımızda karınca tarafımız nerede, arı tarafımız nerede? Dolapta giymediğimiz elbiseler, hiç kullanmadığımız eşyalar… Bir de az olanla yetinip başkasına ikram ettiğimiz anlar. Hangisi daha çok?"
      ],
      sekil: {"anlatim": "Şekle bakalım. Solda karınca, sağda arı. Karınca hırslıdır; binlerce tane toplar ama kendine bile yetmez sanır, sonunda ayaklar altında ezilir. Arı kanaatkârdır; azla yetinir, başlar üstünde uçar ve insanlara bal ikram eder. Hırs insanı aşağı çeker, kanaat yukarı kaldırır.", "tur": "ikiyan", "baslik": "Hırs ile kanaat", "solBaslik": "Karınca", "sagBaslik": "Arı", "satirlar": [["Hırs", "Kanaat"], ["Binlerce tane toplar", "Azla yetinir"], ["Ayaklar altında ezilir", "Başlar üstünde uçar"], ["Kendine bile yetmez sanır", "İnsanlara bal ikram eder"]], "solSimge": "karinca", "sagSimge": "ari"},
      metin: [
        'Evet, hırs, şükürsüzlük olduğu gibi, hem sebeb-i mahrumiyettir ((~mahrum kalma sebebidir)), hem vâsıta-i zillettir ((~zillete, aşağılanmaya vasıtadır)). Hattâ hayat-ı içtimâiyeye ((~toplu, sosyal hayata)) sâhip olan mübârek karınca dahi, güyâ hırs vâsıtasıyla ayaklar altında kalmış, ezilir. Çünkü kanâat etmeyip senede birkaç tane buğday kâfî ((~yeterli)) gelirken, elinden gelse binler taneyi toplar. Güyâ mübârek arı, kanâatinden dolayı başlar üstünde uçar. Kanâat ettiğinden, balı, insanlara emr-i İlâhî ((~Allah’ın emri)) ile ihsân eder ((~ikram eder)), yedirir.',
      ],
      aciklama: [
        'Hırs hem mahrum bırakır hem alçaltır. Üstad bunu iki küçük canlıyla gösteriyor. Karınca çalışkan ve mübarektir, ama ona birkaç tane yetecekken binlercesini toplar; sanki bu hırsı yüzünden ayaklar altında kalır.',
        'Arı ise azla yetinir; sanki kanaati sayesinde başlar üstünde uçar ve elindekinden insanlara bal ikram eder. Hırs aşağı çeker, kanaat yükseltir.',
      ],
      ornek: [
        'Derler ki, bir işçi arı bütün ömründe bir çay kaşığının on ikide biri kadar bal yapar. Kahvaltıda ekmeğe sürdüğümüz o bir çay kaşığı bal, azla yetinen on iki arının bütün ömrünün ikramıdır. Az ama bereketli; hem kendine yetiyor hem başkasına kalıyor.',
        'Hepimiz böyle birini tanırız: çok kazanır, çok toplar, ama hep yorgun, hep eksik hisseder; çocuklarına ayıracak bir akşamı bile yoktur. Bir de az kazanan ama sofrasına her akşam bir misafir oturtan amcayı tanırız. Biri topladıkça ezilir, öbürü yetindikçe yükselir. Karınca ile arının hikâyesi, aslında bizim hikâyemiz.',
      ],
      pekistir: {
        mesaj: 'Hırs hem mahrumiyet hem zillet sebebidir: karınca birkaç tane yetecekken binlerce toplar, ayaklar altında kalır. Arı kanaat eder, başlar üstünde uçar ve bal ikram eder.',
        anahtar: ['sebeb-i mahrumiyet', 'vâsıta-i zillet', 'karınca: ayaklar altında', 'arı: başlar üstünde'],
        kisa: 'Arının ömrü boyunca yaptığı bal: bir çay kaşığının on ikide biri.',
        bosluk: [
          { cumle: 'Güyâ mübârek arı, {{kanâatinden}} dolayı başlar üstünde uçar.', yanlis: ['hırsından', 'hızından'] },
        ],
        soru: [
          { s: 'Üstad’a göre karınca neden “ayaklar altında” kalır?', sec: ['Çok küçük olduğu için', 'Hırsla birkaç tane yerine binlerce taneyi topladığı için', 'Toprakta yaşadığı için'], dogru: 1, not: 'Hırs, şükürsüzlük gibi, mahrumiyet ve zillet sebebidir.' },
        ],
      },
    },
    {
      baslik: 'Rahmân, Rezzâk ve namaz',
      mecitNotu: [
        "Besmeledeki Rahmân ismini her gün kaç defa okuyoruz! Üstad diyor ki bu ismin en açık yüzü Rezzâk’tır. Yani “Bismillâhirrahmânirrahîm” deyip sofraya oturduğumuzda, aslında “Bu rızkı bana Rahmân gönderdi” demiş oluyoruz.",
        "Namaz şükrün fihristidir. Bir kitabın fihristine baktığınızda bütün konuları bir sayfada görürsünüz. Namazda da şükrün bütün çeşitleri var: Kıyam, rükû ve secde bedenin şükrü; Fâtiha’daki “Elhamdülillâhi Rabbi’l-âlemîn” dilin şükrü; huşû kalbin şükrü. Sadece farzlarda günde on yedi defa “Elhamdülillah” diyoruz.",
        "Efendimiz, Muâz’ın elini tutup “Ey Muâz, vallahi ben seni seviyorum” dedi ve şunu tavsiye etti: “Her namazın arkasından şu duayı bırakma: Allah’ım, Seni zikretmek, Sana şükretmek ve Sana güzelce ibadet etmek için bana yardım et.” (Kaynak: Ebû Dâvûd, Vitir; Nesâî, Sehv) Şükür bile O’nun yardımıyla olur."
      ],
      sekil: {"anlatim": "Şekle bakalım. Ortada namaz duruyor. Ondan üç dal çıkıyor: dille şükür, yani Elhamdülillah demek; bedenle şükür, yani kıyam, rükû ve secde; kalple şükür, yani huzur. Şükrün bütün çeşitleri tek bir ibadette toplanmış; onun için namaza şükrün fihristi deniyor.", "tur": "merkez", "baslik": "Şükrün fihristi: namaz", "merkez": {"ad": "Namaz", "simge": "seccade"}, "dallar": [{"ad": "Dille şükür: Elhamdülillah", "simge": "dil"}, {"ad": "Bedenle şükür: kıyam, rükû, secde", "simge": "insan"}, {"ad": "Kalple şükür: huzur", "simge": "kalp"}], "alt": "Şükrün bütün çeşitleri tek ibadette."},
      metin: [
        'Evet, Zât-ı Akdes’in ((~her kusurdan en uzak Zât’ın)) alem-i zâtîsi ((kendine has özel ismi)) ve en âzamî ismi olan Lafzullâh’tan ((~“Allah” isminden)) sonra, en âzam ((~en büyük)) ismi olan Rahmân, rızka bakar. Ve rızıktaki şükür ile ona yetişilir. Hem Rahmân’ın en zâhir ((~en açık görünen)) mânâsı, Rezzâktır ((rızık verendir)).',
        'Hem şükrün envâı ((~çeşitleri)) var. O nev’ilerin ((~çeşitlerin)) en câmi’i ((~en kapsamlısı)) ve fihriste-i umumiyesi ((genel fihristi, içindekiler sayfası)), namazdır.',
      ],
      aciklama: [
        '“Allah” isminden sonra en büyük isim Rahmân’dır ve bu isim rızka bakar. Rahmân isminin en açık görünen yüzü Rezzâk, yani rızık verendir. Bu yüce isme, sofradaki şükürle yetişilir.',
        'Şükrün dille, kalple, bedenle pek çok çeşidi var. Hepsini bir arada toplayan, içindekiler sayfası gibi özetleyen ibadet namazdır.',
      ],
      ornek: [
        'Rahmân ismini kitapta okuyup geçeriz. Ama sabah sofrasındaki ekmek, çaydaki şeker, bahçedeki domates, hepsi o ismin bize dokunuşudur. Çocuk annesinin şefkatini sözünden çok, her gün önüne konan tabaktan anlar. Biz de Rahmân’ı en çok sofrada tanırız.',
        'Bir kitabın içindekiler sayfasını düşünün: bütün bölümler tek sayfada sıralanmış. Namazda da öyle: dilimiz “Elhamdülillâhi Rabbi’l-âlemîn” der, bedenimiz kıyamda durur, rükûda ve secdede eğilir, kalbimiz huzur bulur. Dille, bedenle, kalple aynı anda şükür. Günde beş kere bu sayfayı açıyoruz.',
      ],
      pekistir: {
        mesaj: '“Allah” isminden sonra en büyük isim Rahmân rızka bakar; onun en açık yüzü Rezzâk’tır. Rızıktaki şükürle bu isme yetişilir. Şükrün bütün çeşitlerinin fihristi namazdır.',
        anahtar: ['Rahmân rızka bakar', 'Rezzâk', 'şükürle yetişilir', 'fihrist: namaz'],
        kisa: 'Çocuk annesinin şefkatini önüne konan tabaktan anlar.',
        bosluk: [
          { cumle: 'Hem Rahmân’ın en zâhir mânâsı, {{Rezzâktır}}.', yanlis: ['Kahhârdır', 'Mütekebbirdir'] },
        ],
        soru: [
          { s: 'Şükrün çeşitlerinin en kapsamlısı ve fihristi nedir?', sec: ['Oruç', 'Namaz', 'Sadaka'], dogru: 1, not: 'Namazda dil, beden ve kalp birlikte şükreder.' },
        ],
      },
    },
    {
      baslik: 'Bir “Elhamdülillah”ta iman',
      mecitNotu: [
        "Bir elmaya bakın kardeşlerim. O elmanın oluşması için güneşin ısısı, yağmurun suyu, toprağın mineralleri, arıların tozlaştırması, ağacın aylarca emeği lazım. Elmayı yaratan, güneşi de yağmuru da arıyı da elinde tutan olmalı. “Elhamdülillah” dediğimizde bütün bu sebepleri bir elin aletleri olarak görüyoruz. Tevhid budur.",
        "Bir incelik: Kur’an’ın ilk sûresi Fâtiha “Elhamdülillah” ile başlar. Cennet ehlinin son sözü de hamddir: “Dualarının sonu da: Hamd, âlemlerin Rabbi Allah’adır.” (Yûnus 10) Bu risale de aynı âyetle bitiyor. Hamd hem başlangıç hem sondur.",
        "Sebeplere teşekkür etmek de güzeldir; Efendimiz buyurur: “İnsanlara teşekkür etmeyen Allah’a şükretmez.” (Kaynak: Ebû Dâvûd, Edeb; Tirmizî, Birr) Garsona yemeği getirdiği için teşekkür ederiz, ama aşçıyı unutmayız. Asıl hamd ise nimetin gerçek sahibinedir."
      ],
      sekil: {"anlatim": "Şekle bakalım. Bir elmanın sofraya gelişi. Çiftçi yetiştirdi, kamyon taşıdı, manav sattı, elma sofrana geldi. Hepsine teşekkür etmek güzeldir, ama hepsi birer kurye. Asıl Veren Allah’tır; Elhamdülillah demek de bunu kabul etmektir.", "tur": "akis", "baslik": "Bir elmanın yolculuğu", "adimlar": [{"ad": "Çiftçi yetiştirdi", "simge": "agac"}, {"ad": "Kamyon taşıdı", "simge": "kamyon"}, {"ad": "Manav sattı", "simge": "dukkan"}, {"ad": "Elma sofrana geldi", "simge": "elma"}, {"ad": "Asıl Veren: Allah. “Elhamdülillah”", "simge": "nur"}], "alt": "Sebeplere teşekkür güzeldir; ama hepsi kurye."},
      metin: [
        'Hem şükür içinde sâfî bir îmân var, hàlis bir tevhid bulunur. Çünkü bir elmayı yiyen ve “Elhamdülillâh” diyen adam, o şükür ile ilân eder ki; “O elma doğrudan doğruya dest-i Kudretin ((~kudret elinin)) yâdigârı ((~hatırası, eseri)) ve doğrudan doğruya hazine-i Rahmetin ((~rahmet hazinesinin)) hediyesidir” demesi ile ve îtikat etmesi ile, her şeyi – cüz’î ((~küçük)) olsun, küllî ((~büyük)) olsun – O’nun dest-i kudretine ((~kudret eline)) teslîm ediyor. Ve her şeyde Rahmetin cilvesini ((~görünüşünü)) bilir. Hakîki bir îmânı ve hàlis bir tevhidi, şükür ile beyân ediyor.',
      ],
      aciklama: [
        'Yemekten sonra alışkanlıkla söylediğimiz “Elhamdülillah” aslında bir iman beyanıdır. Elmayı yiyip hamd eden, “bu elma doğrudan Allah’ın kudretinden, rahmet hazinesinden bir hediye” demiş olur.',
        'Bunu bir elmada söyleyebilen, küçük büyük her şeyde aynı eli görmeyi öğrenir. Tevhid budur: her şeyin tek kaynaktan geldiğini kalben bilmek.',
      ],
      ornek: [
        'Kapınız çalınıyor; kurye bir paket getirmiş. İçinden annenizin elleriyle ördüğü bir kazak çıkıyor. Kuryeye “sağ olun” dersiniz, güzel olan da budur. Ama kazağın içindeki sevgi kuryeden değil, annenizden gelir. Elmayı da çiftçi yetiştirdi, kamyon taşıdı, manav sattı; onlara teşekkür etmek güzeldir. Peygamberimiz de “İnsanlara teşekkür etmeyen Allah’a şükretmiş olmaz” buyurmuş (Ebû Dâvûd, Tirmizî). Ama hepsi kurye; gönderen Allah.',
        'Bir çocuk babasının aldığı dondurmayı yerken “babam aldı” der; satıcıyı, dondurma makinesini düşünmez. Mümin de nimeti yerken arada duran sebepleri bilir ama asıl Veren’i unutmaz. Günde belki yüz kere söylediğimiz o küçük kelime, her seferinde tazelediğimiz bir iman cümlesidir.',
      ],
      pekistir: {
        mesaj: 'Şükürde halis iman ve tevhid var: elmayı yiyip “Elhamdülillah” diyen, onun doğrudan Allah’ın kudretinden ve rahmet hazinesinden bir hediye olduğunu ilan eder.',
        anahtar: ['sâfî iman', 'hàlis tevhid', 'dest-i Kudretin yâdigârı', 'hazine-i Rahmetin hediyesi'],
        kisa: 'Paketi kurye getirdi, gönderen anne.',
        bosluk: [
          { cumle: 'Hem şükür içinde sâfî bir îmân var, hàlis bir {{tevhid}} bulunur.', yanlis: ['tesadüf', 'tereddüt'] },
        ],
        soru: [
          { s: 'Elmayı yiyip “Elhamdülillah” diyen kişi neyi ilan etmiş olur?', sec: ['Karnının doyduğunu', 'Elmanın doğrudan Allah’ın kudretinin eseri ve rahmetinin hediyesi olduğunu', 'Elmanın tatlı olduğunu'], dogru: 1, not: 'Şükür, her şeyi Allah’ın kudretine teslim eden bir tevhid beyanıdır.' },
        ],
      },
    },
    {
      baslik: 'Elmas mı, kömür mü?',
      mecitNotu: [
        "Elmas ile kömür aynı maddedendir; ikisi de karbondur. Fark, atomların dizilişindedir. Biri dünyanın en kıymetli taşı, öbürü sobada yanan bir yakıt. Üstad’ın benzetmesi ne kadar yerinde! Aynı nimet; şükürle dizilince elmas, şükürsüz kalınca kömür.",
        "Üstad burada yemeğin yolculuğunu da anlatıyor: Özü, yani manevi kısmı yüce makamlara gider; posası aslına, toprağa döner. Şükreden için yemek bitmiyor, şekil değiştiriyor: Dünyada bir lokma, âhirette bir meyve.",
        "Şükürsüzün hâli ise şu: Lezzet biter, geriye “bitti” hüznü kalır. Bunu hepimiz yaşarız; en sevdiğimiz tatlının son lokmasında içimizde bir burukluk olur. Şükreden için o burukluk yoktur, çünkü o lokmanın değil, lokmayı Gönderen’in peşindedir; O’nun rahmeti ise hiç bitmez."
      ],
      sekil: {"anlatim": "Şekle bakalım. Aynı nimet, iki farklı son. Şükürle yenirse nur olur, Cennet meyvesi olur; özü yüce bir makama gider, lezzeti kalıcı olur, elmas gibi değerlenir. Şükürsüz yenirse elem ve teessüf bırakır; sonu artık olur, lezzeti geçicidir, kömür gibi kararır. Nimet aynı; elmas mı kömür mü olacağını şükür belirliyor.", "tur": "ikiyan", "baslik": "Aynı nimet, iki son", "solBaslik": "Şükürle", "sagBaslik": "Şükürsüz", "satirlar": [["Nur, Cennet meyvesi", "Elem ve teessüf"], ["Özü yüce makama gider", "Sonu artık olur"], ["Kalıcı lezzet", "Geçici lezzet"], ["Elmas", "Kömür"]], "solSimge": "elmas", "sagSimge": "komur"},
      metin: [
        'İnsan-ı gâfil ((~gafil insan)), küfran-ı nîmet ((nimete nankörlük)) ile ne derece hasârete ((~zarara)) düştüğünü, çok cihetlerden yalnız bir vechini ((~yönünü)) söyleyeceğiz. Şöyle ki:',
        'Lezzetli bir nîmeti insan yese, eğer şükür etse; o yediği nîmet, o şükür vâsıtasıyla bir nur olur, uhrevî ((~âhirete ait)) bir meyve-i Cennet olur. Verdiği lezzet ile Cenâb-ı Hakk’ın iltifat-ı rahmetinin ((~rahmetle ilgisinin)) eseri olduğunu düşünmekle, büyük ve dâimî bir lezzet ve zevk veriyor. Bu gibi manevî lübbleri ((özleri)) ve hülâsaları ((~özetleri)) ve manevî maddeleri ulvî ((~yüce)) makamlara gönderip, maddî ve tüflî (posa) ve kışrî – yani vazifesini bitiren ve lüzumsuz kalan – maddeleri füzûlât ((~artık)) olup, aslına, yani anâsıra ((~temel unsurlara)) inkılâp etmeye ((~dönüşmeye)) gidiyor.',
        'Eğer şükür etmezse; o muvakkat ((~geçici)) lezzet, zevâl ile ((~yok olunca)) bir elem ve teessüf ((~acı ve üzüntü)) bırakır ve kendisi dahi kazûrat ((~pislik)) olur. Elmas mâhiyetindeki nîmet, kömüre kalbolur ((~dönüşür)).',
        'Şükür ile zâil ((~geçici)) rızıklar; dâimî lezzetler, bâkî meyveler verir.',
        'Şükürsüz nîmet, en güzel bir sûretten çirkin bir sûrete döner. Çünkü o gâfile göre rızkın âkıbeti ((~sonu)), muvakkat ((~geçici)) bir lezzetten sonra, füzûlâttır ((~artıktır)).',
      ],
      aciklama: [
        'Aynı lokma iki kişide iki ayrı şey olur. Şükürle yiyen için nimet bir nura, âhirette bir Cennet meyvesine dönüşür; özü yukarı gider, posası toprağa döner.',
        'Şükürsüz yiyen için tat bitince geriye “bitti” hüznü kalır, lokma da artığa döner. Üstad’ın benzetmesiyle: elmas kıymetindeki nimet kömüre dönüşür.',
      ],
      ornek: [
        'Elmas da kömür de aynı maddeden, karbondan yapılmıştır. Biri parmakta parlar, öbürü eli kirletir. Fark maddede değil, dizilişte. Nimet de öyle: aynı elma, aynı tabak. Şükürle yenince elmas, şükürsüz yenince kömür.',
        'Çocukluğumuzdan kalan bazı yemekleri hâlâ hatırlarız: bayram sabahı annemizin yaptığı börek, dedemizin bahçesinden koparıp verdiği ilk erik. Tadı hâlâ damağımızdadır, çünkü onları fark ederek, sevinerek yedik. Geçen salı ne yediğimizi ise hatırlamayız. Şükürle yenen nimetin izi kalır; şükürsüz yenen lokma birkaç dakikalık bir tat bırakıp gider.',
      ],
      pekistir: {
        mesaj: 'Şükürle yenen nimet nur ve Cennet meyvesi olur, kalıcı lezzet bırakır. Şükürsüz yenen nimet elem bırakır, elmas iken kömüre dönüşür.',
        anahtar: ['küfran-ı nîmet', 'meyve-i Cennet', 'elem ve teessüf', 'elmas → kömür'],
        kisa: 'Elmas da kömür de karbondur; fark dizilişte.',
        bosluk: [
          { cumle: 'Elmas mâhiyetindeki nîmet, {{kömüre}} kalbolur.', yanlis: ['altına', 'toprağa'] },
        ],
        soru: [
          { s: 'Şükürle yenen nimetin “özü” nereye gider?', sec: ['Hiçbir yere, tamamen kaybolur', 'Yüce makamlara; posası ise toprağa döner', 'Sadece mideye'], dogru: 1, not: 'Manevi öz ve hülâsalar yukarı gider, maddi posa aslına döner.' },
        ],
      },
    },
    {
      baslik: 'Şükür insanı yükseltir',
      mecitNotu: [
        "Ahsen-i takvîm ve esfel-i sâfilîn, Tîn Sûresi’nden: “Biz insanı en güzel biçimde yarattık. Sonra onu aşağıların en aşağısına indirdik. Ancak iman edip salih amel işleyenler müstesna.” (Tîn 4-6) Üstad bu iki uç arasındaki köprünün şükür olduğunu söylüyor.",
        "İnsan neden bu kadar muhtaç? Bir hayvan otla, suyla yetinir. İnsanın ise hem midesi, hem gözü, hem kulağı, hem aklı, hem kalbi, hem ruhu ayrı ayrı rızık ister. Üstad’a göre bu ihtiyaçların çokluğu bir eksiklik değil, bir genişliktir: Allah’ın isimlerini tanıyacak bir ayna olabilmek için. Acıkınca Rezzâk’ı, hastalanınca Şâfî’yi tanırız; her ihtiyaç bir ismi tanıtan bir kapıdır.",
        "Bir de şu uyarı var: Kur’an “Kullarımdan şükredenler azdır” buyurur. (Sebe 13) Şeytan da “Onların çoğunu şükredici bulmayacaksın” demişti. (A’râf 17) Yani şükür, şeytanın en çok saldırdığı yerdir. Şükredenlerin azınlıkta olması, onların kıymetli olduğunu gösterir."
      ],
      sekil: {"anlatim": "Şekle bakalım. İnsanın asansörü. Aynı bina, aynı insan; ama iki düğme var. Şükürsüz düğmeye basan bodruma iner. Şükürle düğmesine basan en üst kata çıkar. İnsanın çok ihtiyacı, onu nimetin Sahibine bağlayan bir kapıdır.", "tur": "yol", "baslik": "İnsanın asansörü", "adimlar": [{"ad": "İnsan", "simge": "insan"}], "dallar": [{"simge": "asagi", "ad": "Şükürsüz", "not": "Bodruma iner", "ton": "soluk"}, {"simge": "yukari", "ad": "Şükürle", "not": "En üst kata çıkar", "ton": "parlak"}], "alt": "Yukarı çıkaran düğmenin adı: şükür."},
      metin: [
        'Evet rızkın aşka lâyık bir sûreti var; o da, şükür ile o sûret görünür. Yoksa ehl-i gaflet ((~gafiller)) ve dalâletin ((~sapkınların)) rızka aşkları, bir hayvanlıktır. Daha buna göre kıyâs et ki, ehl-i dalâlet ve gaflet ne derece hasâret ((~zarar)) ediyorlar…',
        'Envâ-ı zîhayat ((~canlı türleri)) içinde en ziyâde rızkın envâına ((~çeşitlerine)) muhtaç, insandır. Cenâb-ı Hak insanı bütün esmâsına ((~isimlerine)) câmi’ ((~hepsini toplayan)) bir âyine ((~ayna)) ve bütün rahmetinin hazinelerinin müddeharâtını ((saklı birikimlerini)) tartacak, tanıyacak cihâzâta ((~cihazlara)) mâlik ((~sahip)) bir mûcize-i kudret ve bütün esmâsının cilvelerini ((~yansımalarını)), sanatlarının inceliklerini mîzana ((~teraziye)) çekecek âletleri hâvî ((~taşıyan)) bir halife-i arz ((~yeryüzü halifesi)) sûretinde halketmiştir ((~yaratmıştır)). Onun için hadsiz bir ihtiyaç verip, maddî ve manevî rızkın hadsiz envâına muhtaç etmiştir. İnsanı, bu câmiiyete ((~kapsamlılığa)) göre en âlâ bir mevki olan ahsen-i takvîme ((en güzel yaratılış makamına)) çıkarmak vâsıtası, şükürdür. Şükür olmazsa, esfel-i sâfilîne ((aşağıların en aşağısına)) düşer, bir zulm-ü azîmi ((~büyük bir zulmü)) irtikap eder ((~işler)).',
      ],
      aciklama: [
        'Rızkın sevilmeye lâyık güzel bir yüzü var, ama o yüz ancak şükürle görünür. Şükürsüz bir yemek sevgisi, hayvanın yemeğe duyduğu iştahtan farksızdır.',
        'Canlılar içinde rızka en çok muhtaç olan insandır; çünkü Allah onu bütün isimlerini yansıtan bir ayna, nimet hazinelerini tartacak aletlerle donatılmış bir yeryüzü halifesi olarak yaratmış. Bu geniş ihtiyacı en güzel makama çıkaran şükürdür; şükür yoksa insan en aşağıya düşer.',
      ],
      ornek: [
        'Yeni doğmuş bir bebeğe bakın: yemeğe, sıcaklığa, kucağa, sevgiye, her şeye muhtaç. Bir kuzu doğar doğmaz ayağa kalkar, ama insan yavrusu yıllarca bakıma ihtiyaç duyar. Bu kadar çok ihtiyaç bir eksiklik değil; insanı nimetin Sahibine bağlayan bir kapı.',
        'Bir binanın asansörünü düşünün: aynı bina, aynı insan. Bir düğmeye basarsınız, en üst kata çıkarsınız; öbürüne basarsınız, bodruma inersiniz. İnsanın asansöründe de iki düğme var; yukarı çıkaranın adı şükür.',
      ],
      pekistir: {
        mesaj: 'Rızkın sevilmeye lâyık yüzü şükürle görünür. Rızka en çok muhtaç olan insandır; bu ihtiyacı en güzel makama çıkaran şükürdür. Şükür olmazsa insan en aşağıya düşer.',
        anahtar: ['aşka lâyık sûret', 'en muhtaç: insan', 'ahsen-i takvîm', 'esfel-i sâfilîn'],
        kisa: 'Asansörün iki düğmesi: biri yukarı, biri aşağı.',
        bosluk: [
          { cumle: 'İnsanı en âlâ bir mevki olan ahsen-i takvîme çıkarmak vâsıtası, {{şükürdür}}.', yanlis: ['servettir', 'şöhrettir'] },
        ],
        soru: [
          { s: 'Canlılar içinde rızkın çeşitlerine en çok muhtaç olan hangisidir?', sec: ['Fil', 'İnsan', 'Karınca'], dogru: 1, not: 'İnsan bütün isimlerin aynası olarak yaratıldığı için sayısız maddi ve manevi rızka muhtaçtır.' },
        ],
      },
    },
    {
      baslik: 'Kulluk yolunun dört esası',
      mecitNotu: [
        "Bu dört şeyi bir misalle anlatalım: Küçük bir çocuk düşünün. Kendi başına bir şey yapamaz (acz). Her şeye muhtaçtır (fakr). Annesini görünce koşar (şevk). Annesinin verdiğine sevinir, sarılır (şükür). İşte bu çocuk annesinin en çok sevdiği hâldedir. Kul da Rabbinin karşısında bu dört hâlle sevilmeye lâyık olur.",
        "Dikkat edin, acz ve fakr insanı karamsar etmez, çünkü arkasından şevk ve şükür geliyor. Gücüm yetmiyor ama güçlü bir Rabbim var; muhtacım ama zengin bir Rabbim var. Bu bilinç insana huzur verir.",
        "Üstad Yirmi Altıncı Söz’ün sonunda da kulluk yolunu benzer adımlarla anlatır: acz, fakr, şefkat ve tefekkür. Merak eden arkadaşlara orayı da okumalarını tavsiye edebiliriz."
      ],
      sekil: {"anlatim": "Şekle bakalım. Kulluk yolunun dört basamağı. Birincisi acz: gücüm yetmez demek. İkincisi fakr: her şeye muhtacım demek. Üçüncüsü şevk: O’na koşarım demek. Dördüncüsü ve en büyüğü şükür. Acizliğini ve muhtaçlığını bilen, şevkle Rabbine koşar ve şükrün tepesine çıkar.", "tur": "basamak", "baslik": "Kulluk yolunun dört esası", "basamaklar": [{"ad": "Acz", "not": "gücüm yetmez", "simge": "eller"}, {"ad": "Fakr", "not": "her şeye muhtacım", "simge": "kase"}, {"ad": "Şevk", "not": "O’na koşarım", "simge": "alev"}, {"ad": "Şükür", "not": "en büyük esas", "simge": "nur"}]},
      metin: [
        'Elhâsıl ((~kısacası)): En âlâ ve en yüksek tarîk olan tarîk-ı ubûdiyet ((~kulluk yolu)) ve mahbûbiyetin ((~Allah’ın sevgisine erme yolunun)) dört esâsından en büyük esâsı şükürdür ki, o dört esâs şöyle tâbir edilmiş ((~ifade edilmiş)):',
        '“Der tarîk-ı acz-mendî ((~acizlik yolunda)) lâzım âmed çâr-çîz ((dört şey gereklidir)):',
        'Acz-i mutlak ((~tam acizlik)), fakr-ı mutlak ((~tam fakirlik)), şevk-i mutlak ((~tam şevk)), şükr-ü mutlak ((~tam şükür)) ey azîz!”',
      ],
      aciklama: [
        'Üstad bütün bahsi dört kelimede topluyor. Kulluk ve sevilme yolunun dört esası: gücünün yetmediğini bilmek (acz), her şeyde muhtaç olduğunu bilmek (fakr), O’na koşmak (şevk) ve verdiklerine şükretmek. Dördünün en büyüğü şükür.',
      ],
      ornek: [
        'Küçük bir çocuğun babasına karşı hâlini düşünün; elbette bir benzetme, sadece anlamak için. Kavanozun kapağını açamaz: “Ben yapamıyorum” der (acz). “Baba, sen aç” der (fakr). Babası kapıdan girince koşup boynuna atılır (şevk). Kapak açılınca da “sağ ol babacığım” der (şükür). Babayı en çok sevindiren o son cümledir.',
        'Kulun Rabbine karşı hâli de bu dört basamaktan geçer: gücümüzün yetmediğini görmek, her nefeste muhtaç olduğumuzu bilmek, O’na yönelmek ve her nimete “Elhamdülillah” demek.',
      ],
      pekistir: {
        mesaj: 'Kulluk ve sevilme yolunun dört esası: acz, fakr, şevk ve şükür. Bunların en büyüğü şükürdür.',
        anahtar: ['tarîk-ı ubûdiyet', 'acz, fakr, şevk, şükür', 'en büyük esas: şükür'],
        kisa: 'Kavanozu açamayan çocuğun “sağ ol babacığım” demesi.',
        bosluk: [
          { cumle: 'Tarîk-ı ubûdiyet ve mahbûbiyetin dört esâsından en büyük esâsı {{şükürdür}}.', yanlis: ['acizdir', 'şevktir'] },
        ],
        soru: [
          { s: 'Hangisi kulluk yolunun dört esasından biri değildir?', sec: ['Acz-i mutlak', 'Gınâ-yı mutlak', 'Şevk-i mutlak'], dogru: 1, not: 'Dört esas: acz, fakr, şevk, şükür. Gına (kendini muhtaç görmemek) bu yolun tersidir.' },
        ],
      },
    },
    {
      baslik: 'Kapanış duaları',
      mecitNotu: [
        "Risale “Allah’ım, bizi şükredenlerden eyle” duasıyla bitiyor. Bu bize Hz. Süleyman’ın duasını hatırlatır: “Rabbim! Bana ve anne babama verdiğin nimete şükretmemi ilham et.” (Neml 19) Aynı dua Ahkâf Sûresi’nde de geçer. (Ahkâf 15) Şükür bile Allah’ın bir ikramıdır; onu da O’ndan isteriz.",
        "Salâvatta Efendimiz “seyyidü’ş-şâkirîn”, yani şükredenlerin efendisi diye anılıyor. Ayakları şişinceye kadar namaz kılıp “Şükreden bir kul olmayayım mı?” diyen O’dur.",
        "Sohbeti bitirirken bir görev verebiliriz: Bu hafta her yemekte bir an durup, o yemeğin sofraya gelinceye kadar geçtiği yolu düşünmek ve öyle “Elhamdülillah” demek. Gelecek hafta kim neler fark etti, birlikte konuşuruz inşallah."
      ],
      metin: [
        'اَللّٰهُمَّ اجْعَلْنَا مِنَ الشَّاكِر۪ينَ بِرَحْمَتِكَ يَا اَرْحَمَ الرَّاحِم۪ينَ ((“Allah’ım, rahmetinle bizi şükredenlerden eyle, ey merhametlilerin en merhametlisi.”))',
        'سُبْحَانَكَ لَا عِلْمَ لَنَٓا اِلَّا مَا عَلَّمْتَنَٓا اِنَّكَ اَنْتَ الْعَل۪يمُ الْحَك۪يمُ ((“Seni tenzih ederiz, bize öğrettiğinden başka bilgimiz yok; şüphesiz Sen her şeyi bilensin, hikmet sahibisin.” Bakara 32))',
        'اَللّٰهُمَّ صَلِّ وَسَلِّمْ عَلٰى سَيِّدِنَا مُحَمَّدٍ سَيِّدِ الشَّاكِر۪ينَ وَالْحَامِد۪ينَ وَعَلٰى اٰلِهِ وَصَحْبِهِ اَجْمَع۪ينَ اٰم۪ينَ ((“Allah’ım, şükredenlerin ve hamd edenlerin efendisi olan efendimiz Muhammed’e, âline ve ashabına salât ve selâm eyle. Âmin.”))',
        'وَاٰخِرُ دَعْوٰيهُمْ اَنِ الْحَمْدُ لِلّٰهِ رَبِّ الْعَالَم۪ينَ ((“Onların dualarının sonu da: Hamd âlemlerin Rabbi Allah’adır.” Yûnus 10))',
      ],
      aciklama: [
        'Risale, bizi şükredenlerden kılması için bir duayla ve Peygamberimize, “şükredenlerin efendisi”ne salâtla biter. Son cümle, âhiret ehlinin son sözünü hatırlatır: hamd âlemlerin Rabbine.',
      ],
    },
  ],
});
