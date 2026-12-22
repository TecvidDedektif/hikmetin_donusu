# Fethu'r-Rabbânî 4., 5. ve 6. meclis: ders dosyalarını üretir
# Kullanım: python3 yap_d4_6.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Geylânî – Fethu’r-Rabbânî'
KITAP = 'el-Fethu’r-Rabbânî'
BASKI = 'Arapça aslı: thk. es-Sâyih – Vehbe, Kahire'
KILIT_NOT = 'Mecit kardeşin Geylânî hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
KAYNAK_ORTAK = [
    'Abdülkâdir Geylânî, el-Fethu’r-Rabbânî ve’l-Feyzu’r-Rahmânî (thk. Ahmed Abdurrahîm es-Sâyih – Tevfîk Ali Vehbe, Mektebetü’s-Sekâfeti’d-Dîniyye, Kahire). Arapça dijital metin: el-Mektebetü’ş-Şâmile, kitap no. 33136. Metin, Arapça aslından bizim yaptığımız sade bir çeviridir; anlaşılması zor birkaç yer kısaltılmıştır.',
    'Âyet mealleri de bizim çevirimizdir. Hadislerde sadece sahih ve sağlam olanlar, kitap adıyla verildi; sahih kaynaklarda bulunmayan rivayetler metne alınmadı.',
]

# ------------------------------------------------------------------
D4 = {
 "id": "fethur-rabbani-4",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Fethu’r-Rabbânî 4: Tövbe Kapısı Açıkken",
 "ozet": "Geylânî’nin dördüncü meclisi: “Hayat kapısı açıkken fırsatı değerlendirin.” Bozduğunu yap, kirlettiğini yıka. Peşin cennet ve vaat edilen cennet, kalbe gelen düşünceler, “Sen körsün, seni yönlendirecek birini ara” ve tövbede sebat.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "إِنَّ عِبَادِي لَيْسَ لَكَ عَلَيْهِمْ سُلْطَانٌ": "İnne ibâdî leyse leke aleyhim sultân."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geylânî’nin dördüncü meclisindeyiz. Bu sohbeti 545 yılı Şevvâl ayının onuncu günü, bir Pazar sabahı ribatta, yani talebelerinin kaldığı tekkede yapmış. Önceki mecliste “Zenginliği temenni etme” demişti.",
    "Bu meclisin konusu tövbe. Ama Şeyh tövbeyi bir kapı olarak anlatıyor: Hayat kapısı, tövbe kapısı, dua kapısı, salihlerle beraber olma kapısı… Hepsi şu an açık ve hepsi bir gün kapanacak.",
    "Sonra peşin cennet ile vaat edilen cenneti, Allah’a giden yolda bir rehberin gerekliliğini, kalbe gelen düşünceleri ve tövbede sebat etmeyi anlatıyor. Meclis, “Rabbenâ âtinâ” duasıyla bitiyor.",
    "Metin yine Arapça aslından yaptığımız sade bir çeviridir. Anlaşılması zor birkaç yeri kısalttık; sahih kaynaklarda bulunmayan rivayetleri almadık, yerlerine not düştük."
  ]},
  {"baslik": "Kapılar açıkken", "metin": [
    "Şeyh, Pazar sabahı ribatta şöyle buyurdu:",
    "Ey kavim! Hayat kapısı açık olduğu sürece onu fırsat bilin; yakında üzerinize kapanacak. Güç yetirebildiğiniz sürece hayırlı işleri fırsat bilin. Tövbe kapısı size açıkken onu ganimet bilin ve içinden girin. Dua kapısını ganimet bilin; size açıktır. Salih kardeşlerinizin arasına karışma kapısını ganimet bilin; o da size açıktır.",
    "Ey kavim! Yıktığınızı yapın, kirlettiğinizi yıkayın, bozduğunuzu düzeltin, bulandırdığınızı durultun, aldığınızı geri verin. Kaçtığınız yerden Mevlânıza geri dönün.",
    "Ey oğul! Tembellik etme; tembel her zaman mahrum kalır, pişmanlık da boynuna geçmiş bir ip gibi onu bırakmaz. Amellerini güzel yap; Hak Teâlâ sana dünyayı da âhireti de cömertçe vermiştir."
  ], "aciklama": [
    "Geylânî’nin bu meclise başlarken naklettiği rivayetin senedi sağlam değildir; ama söylediği mana, sahih hadislerde açıkça vardır. Peygamber Efendimiz şöyle buyurmuştur: “İki nimet vardır ki insanların çoğu onlarda aldanmıştır: sağlık ve boş vakit.” (Buhârî)",
    "Abdullah b. Ömer de Efendimiz’den şu tavsiyeyi almış ve ardından şöyle demiştir: “Akşama erdiğinde sabahı bekleme, sabaha erdiğinde akşamı bekleme. Sağlığından hastalığın için, hayatından da ölümün için bir pay al.” (Buhârî)",
    "Şeyh’in beş fiili çok güzel bir tövbe tarifi: yık-yap, kirlet-yıka, boz-düzelt, bulandır-durult, al-geri ver. Yani tövbe sadece “Pişmanım” demek değildir; bozduğunu onarmaktır. Bir kul hakkı varsa geri vermek, bir kalp kırıldıysa gönül almaktır.",
    "“Kaçtığınız yerden Mevlânıza dönün” sözü de çok derin: Günah işleyen insan, efendisinden kaçmış bir köle gibidir. Tövbe ise kapıyı çalıp “Geri döndüm” demektir. Ve bu kapı, ölüm gelinceye kadar açıktır."
  ], "ornek": [
    "Bir dükkânın kepenginin yarıya kadar indiğini düşünün. İçeride biri var; dışarıdan biri “Çabuk, kapanıyor!” diye sesleniyor. Geylânî bize o sesi duyuruyor: Hayatın kepengi iniyor; tövbe, dua ve iyilik için daha zamanımız var.",
    "Bir genç, yıllar önce bir arkadaşından borç almış ve unutmuş. Bir sohbette “Aldığınızı geri verin” cümlesini duyuyor, o akşam arkadaşını arıyor. Geylânî’nin tövbesi budur: Sadece gözyaşı değil, bir telefon, bir ödeme, bir helallik."
  ]},
  {"baslik": "Ekim zamanı", "metin": [
    "Ey oğul! Dua ağını kur ve rızaya dön. Dilinle dua edip kalbinle itiraz etme.",
    "Kıyamet günü insan, dünyada yaptığı hayrı ve şerri hatırlar. Ama oradaki pişmanlık fayda vermez, oradaki hatırlamak da fayda vermez. Asıl iş, ölümden önce, bugün hatırlamaktır. İnsanlar hasat yaparken toprağı sürmeyi ve tohum ekmeyi hatırlamak fayda vermez.",
    "Ölüm sana gelince uyanırsın; ama uyanmanın fayda vermediği bir vakitte. Allah’ım! Bizi Senden gafil olanların ve Seni tanımayanların uykusundan uyandır. Âmin.",
    "Ey kavim! Allah’tan gerçek bir hayâ ile utanın. Gafil olmayın; zamanınız boşa gidiyor. Yemeyeceğiniz şeyleri toplamakla, ulaşamayacağınız şeyleri ummakla, oturmayacağınız binaları yapmakla meşgul oldunuz. Bunların hepsi sizi Rabbinizin huzurundan perdeliyor."
  ], "aciklama": [
    "Geylânî burada “Dünya âhiretin tarlasıdır” sözünü naklediyor. Bu söz çok meşhurdur ama hadis olarak sağlam bir kaynağı yoktur; büyüklerin bir sözü olarak bilinir. Manası ise Kur’ân’da vardır: “Kim âhiret ekinini isterse onun ekinini artırırız. Kim de dünya ekinini isterse ona ondan veririz; ama âhirette bir payı olmaz.” (Şûrâ, 20)",
    "Hasat zamanı tohum ekmeyi hatırlamak… Bu benzetme her çiftçinin bildiği bir gerçeği anlatıyor: Ekmediğin yerden biçemezsin. Kıyamet hasat günüdür; ekim zamanı ise şimdidir.",
    "“Dilinle dua edip kalbinle itiraz etme” cümlesi de üzerinde durulacak bir cümle. Bazen dua ederiz ama içimizden “Zaten olmaz” deriz, ya da Allah’ın takdirine kızarak dua ederiz. Geylânî diyor ki: Duayı rızayla birleştir. İste, ama gelen her cevaba razı ol.",
    "Yemeyeceğimiz şeyleri toplamak, oturmayacağımız binaları yapmak… Bu cümle, Peygamber Efendimiz’in şu sözünü hatırlatıyor: “Âdemoğlu ‘Malım, malım’ der. Ey Âdemoğlu! Senin malından sana kalan, yiyip tükettiğin, giyip eskittiğin ya da sadaka olarak verip önden gönderdiğinden başka ne var?” (Müslim)"
  ], "ornek": [
    "Bir çiftçi bahar geldiğinde “Daha vakit var” diyerek tarlasını sürmüyor. Yaz gelince komşularının tarlaları buğdayla dolu, onunki ise dikenle. O zaman “Keşke ekseydim” demesi bir işe yaramaz. Geylânî bize bahardayken sesleniyor.",
    "Birinin bütün ömrünü bir ev için çalışarak geçirdiğini düşünün. Ev bitiyor, eşyalar yerleşiyor ve o, ilk yılında vefat ediyor. Evinde torunları oturuyor. “Oturmayacağınız binaları yapıyorsunuz” cümlesi, böyle hikâyeleri hepimize hatırlatır."
  ]},
  {"baslik": "Peşin cennet", "metin": [
    "Allah’ın zikri, ârif olanların kalplerinde çadırını kurar ve onları kuşatır; onlara, anılan her şeyi unutturur. Bu tamam olunca cennet onların barınağıdır: Peşin cennet ve vaat edilen cennet.",
    "Dünyadaki peşin cennet şudur: Kazaya rıza, kalbin Allah’a yakınlığı, O’na yalvarması ve kalp ile O’nun arasındaki perdenin kalkması. Bu kalp, bütün hâllerinde, keyfiyet ve benzetme olmaksızın Hak ile başbaşa olur. Allah Teâlâ buyurur: “O’nun benzeri hiçbir şey yoktur. O, işitendir, görendir.” (Şûrâ, 11)",
    "Vaat edilen cennet ise, Allah’ın müminlere vaat ettiği cennet ve perde olmaksızın O’nun cemâlini görmektir. Şüphesiz hayrın hepsi Allah katındadır; şer de O’ndan başkasındadır. Hayır O’na yönelmekte, şer de O’ndan yüz çevirmektedir.",
    "Karşılığını istediğin her amel senindir; Allah için yaptığın her amel ise O’nundur. Bir amel işleyip karşılık istersen, karşılığın bir mahlûk olur. Allah’ın rızası için işlersen, karşılığın O’na yakınlık ve O’nu görmek olur. Nimeti değil, nimeti vereni iste. Evden önce komşuyu iste. O, her şeyden önce var olan, her şeyi var eden ve her şeyden sonra var olacak olandır."
  ], "aciklama": [
    "“Peşin cennet” ifadesi bu meclisin en güzel ifadelerinden biri. Geylânî diyor ki: Cennet sadece ölümden sonra değil; kalbi Allah’la huzur bulan insan, dünyada da bir cennette yaşar. Bu cennetin adı rızadır.",
    "Ama hemen bir uyarı yapıyor: “Keyfiyet ve benzetme olmaksızın.” Yani Allah’a yakınlık, bir mekân yakınlığı değildir. Allah hiçbir şeye benzemez. Kalbin O’na yakınlığı, O’nu anması, O’na güvenmesi ve O’nunla huzur bulmasıdır.",
    "“Evden önce komşu” sözü Arapların meşhur bir sözüdür: Ev almadan önce komşuya bak. Geylânî bunu cennete uyguluyor: Cennetin kendisinden önce, cennette Kime komşu olacağını iste. Hz. Âsiye de Firavun’un sarayında şöyle dua etmişti: “Rabbim! Bana katında, cennette bir ev yap.” (Tahrîm, 11) Önce “katında”, sonra “ev”.",
    "Cennette müminlerin Rablerini göreceği sahih hadislerle sabittir: “Siz Rabbinizi, şu ayı gördüğünüz gibi göreceksiniz; onu görmekte birbirinizi sıkıştırmazsınız.” (Buhârî, Müslim)"
  ], "ornek": [
    "İki kişi aynı hastanede, aynı hastalıkla yatıyor. Biri sürekli şikâyet ediyor, öbürü “Elhamdülillah, Rabbim bunda da bir hayır yazmıştır” diyor. Aynı odada, biri bir azabın içinde, öbürü bir huzurun içinde. Geylânî’nin “peşin cenneti” işte o huzurdur.",
    "Bir çocuk, babasının hediyesini alınca hediyeye koşar, babasını unutur. Biraz büyüyünce hediyeden çok babasının sevgisine sevinir. Geylânî diyor ki: Nimeti değil, nimeti vereni iste."
  ]},
  {"baslik": "Sen körsün, bir rehber ara", "metin": [
    "Ölümü anmaya, âfetlere sabretmeye ve her hâlde Allah’a tevekkül etmeye sarıl. Bu üç haslet sende tamam olursa, ölümü anmakla zühdün sahih olur; sabırla Rabbinden istediğine erişirsin; tevekkülle de eşyalar kalbinden çıkar ve kalbin Rabbine bağlanır. Rahatlık her yandan gelir; Mevlân seni altı yönünden korur. Böylece Allah’ın hakkında şöyle buyurduğu kişilerden olursun: “Benim kullarım üzerinde senin hiçbir gücün yoktur.” (Hicr, 42)",
    "إِنَّ عِبَادِي لَيْسَ لَكَ عَلَيْهِمْ سُلْطَانٌ ((“Benim kullarım üzerinde senin hiçbir gücün yoktur.” Hicr, 42))",
    "Sen körsün; seni yönlendirecek birini ara. Cahilsin; sana öğretecek birini ara. Onu bulunca ona tutun, sözünü ve görüşünü kabul et ve onunla doğru yolu bul. Yola varınca orada otur, onu iyice tanıyıncaya kadar. O zaman her yolunu kaybeden sana sığınır.",
    "Hâlini her zaman gizli tut; olgunlaşıncaya ve kalbin Rabbine ulaşıncaya kadar böyle devam et. Aksi hâlde akıllı ol; hevese kapılma."
  ], "aciklama": [
    "Geylânî üç şey tavsiye ediyor: ölümü anmak, belaya sabretmek ve her hâlde tevekkül. Bunların meyvelerini de sayıyor: Ölümü anmak dünyaya bağlanmayı keser; sabır, istenene ulaştırır; tevekkül de kalbi eşyadan kurtarıp Allah’a bağlar.",
    "Hicr sûresindeki âyet, Allah’ın şeytana söylediği bir sözdür: İhlâslı kullarım üzerinde senin bir gücün yoktur. Yani şeytandan korunmanın yolu, ihlâslı bir kul olmaktır. Geylânî bunu şöyle açıklıyor: “İnsanlara amellerinde gösteriş yapmayan tevhid ehli ve ihlâslı kullar üzerinde şeytanın ne gücü olabilir?”",
    "“Sen körsün, bir rehber ara” cümlesi, bilmediğimiz bir yolda tek başımıza yürümememiz gerektiğini anlatıyor. Kur’ân da şöyle buyurur: “Bilmiyorsanız, bilenlere sorun.” (Nahl, 43) Bir hastalığımızda doktora, bir hukuk meselemizde avukata gideriz; kalbimizin ve dinimizin yolunda da bilen birine danışmak gerekir.",
    "Ama dikkat edelim: Geylânî rehbere “körü körüne” değil, “onunla doğru yolu bulmak” için tutunmayı söylüyor. Rehber, Kur’ân ve sünnetin yolunu gösterendir. Geylânî bir önceki cümlede de şöyle demişti: “Allah’ın Kitabı’nın ve Resûlü’nün sünnetinin gölgesinde yürü; kurtuluşa erersin.”"
  ], "ornek": [
    "İlk defa bir dağa tırmanan biri, rehber olmadan yola çıkarsa ya kaybolur ya da tehlikeli bir yamaçta kalır. Rehberle yürüyen ise hem güvende olur hem de bir gün kendisi başkalarına yol gösterir. Geylânî’nin dediği gibi: Yolu iyice tanıyınca, yolunu kaybeden sana sığınır.",
    "Bir genç, internetteki her videodan bir şey alarak dinini öğrenmeye çalışıyor. Bir gün bir hocaya, bir sohbet halkasına katılıyor ve dağınık bilgiler yerine oturuyor. Geylânî’nin “Bir rehber ara” tavsiyesi bugün de geçerli."
  ]},
  {"baslik": "Kalem kurudu, ama amel et", "metin": [
    "Ey kavim! Ne artırmayı, ne eksiltmeyi, ne öne geçmeyi, ne de geri kalmayı isteyin. Çünkü kader her birinizi ayrı ayrı kuşatmıştır. Sizden her birinin kendisine ait bir kitabı ve bir tarihi vardır.",
    "Allah her şeyi takdir etmiştir; O’nun hükmü öncedir. Ama hükmün üzerini emir, yasak ve sorumluluk örtmüştür. Hiç kimsenin, önceden takdir edilmiş olanı bahane ederek hükme itiraz etmesi helal olmaz. Bilakis şöyle demelidir: “O, yaptığından sorumlu tutulmaz; onlar ise sorumlu tutulurlar.” (Enbiyâ, 23)",
    "Ey kavim! Bu zâhirle, beyaz üzerindeki bu siyahla, yani Kitapla amel edin; ta ki o sizi bu işin bâtınıyla amel etmeye götürsün. Zâhirle amel edersen, o seni bâtını anlamaya ulaştırır.",
    "Yazık sana! Allah’ı sevdiğini iddia ettin. Bilmiyor musun ki sevginin şartları vardır? O’nun sevgisinin şartlarından biri, hem kendinde hem başkasında O’na uygun davranmaktır. Bir başka şartı da O’ndan başkasına dayanmamak, O’nunla ünsiyet edip O’nun yanında yalnızlık hissetmemektir. Allah’ın sevgisi bir kulun kalbine yerleşince, o kul O’nunla ünsiyet eder ve kendisini O’ndan alıkoyan her şeye buğzeder.",
    "Tövbe et ve tövbende sebat et. İş tövbe etmekte değil, tövbede sebat etmektedir. İş fidan dikmekte değil, fidanın tutmasında, dal budak salmasında ve meyve vermesindedir."
  ], "aciklama": [
    "Kader meselesinde Geylânî çok dengeli bir şey söylüyor: Her şey takdir edilmiştir; ama bu, “Nasılsa yazılmış” deyip amelden geri durmak için bir bahane değildir. Kaderin üzerini emir ve yasak örtmüştür; biz o emir ve yasaklarla sorumluyuz.",
    "Bu, sahabenin de sorduğu bir sorudur. Efendimiz “Sizden her birinin cennetteki ya da cehennemdeki yeri yazılmıştır” buyurunca sahabe, “O hâlde yazılana güvenip ameli bırakmayalım mı?” dediler. Efendimiz şöyle buyurdu: “Amel edin; herkes ne için yaratıldıysa o ona kolaylaştırılır.” (Buhârî, Müslim)",
    "“Beyaz üzerindeki siyah” ifadesi çok güzel: Kâğıt üzerindeki yazı, yani Kur’ân ve sünnet. Geylânî, tasavvufun derinliklerinden bahseden bir şeyh olarak, önce zâhire, şeriatın açık emirlerine sarılmayı emrediyor. Bâtına giden yol zâhirden geçer.",
    "Meclisin sonu da bir hikmet: Tövbe etmek kolaydır; zor olan tövbede durmaktır. Bir fidan dikmek bir dakika sürer; ama onu sulamak, korumak ve meyve verinceye kadar beklemek yıllar alır."
  ], "ornek": [
    "Bir öğrenci “Ne de olsa kaderimde ne yazıyorsa o olacak” deyip sınava çalışmıyor. Sonuç belli. Geylânî’nin ve Efendimiz’in cevabı: Çalış; çünkü kaderinde senin çalışman da yazılıdır.",
    "Bir kişi her Ramazan sigarayı bırakıyor, bayramda yeniden başlıyor. Yıllardır “Tövbe ettim” diyor. Geylânî ona şunu söylüyor: Mesele dikmek değil, fidanın tutması. Belki bu sefer bir arkadaşla birlikte, küçük adımlarla, sebatla…"
  ]},
  {"baslik": "Her hâlde razı olmak", "metin": [
    "Darlıkta ve sıkıntıda, fakirlikte ve zenginlikte, zorlukta ve bollukta, hastalıkta ve sağlıkta, hayırda ve şerde, vermede ve vermemede Hakk’a uygun davranmaya sarılın. Sizin için Hakk’a teslim olmaktan başka bir ilaç görmüyorum.",
    "Size bir şey takdir ettiğinde ondan ürkmeyin, O’nunla çekişmeyin ve O’nu başkasına şikâyet etmeyin; çünkü bu sizin belanızı artırır. Bilakis sükûnet, sessizlik ve tevazu içinde olun. O’nun huzurunda sebat edin ve size ne yaptığına bakın. O’nunla böyle olursanız, şüphesiz yalnızlığınızı ünsiyete, sıkıntınızı sevince çevirir.",
    "Allah’ım! Bizi Senin himayende ve Seninle beraber kıl. “Rabbimiz! Bize dünyada da iyilik ver, âhirette de iyilik ver ve bizi ateşin azabından koru.” (Bakara, 201)"
  ], "aciklama": [
    "Geylânî meclisini, birinci meclisin konusuna bağlayarak bitiriyor: Takdire itiraz etmemek. Ama bu sefer bir ilaç olarak: “Size teslimiyetten başka bir ilaç görmüyorum.”",
    "Şikâyet meselesinde bir incelik var: Geylânî “O’nu başkasına şikâyet etmeyin” diyor. Allah’a şikâyet etmek ise bir ibadettir. Hz. Yâkub şöyle demişti: “Ben derdimi ve hüznümü ancak Allah’a arz ediyorum.” (Yûsuf, 86)",
    "Peygamber Efendimiz de müminin hâlini şöyle anlatır: “Müminin işi ne şaşırtıcıdır! Her işi onun için hayırdır. Bu da sadece mümin için böyledir. Ona bir sevinç dokunursa şükreder, bu onun için hayır olur. Bir sıkıntı dokunursa sabreder, bu da onun için hayır olur.” (Müslim)"
  ], "ornek": [
    "Bir anne, hastanede çocuğunun ameliyatını bekliyor. Bir yandan dua ediyor, bir yandan “Ya Rabbi, Sen ne takdir ettiysen razıyım” diyor. Kapı açıldığında, sonuç ne olursa olsun, kalbi o bekleyişte bulduğu sükûnetle karşılıyor. Geylânî’nin ilacı budur."
  ]}
 ],
 "sorular": [
  "Geylânî’nin beş fiiline bak: yık-yap, kirlet-yıka, boz-düzelt, bulandır-durult, al-geri ver. Senin hayatında “geri vermen” ya da “düzeltmen” gereken bir şey var mı?",
  "“Peşin cennet” sende ne hissettirdi? Bu hafta hangi bir durumda şikâyet yerine rızayı deneyebilirsin?",
  "Bir tövbende sebat edemediğin oldu mu? Fidanı tutturmak için neye ihtiyacın var?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Şûrâ, 11 ve 20; Hicr, 42; Tahrîm, 11; Nahl, 43; Enbiyâ, 23; Yûsuf, 86; Bakara, 201.',
  'Hadisler: “İki nimet: sağlık ve boş vakit”: Buhârî, Rikak. İbn Ömer’in “Akşama erdiğinde…” sözü ve öncesindeki tavsiye: Buhârî, Rikak. “Âdemoğlu ‘Malım, malım’ der”: Müslim, Zühd. Rabbi ay gibi görmek: Buhârî, Mevâkît; Müslim, Mesâcid. “Amel edin; herkese kolaylaştırılır”: Buhârî, Tefsîr; Müslim, Kader. “Müminin işi ne şaşırtıcıdır”: Müslim, Zühd.',
  'Geylânî’nin bu mecliste naklettiği, sahih kaynaklarda bulunmayan ya da senedi zayıf sayılan rivayetler (“Kime bir hayır kapısı açılırsa onu fırsat bilsin”; “Dünya âhiretin tarlasıdır” sözünün hadis olarak nakli; “Rabbiniz yaratmayı, rızkı ve eceli bitirmiştir” lafzı) hadis olarak metne alınmadı; manaları âyet ve sahih hadislerle verildi. Ebû Muhammed el-Acemî’nin duası, kalbe gelen beş çeşit düşünce (nefis, heva, kalp, şeytan, melek) ve mertebelerle ilgili bazı tasavvufî incelikler kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D5 = {
 "id": "fethur-rabbani-5",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Fethu’r-Rabbânî 5: Kulluğun Hakikati ve Allah’ın Sevgisi",
 "ozet": "Geylânî’nin beşinci meclisi: “Kulluğun hakikatini getir, her işinde yeterliği al.” Dini götüren dört şey, sohbete seyir için gelmek, bir adım ve birçok adım, yüzünde sevinç kalbinde hüzün, “Beni aynan yap” ve âlimlerin haşyeti.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "أَلَيْسَ اللّٰهُ بِكَافٍ عَبْدَهُ": "E-leysallâhu bi-kâfin abdeh."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geylânî’nin beşinci meclisindeyiz. Bu sohbeti 545 yılı Şevvâl ayının on ikinci günü, bir Salı akşamüstü medresesinde yapmış.",
    "Meclisin başlığı “Allah’ın kullarını sevmesinin sebebi.” Geylânî’nin cevabı kısa: Kulluk. Gerçek bir kul ol; Allah seni sever, sana yeter.",
    "Sonra Şeyh bizi kendi hâlimize baktırıyor: Dini götüren dört şey, sohbet meclislerine seyir için gelmek, sebeplere takılıp Sebebi unutmak, kötü arkadaşlık. Ve kendisi hakkında çok samimi bir cümle: “Beni aynan yap.”",
    "Metin yine Arapça aslından yaptığımız sade bir çeviridir. Sahih kaynaklarda bulunmayan rivayetleri almadık; yerlerine sahih hadisleri koyduk ve not düştük."
  ]},
  {"baslik": "Kul ol, sana yeter", "metin": [
    "Şeyh, Salı akşamüstü medresede şöyle buyurdu:",
    "Ey oğul! Hakk’a kulluğun nerede? Kulluğun hakikatini getir, bütün işlerinde yeterliği al. Sen efendisinden kaçmış bir kölesin. O’na dön; O’na boyun eğ. Emrine uyarak, yasağından kaçınarak, kazasına da sabır ve rıza ile tevazu göster. Bu tamam olunca Efendine kulluğun tamam olur ve O’ndan sana yeterlik gelir. Allah Teâlâ buyurur:",
    "أَلَيْسَ اللّٰهُ بِكَافٍ عَبْدَهُ ((“Allah kuluna yetmez mi?” Zümer, 36))",
    "Kulluğun sahih olursa O seni sever. Sevgisini kalbinde güçlendirir, seni Kendisiyle ünsiyet ettirir ve yorgunluk çekmeden seni Kendisine yaklaştırır. O’ndan başkasının arkadaşlığını istemezsin. Her hâlde O’ndan razı olursun. Yer bütün genişliğiyle sana dar gelse, bütün kapılar sana kapansa bile O’na kızmazsın, başkasının kapısına yaklaşmazsın, başkasının yemeğinden yemezsin. Mûsâ aleyhisselâma katılırsın; Allah onun hakkında şöyle buyurmuştur: “Biz daha önce ona sütanneleri haram kılmıştık.” (Kasas, 12)"
  ], "aciklama": [
    "Geylânî kulluğu üç şeyle tarif ediyor: emre uymak, yasaktan kaçmak ve kazaya razı olmak. Birincisi namaz, oruç gibi yapılacaklar; ikincisi haramlardan uzak durmak; üçüncüsü de başa gelene razı olmak. Çoğumuz ilk ikisini düşünürüz; üçüncüsünü unuturuz.",
    "Zümer sûresindeki âyet bir soru şeklinde: “Allah kuluna yetmez mi?” Cevabı hepimiz biliyoruz: Elbette yeter. Ama şartı var: “kulu” olmak. Allah’a kul olan, başkasına kul olmaz.",
    "Mûsâ aleyhisselâm örneği çok ince: Bebek Mûsâ, Firavun’un sarayında hiçbir sütanneyi kabul etmedi; çünkü Allah onu annesine geri döndürecekti. Geylânî diyor ki: Gerçek kul da böyledir; başkasının kapısından beslenmez, sadece Rabbinin kapısından beslenir.",
    "Allah’ın sevgisine giden yol da sahih bir hadiste anlatılır. Allah Teâlâ buyurur: “Kulum bana farzlardan daha sevimli bir şeyle yaklaşamaz. Kulum bana nafilelerle yaklaşmaya devam eder; nihayet onu severim.” (Buhârî)"
  ], "ornek": [
    "Bir işçi, patronuna güveniyorsa her gün başka iş yerlerinin kapısını çalmaz. Patronunun maaşını vereceğini bilir. Allah’a güvenen kul da her zorlukta insanların kapısında dolaşmaz; önce Rabbinin kapısını çalar.",
    "Bir anne, kucağındaki bebeğin başkasının kucağına gitmek istemediğini görünce gülümser. Çünkü bebek onu tanır. Geylânî diyor ki: Kalbi Allah’ı tanıyan kul da başka kucaklara gitmez."
  ]},
  {"baslik": "Dini götüren dört şey", "metin": [
    "Sabrın âyetleri Kur’ân’da çoktur ve onun hayrını, nimetini, güzel karşılığını, ikramını, dünyada ve âhirette rahatlığını gösterir. Ona sarılın. Kabirleri ziyaret etmeye, salihlere gitmeye ve hayır yapmaya sarılın. Öğüt verildiğinde öğüt almayan, işittiğinde amel etmeyen kimselerden olmayın.",
    "Dininiz dört şeyle gider: Birincisi, bildiğinizle amel etmemeniz. İkincisi, bilmediğinizle amel etmeniz. Üçüncüsü, bilmediğinizi öğrenmemeniz ve böylece cahil kalmanız. Dördüncüsü, insanları da bilmediklerini öğrenmekten alıkoymanız.",
    "Ey kavim! Zikir meclislerine gelince seyir için geliyorsunuz, tedavi için değil. Vaizin öğüdünden yüz çeviriyorsunuz, onun hatalarını ve sürçmelerini ezberliyorsunuz; alay ediyor, gülüyor, oynuyorsunuz. Hâlbuki tehlikedesiniz. Bundan tövbe edin; Allah’ın düşmanlarına benzemeyin; işittiklerinizden faydalanın."
  ], "aciklama": [
    "Dört madde çok net bir teşhis: Bilip yapmamak, bilmeden yapmak, öğrenmemek ve başkasını öğrenmekten alıkoymak. Belki dördüncüsü bize en uzak gibi görünür; ama bazen bir gence “Ne gerek var bu kadar dine?”, bir arkadaşa “Bırak şu sohbeti” demek de bu kapıdandır.",
    "Kabir ziyareti tavsiyesi sahih bir hadise dayanır. Peygamber Efendimiz şöyle buyurmuştur: “Kabirleri ziyaret edin; çünkü kabirler ölümü hatırlatır.” (Müslim)",
    "Sohbete seyir için gelmek… Bu cümle her sohbet ehline bir ayna tutuyor. Sohbette hocanın bir hatasını yakalayıp sonra arkadaşlarımıza anlatmak, bir sözünü alaya almak, “Bugün ne kadar uzun konuştu” demek… Geylânî diyor ki: Sohbete hastanın doktora gittiği gibi gidin; seyirci gibi değil.",
    "Bu, hocanın hatasının söylenmeyeceği anlamına gelmez. Ama niyetimiz faydalanmak mı, yoksa kusur aramak mı? Fark buradadır."
  ], "ornek": [
    "İki kişi aynı doktora gidiyor. Biri reçeteyi alıp ilaçlarını düzenli içiyor ve iyileşiyor. Öbürü doktorun yazısının ne kadar kötü olduğunu, bekleme salonunun ne kadar soğuk olduğunu anlatıyor ve reçeteyi çantasında unutuyor. İkisi de doktora gitti; ama sadece biri tedavi oldu.",
    "Bir Cuma sohbetinden çıkıyoruz. Bir arkadaş “Hocam güzeldi ama şu kelimeyi yanlış okudu” diyor. Bir başkası “Bu hafta ben anneme daha çok vakit ayıracağım” diyor. Geylânî’nin istediği ikincisidir."
  ]},
  {"baslik": "Bir adım ve birçok adım", "metin": [
    "Ey oğul! Âdete bağlandın; nasip peşinde koşmaya, sebebe takılıp Sebebi yaratanı unutmaya ve O’na tevekkül etmemeye bağlandın. Ameline yeniden başla ve onda ihlâslı ol. Allah Teâlâ buyurur: “Ben cinleri ve insanları ancak bana kulluk etsinler diye yarattım.” (Zâriyât, 56) Onları heves için yaratmadı; oyun için yaratmadı; yeme, içme, uyuma ve evlenme için yaratmadı.",
    "Ey gafiller, gafletinizden uyanın! Kalbin O’na doğru bir adım atar; O’nun sevgisi sana doğru birçok adım atar. O, sevenlerine kavuşmaya onlardan daha çok iştiyaklıdır.",
    "Sizin vaktiniz geçiyor; sanki hiç ölmeyecekmişsiniz, sanki kıyamet günü haşrolunmayacakmışsınız, sanki Hakk’ın huzurunda hesap vermeyecekmişsiniz, sanki sırattan geçmeyecekmişsiniz gibi gafletteyiz. Hem İslâm’ı ve imanı iddia ediyorsunuz, hem de sıfatlarınız bunlar.",
    "Bu Kur’ân ve bu ilim, onlarla amel etmezseniz aleyhinize bir delildir. Âlimlerin yanına gelip size söylediklerini kabul etmezseniz, onların yanına gelmeniz aleyhinize bir delil olur."
  ], "aciklama": [
    "“Kalbin bir adım atar, O’nun sevgisi birçok adım atar.” Bu cümle sahih bir kudsî hadisin manasıdır. Allah Teâlâ buyurur: “Kulum bana bir karış yaklaşırsa ben ona bir arşın yaklaşırım. Bana bir arşın yaklaşırsa ben ona bir kulaç yaklaşırım. Bana yürüyerek gelirse ben ona koşarak gelirim.” (Buhârî, Müslim)",
    "“O, sevenlerine kavuşmaya onlardan daha çok iştiyaklıdır” sözüne de bir sahih hadis şahitlik eder: “Kim Allah’a kavuşmayı severse, Allah da ona kavuşmayı sever.” (Buhârî, Müslim)",
    "Zâriyât âyetinin tefsiri de çok dikkat çekici: Yemek, içmek, uyumak ve evlenmek… Bunların hepsi helaldir, güzeldir. Ama yaratılışımızın sebebi değildir. Hepsi kulluğun içinde bir yer bulduğunda değer kazanır. Niyetle yenen bir lokma da, niyetle yapılan bir evlilik de ibadettir.",
    "“Hem iddia, hem bu sıfatlar” cümlesi ağır; ama Geylânî’nin üslubu budur. Kalbi uyandırmak için sert konuşur. Ama bir umut kapısı da bırakır: Bir adım atarsan, O sana koşarak gelir."
  ], "ornek": [
    "Küçük bir çocuk ilk adımlarını atıyor. Babası karşıda kollarını açmış bekliyor. Çocuk bir adım atıyor ve düşmek üzereyken babası koşup onu yakalıyor. Çocuk bir adım attı; baba geri kalan yolu yürüdü.",
    "Yıllardır namaz kılmayan biri bir sabah kalkıp iki rekât kılıyor. Çok küçük bir adım gibi görünüyor. Ama hadis diyor ki: O bir karış yaklaştı; Rabbi ona bir arşın yaklaştı."
  ]},
  {"baslik": "Yüzünde sevinç, kalbinde hüzün", "metin": [
    "Ey oğul! Dindar ol ve din ehliyle düşüp kalk; çünkü gerçek insanlar onlardır. İnsanların en akıllısı Allah’a itaat edendir; en cahili de O’na isyan edendir.",
    "Peygamber Efendimiz “Terebet yedâk” buyurmuştur; yani “Ellerin toprağa bulansın.” Din ehliyle düşüp kalkar ve onları seversen ellerin de kalbin de zenginleşir; kalbin nifaktan ve nifak ehlinden kaçar.",
    "Ancak Onun rızasını istediğin amel kabul edilir. Amelinin şekli değil, manası kabul edilir. Nefsine, hevana, şeytanına ve dünyana amelinde muhalefet edersen onu senden kabul eder. Yazık sana! İnsanlar için amel ediyorsun da Hakk’ın onu kabul etmesini istiyorsun; bu bir hevestir.",
    "Ey oğul! Cahillerle arkadaşlık ediyorsun; onların cehaleti sana da geçiyor. Ahmakla arkadaşlık bir aldanmadır. İlmiyle amel eden, yakîn sahibi müminlerle arkadaşlık et.",
    "Mümin hüznünü sevinciyle örter. Dışı kazanç için hareket eder, içi Rabbine dayanarak sükûn bulur. Dışı ailesi içindir, içi Rabbi içindir. Sırrını ailesine, çocuğuna, komşusuna, Rabbinin yarattığı hiç kimseye açmaz."
  ], "aciklama": [
    "“Terebet yedâk” sözü sahih bir hadiste geçer: “Kadın dört şey için nikâhlanır: malı, soyu, güzelliği ve dini için. Sen dindar olanı seç; ellerin toprağa bulansın!” (Buhârî, Müslim) “Ellerin toprağa bulansın” Arapların bir sözüdür; kelime olarak bir beddua gibi görünür ama teşvik için söylenir, “Sakın bunu kaçırma!” demektir. Geylânî bu sözü arkadaşlığa uyguluyor: Dindar arkadaşı seç, kalbin de elin de zenginleşir.",
    "Arkadaşlık hakkında Efendimiz’in çok güzel bir benzetmesi vardır: “İyi arkadaş ile kötü arkadaşın örneği, misk taşıyan ile demirci körüğü üfleyen gibidir. Misk taşıyan sana ya hediye eder, ya ondan satın alırsın, ya da en azından güzel kokusunu duyarsın. Körük üfleyen ise ya elbiseni yakar ya da kötü bir koku duyarsın.” (Buhârî, Müslim)",
    "Geylânî, mümin için “Yüzünde sevinç, kalbinde hüzün” der. Bu söz bir hadis olarak nakledilir; ama hadis olarak sağlam değildir, Hz. Ali’nin sözü olarak bilinir. Manası ise güzeldir: Mümin derdini insanlara yüklemez; yüzüyle insanları sevindirir, derdini Rabbine anlatır.",
    "Efendimiz’in hüznü ve tebessümü hakkında da sahih bir haber var. Hz. Âişe şöyle anlatır: “Resûlullah’ın küçük dili görünecek şekilde kahkahayla güldüğünü hiç görmedim; o sadece tebessüm ederdi.” (Buhârî) Efendimiz şöyle de buyurmuştur: “Benim bildiğimi bilseydiniz, az güler, çok ağlardınız.” (Buhârî, Müslim)"
  ], "ornek": [
    "Bir baba, işten çıkarıldığı gün eve geliyor. Çocukları kapıda koşarak karşılıyor. Yüzüne bir tebessüm takınıyor, onlarla oynuyor. Gece de seccadesine kapanıp Rabbine derdini anlatıyor. “Yüzünde sevinç, kalbinde hüzün” işte budur.",
    "Bir genç, her hafta sonu eski arkadaşlarıyla boş vakit geçiriyordu. Bir gün bir sohbet halkasına katıldı ve yeni arkadaşlar edindi. Bir yıl sonra eski arkadaşları onun için “Değişmişsin” dediler. Misk taşıyanın kokusu ona da sinmişti."
  ]},
  {"baslik": "Beni aynan yap", "metin": [
    "Ey oğul! Beni aynan yap; kalbinin, sırrının ve amellerinin aynası. Bana yaklaş; çünkü benden uzakken nefsinde göremediğin şeyleri yakınken görürsün. Dininde bir ihtiyacın varsa bana gel; çünkü ben Allah’ın dininde sana yaranmaya çalışmam. Dünyanı evinde bırak ve bana yaklaş; çünkü ben âhiretin kapısında duruyorum. Yanımda dur, sözümü dinle ve yakında ölmeden önce onunla amel et.",
    "Her şeyin döndüğü eksen, Allah’tan korkmak ve O’na haşyet duymaktır. O’ndan korkun yoksa dünyada da âhirette de emniyetin yoktur. Allah’tan haşyet duymak, ilmin ta kendisidir. Bu yüzden Allah Teâlâ buyurur: “Kulları içinde Allah’tan ancak âlimler haşyet duyar.” (Fâtır, 28)",
    "Allah’tan ancak ilmiyle amel eden âlimler haşyet duyar: Amel eden ve öğretenler, amellerine karşılık istemeyenler, bilakis O’nun rızasını ve yakınlığını isteyenler. Nasıl korkmasınlar ki O her gün bir iştedir: Değiştirir, döndürür; bunu yardım eder, şunu yardımsız bırakır; bunu diriltir, şunu öldürür; bunu kabul eder, şunu reddeder; bunu yaklaştırır, şunu uzaklaştırır. “O yaptığından sorumlu tutulmaz; onlar ise sorumlu tutulurlar.” (Enbiyâ, 23)",
    "Allah’ım! Bizi Sana yaklaştır, Senden uzaklaştırma. “Rabbimiz! Bize dünyada da iyilik ver, âhirette de iyilik ver ve bizi ateşin azabından koru.”"
  ], "aciklama": [
    "“Beni aynan yap” cümlesi bir sonraki meclisin de konusu olacak: Mümin, kardeşinin aynasıdır. Bir ayna yaltaklanmaz; yüzündeki lekeyi olduğu gibi gösterir. Geylânî de “Ben Allah’ın dininde sana yaranmaya çalışmam” diyor.",
    "Bu cümle bir rehberin, bir hocanın en güzel vasfını anlatıyor: Talebesini memnun etmek için hakikati gizlememek. Ama aynı zamanda “Bana yaklaş” diyor; yani sertliği bir sevgiyle beraber.",
    "Fâtır sûresindeki âyetin Geylânî’nin yorumu çok önemli: İlim, bilgi yığını değil, Allah korkusudur. Çok şey bilen ama Allah’tan korkmayan biri gerçek âlim değildir. Az bilen ama bildiğiyle amel eden ve Allah’tan korkan ise âlimdir.",
    "Meclis, ilk meclislerdeki gibi Rabbenâ âtinâ duasıyla bitiyor. Bu dua, Efendimiz’in en çok yaptığı dualardandır. (Buhârî, Müslim)"
  ], "ornek": [
    "Bir terzi, müşterisine elbisenin olmadığını söylüyor: “Bu renk size yakışmadı, bu kesim sizi rahatsız eder.” Müşteri önce kırılıyor ama sonra o terziden asla vazgeçmiyor. Çünkü ona doğruyu söylüyor. Geylânî’nin “Ben sana yaranmaya çalışmam” sözü de böyledir.",
    "Bir üniversite profesörü çok kitap okumuş ama namaz kılmıyor. Bir köydeki yaşlı nine ise sadece birkaç sûre biliyor ama gece kalkıp gözyaşıyla dua ediyor. Geylânî’nin ölçüsüyle bakarsak, “Allah’tan haşyet duyan” kimdir?"
  ]}
 ],
 "sorular": [
  "Geylânî kulluğu üç şeyle tarif etti: emre uymak, yasaktan kaçmak, kazaya razı olmak. Sende en çok hangisi eksik?",
  "Sohbetlere “seyir için mi, tedavi için mi” geliyorsun? Son sohbetten aldığın ve hayatına geçirdiğin bir şey var mı?",
  "Etrafındaki arkadaşlarını düşün: Misk taşıyan kim, körük üfleyen kim? Sen arkadaşların için hangisisin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Zümer, 36; Kasas, 12; Âl-i İmrân, 200; Zâriyât, 56; Fâtır, 28; Enbiyâ, 23; Bakara, 201.',
  'Hadisler: “Kulum bana nafilelerle yaklaşır, nihayet onu severim”: Buhârî, Rikak. “Kabirleri ziyaret edin”: Müslim, Cenâiz. “Bir karış yaklaşırsa bir arşın yaklaşırım”: Buhârî, Tevhîd; Müslim, Zikir. “Allah’a kavuşmayı seveni Allah da sever”: Buhârî, Rikak; Müslim, Zikir. “Kadın dört şey için nikâhlanır… terebet yedâk”: Buhârî, Nikâh; Müslim, Radâ‘. Misk taşıyan ve körük üfleyen: Buhârî, Büyû‘; Müslim, Birr. Efendimiz’in tebessümü: Buhârî, Edeb. “Benim bildiğimi bilseydiniz…”: Buhârî, Rikak; Müslim, Salât. Rabbenâ âtinâ duası: Buhârî, Daavât; Müslim, Zikir.',
  'Geylânî’nin bu mecliste naklettiği, senedi zayıf olan ya da hadis olarak sabit olmayan rivayetler (Efendimiz’in “devamlı tefekkür eden, hüznü çok” olarak anlatıldığı uzun vasıf rivayeti; “Müminin sevinci yüzünde, hüznü kalbindedir” – Hz. Ali’nin sözü olarak bilinir; “Mümin için Rabbine kavuşmaktan başka rahat yoktur” – İbn Mes‘ûd’un sözü olarak bilinir; “İşlerinizde gizlilikle yardım isteyin”) hadis olarak metne alınmadı. Zâhidin mertebeleri ve şecaatin üç çeşidiyle ilgili tasavvufî incelikler kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D6 = {
 "id": "fethur-rabbani-6",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Fethu’r-Rabbânî 6: Mümin Kardeşinin Aynasıdır",
 "ozet": "Geylânî’nin altıncı meclisi: “Mümin kardeşinin nasihatini kabul et; o senin göremediğini görür.” Şeyh’in sevinci, kibir ve tevazu, sultan kapısında dilenmek, gözün değil kalbin körlüğü, sebepler ve tevekkül, temeli tevhid ve ihlâs olan bina.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "فَإِنَّهَا لَا تَعْمَى الْأَبْصَارُ وَلٰكِنْ تَعْمَى الْقُلُوبُ الَّتِي فِي الصُّدُورِ": "Fe-innehâ lâ ta‘me’l-ebsâru ve lâkin ta‘me’l-kulûbu’lletî fi’s-sudûr."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geylânî’nin altıncı meclisindeyiz. Bu sohbeti 545 yılı Şevvâl ayının ortasında, bir Cuma günü medresesinde yapmış. Kısa ama çok yoğun bir meclis.",
    "Geçen meclisin sonunda Şeyh “Beni aynan yap” demişti. Bu meclis de oradan devam ediyor: Mümin kardeşinin aynasıdır. Nasihat etmek, nasihat kabul etmek ve bir hocanın talebesinin kurtuluşuna duyduğu sevinç.",
    "Sonra kibir, sultanların kapısında dilenmek, kalbin körlüğü, sebepler ve tevekkül arasındaki denge anlatılıyor. Ve meclis, bütün amellerin temeli olan tevhid ve ihlâs ile bitiyor.",
    "Metin yine Arapça aslından yaptığımız sade bir çeviridir. Sahih kaynaklarda bulunmayan rivayetleri almadık; yerlerine not düştük."
  ]},
  {"baslik": "Mümin kardeşinin aynasıdır", "metin": [
    "Şeyh, Cuma günü medresede şöyle buyurdu:",
    "Allah dostlarının kalpleri saf ve temizdir. Halkı unutmuş, Allah’ı anar; dünyayı unutmuş, âhireti anar; sizin yanınızdakini unutmuş, O’nun katındakini anar. Sizse onlardan ve içinde bulundukları her şeyden perdelenmişsiniz. Dünyanızla âhiretinizden meşgulsünüz; Rabbinizden hayâyı bırakmışsınız.",
    "Mümin kardeşinin nasihatini kabul et ve ona muhalefet etme; çünkü o, senin kendin için göremediğini senin için görür. Bu yüzden Peygamber Efendimiz şöyle buyurmuştur: “Mümin, müminin aynasıdır.” (Ebû Dâvûd)",
    "Mümin, mümin kardeşine nasihatinde samimidir. Ona gizli kalan şeyleri açıklar; iyiliklerle kötülükleri birbirinden ayırır; lehine ve aleyhine olanı ona tanıtır."
  ], "aciklama": [
    "Ayna benzetmesi çok derin: Ayna yüzümüzdeki lekeyi gösterir ama bağırmaz, herkese duyurmaz, alay etmez. Sadece önüne geçen kişiye gösterir. Mümin kardeşimize nasihat de böyle olmalıdır: Sadece ona, sessizce, sevgiyle.",
    "Aynanın bir özelliği daha var: Olduğundan büyük ya da küçük göstermez. Nasihat ederken abartmamak, “Sen zaten hep böylesin” dememek; sadece hatayı, olduğu kadar göstermek.",
    "Peygamber Efendimiz nasihatin dinin özü olduğunu söylemiştir: “Din nasihattir.” “Kime?” diye sorulunca: “Allah’a, Kitabına, Resûlüne, Müslümanların imamlarına ve bütün Müslümanlara” buyurdu. (Müslim) Arapçada nasihat, sadece öğüt değil, samimiyet ve iyilik istemektir.",
    "Geylânî iki tarafı da söylüyor: Nasihat eden samimi olacak, nasihat edilen de kabul edecek. Çoğumuz nasihat etmeyi severiz ama nasihat almayı zor buluruz."
  ], "ornek": [
    "Bir toplantıya giderken arkadaşımız kulağımıza “Gömleğinin yakası ters” diyor. Teşekkür ederiz; çünkü bizi mahcup olmaktan kurtardı. Ama aynı arkadaş “Annene karşı sesin çok yükseliyor” derse alınırız. Geylânî diyor ki: İkincisi de bir aynadır; hatta daha kıymetlisi.",
    "Bir eş, eşinin bir kusurunu misafirlerin önünde söylüyor. Bu ayna değil, bir projektördür. Ayna yalnızken gösterir."
  ]},
  {"baslik": "Bir hocanın sevinci", "metin": [
    "Kalbime halka nasihat etmeyi koyan ve onu en büyük derdim kılan Allah’ı tesbih ederim. Ben nasihat ediyorum ve buna bir karşılık istemiyorum. Âhiretim Rabbimin katında bana hasıl olmuştur. Ben dünya isteyen biri değilim; ne dünyanın, ne âhiretin, ne de Hak’tan başka bir şeyin kuluyum. Ben ancak bir olan, tek olan, ezelî olan Yaratıcıya kulluk ederim.",
    "Benim sevincim sizin kurtuluşunuzladır, kederim de sizin helâkinizle. Elimde kurtuluşa ermiş samimi bir müridin yüzünü gördüğümde doyarım, kanarım, giyinirim ve sevinirim: Böyle biri benim elimin altından nasıl çıktı!",
    "Ey oğul! Benim muradım sensin, ben değilim. Değişmesini istediğim sensin, ben değilim. Ben geçtim; senin için beni sevdim. Bana tutun ki sen de çabucak geçesin.",
    "Ey kavim! Allah’a ve O’nun kullarına karşı büyüklenmeyi bırakın. Kadrinizi bilin ve kendi nefislerinizde mütevazı olun. Başınız pis bir nutfe, değersiz bir su; sonunuz da atılmış bir leştir."
  ], "aciklama": [
    "Bu bölüm, Geylânî’nin kalbini açtığı bir bölüm. Bir hocanın, bir öğretmenin, bir annenin ve babanın hissettiği o sevinci çok güzel anlatıyor: Talebesinin kurtuluşu onu doyurur, giydirir, sevindirir.",
    "“Benim muradım sensin, ben değilim” sözü bir mürşidin tarifidir. Bir hoca kendini öne çıkarmak için değil, talebesini yetiştirmek için vardır. Peygamber Efendimiz de şöyle buyurur: “Allah’ın senin vesilenle bir kişiye hidayet vermesi, senin için kırmızı develerden daha hayırlıdır.” (Buhârî, Müslim)",
    "Hemen ardından gelen kibir uyarısı çok yerinde: Belki “Ben de bir gün böyle bir hoca olurum” diyen birine şunu hatırlatıyor: Başın bir damla su, sonun bir ceset. Neyle büyükleniyorsun?",
    "Kur’ân da insanın bu başlangıcını hatırlatır: “Sizi değersiz bir sudan yaratmadık mı?” (Mürselât, 20) Bu, insanı küçültmek için değil, kibrin ilacı olarak söylenir. Çünkü aynı insan, Allah’a kul olunca meleklerden üstün olabilir."
  ], "ornek": [
    "Yıllar önce Kur’ân öğrettiği bir çocuğun bir gün bir camide imam olarak namaz kıldırdığını gören eski hoca, arka safta gözyaşlarını tutamıyor. Geylânî’nin “Doyarım, kanarım, giyinirim” dediği sevinç budur.",
    "Bir anne çocuğunun başarısıyla kendi başarısından daha çok sevinir. “Benim muradım sensin, ben değilim” cümlesini her anne baba bilir; Geylânî bunu bir hocanın talebesine olan sevgisi olarak anlatıyor."
  ]},
  {"baslik": "Gözün değil, kalbin körlüğü", "metin": [
    "Tamah kendisini sürükleyen, hevanın avladığı ve hevanın sultanların kapılarına taşıdığı kimselerden olmayın: Onlardan kendisine ayrılmamış bir şeyi isteyen ya da kendisine ayrılmış olanı zillet ve aşağılanmayla isteyen kimselerden.",
    "Yazık sana, ey kaderi ve takdir edeni bilmeyen! Dünya ehlinin sana ayrılmamış bir şeyi verebileceğini mi sanıyorsun? Bu, kalbine ve başına yerleşmiş şeytanın vesvesesidir. Sen Allah’ın kulu değilsin; nefsinin, hevanın, şeytanının, tabiatının, dirheminin ve dinarının kulusun.",
    "Kurtuluşa ermiş birini görmeye çalış ki onun yoluyla sen de kurtuluşa eresin. Büyüklerden biri şöyle demiştir: “Kurtuluşa ermiş birini görmeyen kurtuluşa eremez.” Sen kurtuluşa ermiş birini görüyorsun; ama baş gözünle görüyorsun, kalp gözünle değil. Allah Teâlâ buyurur:",
    "فَإِنَّهَا لَا تَعْمَى الْأَبْصَارُ وَلٰكِنْ تَعْمَى الْقُلُوبُ الَّتِي فِي الصُّدُورِ ((“Gerçek şu ki, gözler kör olmaz; asıl göğüslerdeki kalpler kör olur.” Hac, 46))",
    "Dünyayı insanların elinden almaya tamah eden, dini incire satar; kalıcı olanı fâni olana satar. Böylece eline ne o geçer ne bu."
  ], "aciklama": [
    "Geylânî’nin zamanında Bağdat, halifelerin ve sultanların şehriydi. Pek çok insan, bir makam ya da bir bağış için saray kapılarında beklerdi; bazı âlimler de dinlerini bu kapılarda harcardı. Şeyh bunu şiddetle eleştiriyor.",
    "Ama söylediği şey her zaman için geçerli: Rızık Allah’tandır. Bir insan sana ancak Allah’ın sana yazdığını verebilir. Efendimiz İbn Abbâs’a şöyle demişti: “Bütün ümmet sana bir fayda vermek için toplansa, ancak Allah’ın senin için yazdığı kadar fayda verebilirler.” (Tirmizî)",
    "Hac sûresindeki âyet bu meclisin anahtarı: Asıl körlük kalbin körlüğüdür. Bir insan büyük bir âlimi, bir Allah dostunu her gün görebilir; ama kalp gözü kapalıysa ondan hiçbir şey almaz. Ebû Cehil de Efendimiz’i her gün görüyordu.",
    "“Dini incire satmak” Arapçada güzel bir söz oyunudur: “dîn” ve “tîn”. Geylânî diyor ki: Dünyalık için dinini satan, ikisini de kaybeder."
  ], "ornek": [
    "Bir memur, terfi için müdürüne yaranmak adına yalan raporlar imzalıyor. Belki terfiyi alıyor, belki almıyor. Ama vicdanının huzurunu, belki de dinini kaybediyor. Geylânî’nin dediği gibi: Ne o geçer eline, ne bu.",
    "İki kişi aynı sohbete gidiyor. Biri sadece hocanın kıyafetini, sesini, salonun kalabalığını görüyor. Öbürü bir cümleyi kalbine yazıp hayatını değiştiriyor. İkisi de gördü; ama biri baş gözüyle, öbürü kalp gözüyle."
  ]},
  {"baslik": "Sebepler ve tevekkül", "metin": [
    "İmanın eksik olduğu sürece geçimini düzeltmeye bak ki insanlara muhtaç olmayasın, onlara dinini verip onunla mallarını yemeyesin.",
    "İmanın güçlenip kemale erince Allah’a tevekkül etmeye, sebeplerden kalben çıkmaya ve her şeyden kalbinle yolculuk etmeye bak. O makama ulaşan kişiye sebepler zarar vermez; çünkü sebepler onun dışında olur, içinde değil.",
    "Ey kavim! Bahsettiğim gibi sebepleri kalplerinizden her yönüyle çıkarmaya güç yetiremezseniz, bir yönüyle çıkarın. Hepsine güç yetiremezseniz, hiç değilse bir kısmına güç yetirin.",
    "Ey oğul! Dünyanın dertlerinden boşalmaya gücün yeterse yap. Yetmezse kalbinle Hakk’a koş ve O’nun rahmetinin eteğine tutun ki dünya derdini kalbinden çıkarsın. O, her şeye kadirdir. Her şeyi bilir; her şey O’nun elindedir. Kapısına sarıl ve O’ndan, kalbini O’ndan başkasından temizlemesini ve onu imanla, marifetle, O’nunla zenginlikle doldurmasını iste. Her şeyi O’ndan iste, başkasından değil; senin gibi bir mahlûka boyun eğme."
  ], "aciklama": [
    "Bu bölüm çok dengeli ve çok pratik: Geylânî kimseye “Hemen işini bırak, tevekkül et” demiyor. Diyor ki: İmanın zayıfsa önce geçimini düzelt; çalış, kazan, insanlara muhtaç olma. Çünkü muhtaç olan, dinini satmaya başlar.",
    "Bu, Efendimiz’in öğrettiği dengedir. Bir adam “Devemi bağlayıp mı tevekkül edeyim, bağlamadan mı?” diye sorunca Efendimiz şöyle buyurdu: “Onu bağla ve tevekkül et.” (Tirmizî) Yani sebebe sarıl, ama kalbini sebebe değil, Allah’a bağla.",
    "Çalışmanın değeri hakkında da şöyle buyurmuştur: “Hiç kimse elinin emeğinden daha hayırlı bir yemek yememiştir. Allah’ın peygamberi Dâvûd da kendi elinin emeğinden yerdi.” (Buhârî)",
    "“Hepsine güç yetiremezseniz bir kısmına” cümlesi çok rahatlatıcı. Geylânî mükemmeliyetçi değil. Bugün kalbimizi bütün dünyalık dertlerden kurtaramıyorsak, hiç değilse birinden kurtaralım. Efendimiz de şöyle buyurmuştur: “Kimin derdi âhiret olursa, Allah zenginliği onun kalbine koyar, işlerini toplar ve dünya ona boyun eğerek gelir.” (Tirmizî)"
  ], "ornek": [
    "Bir esnaf sabah dükkânını açıyor, malını düzenliyor, müşterisine güler yüzle davranıyor. Ama akşam kazancı az olunca kalbi sıkışmıyor, “Rızkı veren Allah’tır” diyor. Elinde sebep, kalbinde tevekkül.",
    "Bir genç, iş bulamadığı için babasından her ay para istiyor ve buna mahcup oluyor. Geylânî’nin tavsiyesi önce çalışmak: Belki küçük bir iş, ama kendi emeğiyle. Böylece hem onuru hem dini korunur."
  ]},
  {"baslik": "Temeli sağlam bina", "metin": [
    "Ey oğul! Kalbin ameli olmadan dilin fıkhı seni Hakk’a bir adım bile yaklaştırmaz. Yürüyüş kalbin yürüyüşüdür; yakınlık sırların yakınlığıdır. Amel, şeriatın sınırlarını azalarla korumakla birlikte, manaların amelidir; bir de Allah için O’nun kullarına tevazu göstermektir.",
    "Kendine bir ağırlık veren kişinin ağırlığı yoktur. Amellerini halka gösterenin ameli yoktur. Ameller yalnızlıkta olur; açıklanması gereken farzlar dışında kalabalıkta gösterilmez.",
    "Temeli sağlamlaştırmakta kusurun önce geldiyse, üzerindeki binayı sağlamlaştırman sana fayda vermez. Temel sağlam olur da bina bozulursa, binayı onarabilirsin. Amellerin temeli tevhid ve ihlâstır. Tevhidi ve ihlâsı olmayanın ameli yoktur. Amelinin temelini tevhid ve ihlâsla sağlamlaştır; sonra amelleri kendi gücün ve kuvvetinle değil, Allah’ın gücü ve kuvvetiyle inşa et.",
    "İnşa eden el, tevhid elidir; şirk ve nifak eli değil. Ameli yükselen muvahhiddir; münafık ise değil. Allah’ım! Bütün hâllerimizde bizimle nifak arasını uzaklaştır. “Rabbimiz! Bize dünyada da iyilik ver, âhirette de iyilik ver ve bizi ateşin azabından koru.”"
  ], "aciklama": [
    "“Kalbin ameli olmadan dilin fıkhı” cümlesi çok önemli. Fıkıh bilmek, hükümleri ezberlemek güzeldir; ama kalp işe karışmazsa, bu bilgi insanı Allah’a bir adım bile yaklaştırmaz. Efendimiz şöyle buyurmuştur: “Allah sizin suretlerinize ve mallarınıza bakmaz; ama kalplerinize ve amellerinize bakar.” (Müslim)",
    "Geylânî burada şeriatı küçümsemiyor; tam tersine “şeriatın sınırlarını azalarla korumakla birlikte” diyor. Yani namaz, oruç, helal-haram hepsi yerli yerinde; ama bunların içi kalple doldurulacak.",
    "Bina benzetmesi meclisin en güzel benzetmesi: Temel sağlamsa, üstündeki duvar çatlasa bile onarılır. Ama temel çürükse, üstüne ne kadar güzel bir bina yapsan da bir gün çöker. Amellerin temeli tevhid ve ihlâstır. Önce “Allah için mi yapıyorum?” sorusu; sonra amelin kendisi.",
    "“Kendine bir ağırlık veren kişinin ağırlığı yoktur” sözü de kibir hakkında en kısa sözlerden biri. Kendini önemli gören, Allah katında önemini kaybeder."
  ], "ornek": [
    "Depremde iki bina yan yana duruyor. Biri dışarıdan çok gösterişli, mermer kaplı; ama temeli kumla yapılmış. Öbürü sade; ama temeli sağlam betondan. Deprem gelince gösterişli bina yıkılıyor, sade bina ayakta kalıyor. Geylânî’nin dediği gibi: Amellerin temeli tevhid ve ihlâstır.",
    "Bir kişi gece kimse görmeden iki rekât namaz kılıyor; bunu kimseye anlatmıyor. Bir başkası her kıldığı namazı sosyal medyada paylaşıyor. Geylânî’nin ölçüsü açık: “Ameller yalnızlıkta olur.”"
  ]}
 ],
 "sorular": [
  "En son ne zaman bir kardeşine “ayna” oldun? Nasihatini nasıl yaptın: sessizce mi, herkesin önünde mi?",
  "Sana yapılan bir nasihati kabul etmekte zorlandığın oldu mu? Geylânî’nin “O senin göremediğini görür” sözü bu konuda ne söylüyor?",
  "Hangi amellerini sadece Allah görsün diye yalnızlıkta yapıyorsun? Bu hafta gizli bir iyilik planla."
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Hac, 46; Mürselât, 20; Bakara, 201.',
  'Hadisler: “Mümin müminin aynasıdır”: Ebû Dâvûd, Edeb. “Din nasihattir”: Müslim, Îmân. “Allah’ın senin vesilenle birine hidayet vermesi…”: Buhârî, Cihâd; Müslim, Fezâilü’s-Sahâbe. İbn Abbâs’a tavsiye (“Bütün ümmet toplansa…”): Tirmizî, Kıyâmet. “Onu bağla ve tevekkül et”: Tirmizî, Kıyâmet. “Elinin emeğinden daha hayırlı yemek yoktur”: Buhârî, Büyû‘. “Kimin derdi âhiret olursa…”: Tirmizî, Kıyâmet. “Allah suretlerinize bakmaz…”: Müslim, Birr. Rabbenâ âtinâ duası: Buhârî, Daavât; Müslim, Zikir.',
  'Geylânî’nin bu mecliste naklettiği, senedi zayıf olan rivayetler (“Allah’ın kuluna en şiddetli cezası, kendisine ayrılmamış şeyi istemesidir”; “Gücünüz yettiğince dünya dertlerinden boşalın”) hadis olarak metne alınmadı; manaları sahih hadislerle verildi. “Kurtuluşa ermiş birini görmeyen kurtuluşa eremez” sözü, Geylânî’nin de belirttiği gibi büyüklerin sözü olarak verildi. Kalbin her şeyden ölüm gibi ayrılmasıyla ilgili tasavvufî benzetmeler kısaltıldı.'
 ]
}

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Abdülkâdir Geylânî – el-Fethu’r-Rabbânî dizisi (62 meclis).
   metin    : Geylânî’nin Arapça aslından BİZİM çevirimiz. Yayınevi çevirileri
              telifli olduğu için kullanılmadı. Gerekirse sadeleştirip kısalt.
   Hadisler : Sadece sahih/sağlam olanlar, kaynak olarak sadece kitap adı
              (Buhârî, Müslim, Tirmizî…). Zayıf rivayetler alınmadı.
   aciklama / ornek: Risale dersleriyle aynı yazım kuralı.
   ============================================================ */

'''
for d in (D4, D5, D6):
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
