# Gençlerle Asâ-yı Mûsâ 1: Meyve Risalesi, Dördüncü Mes'ele (eRisale s. 32-33), 16-26 yaş gençlere bir saatlik sohbet
# Kullanım: python3 araclar/gencler/yap_asa4.py KOD   (kod dosyaya yazılmaz, sadece özeti)
# Risale metni eRisale'den (Asâ-yı Mûsâ, Birinci Kısım: Meyve Risalesi, Dördüncü Mes'ele); (( )) içindeki lügatler bizim.
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

# ---------- Risale metni (eRisale, sayfa 32-33) ----------
P1 = "Yine Gençlik Rehberi’nde izâhı ((açıklaması)) var. Bir zaman bana hizmet eden kardeşlerim tarafından suâl edildi ki: “Küre‑i arzı ((yeryüzünü)) herc ü merce ((altüst)) getiren ve İslâm mukadderâtıyla ((geleceğiyle)) alâkadar olan bu dehşetli Harb-i Umumî’den ((Dünya Savaşı’ndan)) elli gündür – şimdi yedi seneden geçti aynı hâl – hiç sormuyorsun ve merak etmiyorsun. Hâlbuki bir kısım mütedeyyin ((dindar)) ve âlim insanlar, cemâati ve câmii bırakıp radyo dinlemeğe koşuyorlar. Acaba bundan daha büyük bir hâdise mi var? Veya onunla meşgul olmanın zararı mı var?” dediler. Cevaben dedim ki:"
P2 = "Ömür sermâyesi pek azdır; lüzumlu işler pek çoktur. Birbiri içinde mütedâhil ((iç içe geçmiş)) dâireler gibi, her insanın kalb ve mide dâiresinden ve cesed ((beden)) ve hâne ((ev)) dâiresinden, mahalle ve şehir dâiresinden ve vatan ve memleket dâiresinden ve küre‑i arz ve nev'-i beşer ((insanlık)) dâiresinden tut, tâ zîhayat ((canlılar)) ve dünya dâiresine kadar, birbiri içinde dâireler var. Herbir dâirede, herbir insanın bir nev'i ((bir çeşit)) vazifesi bulunabilir. Fakat en küçük dâirede en büyük ve ehemmiyetli ((önemli)) ve dâimî vazife var. Ve en büyük dâirede en küçük ve muvakkat ((geçici)) arasıra vazife bulunabilir. Bu kıyâs ile – küçüklük ve büyüklük ma'kûsen mütenâsib ((ters orantılı)) – vazifeler bulunabilir."
P3 = "Fakat büyük dâirenin câzibedârlığı ((çekiciliği)) cihetiyle ((yüzünden)) küçük dâiredeki lüzumlu ve ehemmiyetli hizmeti bıraktırıp lüzumsuz, mâlâyanî ((faydasız, boş)) ve âfâkî ((dışarıdaki, insanı ilgilendirmeyen)) işlerle meşgul eder. Sermâye‑i hayatını ((hayat sermayesini)) boş yerde imha eder. O kıymetdâr ömrünü kıymetsiz şeylerde öldürür. Ve bazen bu harb boğuşmalarını merak ile takib eden, bir tarafa kalben tarafdâr olur. Onun zulümlerini hoş görür, zulmüne şerîk ((ortak)) olur."
P4 = "Birinci noktaya cevab ise: Evet, bu Cihan Harbi’nden daha büyük bir hâdise ve bu zemin yüzündeki hâkimiyet‑i âmme ((bütün dünyaya hâkim olma)) da'vâsından daha ehemmiyetli bir da'vâ, herkesin ve bilhassa Müslümanların başına öyle bir hâdise ve öyle bir da'vâ açılmış ki; her adam, eğer Alman ve İngiliz kadar kuvveti ve serveti olsa ve aklı da varsa, o tek da'vâyı kazanmak için bilâ-tereddüd ((hiç tereddüt etmeden)) sarfedecek."
P5 = "İşte o da'vâ ise, yüz bin meşâhir‑i insaniyenin ((insanlığın en meşhurlarının, yani peygamberlerin)) ve hadsiz nev'-i beşerin yıldızları ve mürşidlerinin ((yol göstericilerinin)) müttefikan ((hep birlikte)), kâinât sâhibinin ve mutasarrıfının ((idare edeninin)) binler va'd ve ahdlerine istinâden ((dayanarak)) haber verdikleri ve bir kısmı gözleriyle gördükleri şu ki: Herkesin, îmân mukâbilinde ((karşılığında)) bu zemin yüzü kadar bağlar ve kasırlar ((köşkler)) ile müzeyyen ((süslü)) ve bâkî ve dâimî bir tarla ve mülkü kazanmak veya kaybetmek da'vâsı başına açılmış. Eğer îmân vesikasını ((belgesini)) sağlam elde etmezse kaybedecek. Ve bu asırda, maddiyûnluk ((materyalizm)) tâunuyla ((vebasıyla)) çoklar o da'vâsını kaybediyor. Hattâ bir ehl‑i keşf ve tahkîk ((kalp gözü açık, hakikati araştıran bir zat)), bir yerde kırk vefiyâttan ((ölüden)) yalnız birkaç tanesi kazandığını sekerâtta ((can çekişme anında)) müşâhede etmiş ((görmüş)); ötekiler kaybetmişler. Acaba bu kaybettiği da'vânın yerini, bütün dünya saltanatı o adama verilse doldurabilir mi?"
P6 = "İşte o da'vâyı kazandıracak olan hizmetleri ve yüzde doksanına o da'vâyı kaybettirmeyen hàrika bir da'vâ vekilini ((avukatı)), o işte çalıştıran vazifeleri bırakıp ebedî dünyada kalacak gibi âfâkî mâlâyaniyât ((dışarıdaki boş işler)) ile iştigâl etmek ((uğraşmak)) tam bir akılsızlık bildiğimizden, biz Risale‑i Nur şâkirdleri ((talebeleri)), herbirimizin yüz derece aklımız ziyâde ((fazla)) olsa da ancak bu vazifeye sarfetmek lâzımdır diye kanâatimiz var."
P7 = "Ey hapis musîbetinde benim yeni kardeşlerim! Sizler, benim ile beraber gelen eski kardeşlerim gibi Risale‑i Nur’u görmemişsiniz. Ben onları ve onlar gibi binler şâkirdleri şâhid göstererek derim ve isbât ederim ve isbât etmişim ki: O büyük da'vâyı yüzde doksanına kazandıran ve yirmi senede yirmi bin adama o da'vânın kazancının vesikası ve senedi ve berâtı ((resmî belgesi)) olan îmân-ı tahkîkîyi ((delille, araştırarak ulaşılan imanı)) eline veren ve Kur'ân-ı Hakîm’in mu'cize-i maneviyesinden ((manevî mucizesinden)) neş'et edip ((doğup)) çıkan ve bu zamanın birinci bir da'vâ vekili bulunan Risale-i Nur’dur."
P8 = "Bu on sekiz senedir benim düşmanlarım ve zındıklar ((dinsizler)) ve maddiyûnlar ((materyalistler)), aleyhimde gayet gaddârâne desîselerle ((acımasız hilelerle)) hükûmetin bazı erkânlarını ((ileri gelenlerini)) iğfal ederek ((kandırarak)) bizi imha için bu defa gibi eskide dahi hapislere, zindânlara soktukları hâlde, Risale‑i Nur’un çelik kalesinde yüz otuz parça cihâzâtından ((parçasından, risalesinden)) ancak iki-üç parçasına ilişebilmişler. Demek avukat tutmak isteyen onu elde etse yeter."
P9 = "Hem korkmayınız, Risale‑i Nur yasak olmaz; hükûmet-i cumhûriyenin meb'ûsları ((milletvekilleri)) ve erkânlarının ellerinde mühim risaleleri iki-üçü müstesnâ ((hariç)) olarak serbest geziyorlardı. İnşâallâh, bir zaman hapishâneleri tam bir ıslahhâne ((insanı düzelten terbiye yeri)) yapmak için bahtiyar müdürler ve memurlar, o nurları mahpuslara, ekmek ve ilâç gibi tevzî' edecekler ((dağıtacaklar))."

D = {
 "id": "gencler-asa-1",
 "grup": "Gençlerle Asâ-yı Mûsâ",
 "kitap": "Asâ-yı Mûsâ",
 "baski": "Asâ-yı Mûsâ, Meyve Risalesi, Dördüncü Mes'ele · sayfalar eRisale’ye göre",
 "ses_kipleri": ["ozet"],
 "baslik": "Gençlerle Asâ-yı Mûsâ 1: Ömrün Nereye Gidiyor?",
 "ozet": "Bir saatlik gençlik sohbeti: Ekran süresi bildirimi, savaş yıllarında radyoya koşan insanlar ve Üstad’ın “hiç sormuyorum” cevabı, suya atılan taşın halkaları gibi iç içe daireler, internet paketi gibi biten ömür sermayesi, yorum savaşları, dünya kadar bir mülkün davası, iyi bir avukat ve bir hapishaneden çıkan umut.",
 "kilit": {"kod": None, "not": "Mecit kardeşin gençler sohbeti hazırlığı. Önce kendisi çalışacak; hazır olunca açılacak inşallah."},
 "okunus": {},
 "plan": {
  "baslik": "Sohbet planı (yaklaşık 60 dakika)",
  "acilis": "Telefonunu çıkar, ekran süresine bak. Dün kaç saat? Bu saatlerin kaçı gerçekten senin hayatınla ilgiliydi?",
  "noktalar": [
   {"mesaj": "(5 dk) Açılış: Ekran süresi bildirimi. Ömür bir sermaye ve her gün harcanıyor.", "hikaye": "Pazar akşamı gelen “Ekran süren bu hafta…” bildirimi.", "bolum": 1},
   {"mesaj": "(7 dk) Soru: Dünya savaştayken Üstad neden haber sormuyor?", "hikaye": "Radyo başına koşan insanlar; bugün bildirim, canlı yayın ve haber akışı.", "bolum": 2},
   {"mesaj": "(9 dk) İç içe daireler: En küçük dairede en büyük vazife var.", "hikaye": "Suya atılan taşın halkaları; sınavdan önceki gece transfer haberleri.", "bolum": 3},
   {"mesaj": "(8 dk) Büyük dairenin cazibesi: Ömrü öldürür, insanı zulme ortak eder.", "hikaye": "Sonsuz kaydırma; yorum savaşlarında taraf tutmak.", "bolum": 4},
   {"mesaj": "(9 dk) Asıl dava: Dünya kadar ebedî bir mülkü kazanmak ya da kaybetmek.", "hikaye": "Büyük bir mirasın davası ve elindeki belge.", "bolum": 5},
   {"mesaj": "(8 dk) İyi bir avukat: Tahkikî iman ve Risale-i Nur.", "hikaye": "“Neden inanıyorsun?” diye soran sınıf arkadaşı.", "bolum": 6},
   {"mesaj": "(7 dk) Hapisten gelen umut: Çelik kale ve ıslahhâne.", "hikaye": "Denizli Hapishanesi’nde değişen mahpuslar.", "bolum": 7},
   {"mesaj": "(7 dk) Kapanış: Senin küçük dairen hangisi?", "hikaye": "Haftanın görevi: Her gün 15 dakika küçük daireye.", "bolum": 8}
  ],
  "kapanis": "Ömrümüz bir sermaye ve herkesinki sınırlı. Büyük dairenin gürültüsü bizi kendi küçük dairemizden çekip almak istiyor. Bu hafta telefonunu her gün 15 dakika kenara koy ve o vakti kendi daireni güzelleştirmeye ver: kalbine, ailene, imanına."
 },
 "gencler": {
  "tr": {
   "ozet": [
    "İkinci Dünya Savaşı sürerken herkes radyo başına koşuyor. Üstad ise hiç haber sormuyor. Talebeleri şaşırıp nedenini soruyor.",
    "Üstad diyor ki: Ömür sermayesi az, yapılacak lüzumlu iş çok. Hayat iç içe daireler gibi: kalbin, evin, mahallen, ülken, bütün dünya. En küçük dairede en büyük ve kalıcı vazife var.",
    "Büyük dairenin haberleri çekicidir; insanı kendi vazifesinden alır, ömrünü boşa harcatır, hatta onu zalim bir tarafın taraftarı yapar.",
    "Savaştan daha büyük bir dava var: Herkes iman sayesinde ebedî bir mülkü kazanacak ya da kaybedecek. O davayı kazandıran şey, delile dayanan sağlam imandır."
   ],
   "sorular": [
    "Dün telefonunda geçirdiğin vaktin ne kadarı senin küçük daireni ilgilendiriyordu?",
    "Hiç bir haberi ya da kavgayı takip ederken, farkında olmadan bir tarafı tutup onun yanlışını hoş gördüğün oldu mu?",
    "“Neden inanıyorsun?” diye sorulsa, kendi cümlelerinle ne cevap verirdin?"
   ],
   "gorev": "Bu hafta her gün telefonunu 15 dakika kenara koy ve o vakti küçük dairene ver: bir namaz, bir sayfa Risale, annene bir yardım, bir arkadaşa iyi bir söz."
  },
  "nl": {
   "ozet": [
    "Tijdens de Tweede Wereldoorlog rent iedereen naar de radio. Bediüzzaman vraagt echter nooit naar het nieuws. Zijn leerlingen zijn verbaasd en vragen waarom.",
    "Hij antwoordt: het kapitaal van ons leven is klein en er is veel belangrijk werk te doen. Het leven bestaat uit cirkels in elkaar: je hart, je huis, je buurt, je land, de hele wereld. In de kleinste cirkel ligt de grootste en blijvende taak.",
    "Het nieuws uit de grote cirkel is aantrekkelijk. Het haalt je weg van je eigen taak, laat je je leven verspillen en maakt je soms zelfs supporter van een onrechtvaardige partij.",
    "Er is een zaak die groter is dan de oorlog: iedereen zal door het geloof een eeuwig bezit winnen of verliezen. Wat die zaak laat winnen, is een sterk geloof dat op bewijzen rust."
   ],
   "sorular": [
    "Hoeveel van de tijd die je gisteren op je telefoon doorbracht, ging over jouw eigen kleine cirkel?",
    "Heb je ooit nieuws of een ruzie gevolgd en ongemerkt partij gekozen, waardoor je het onrecht van die kant goedpraatte?",
    "Als iemand je vraagt: “Waarom geloof jij?”, wat zou je dan in je eigen woorden antwoorden?"
   ],
   "gorev": "Leg deze week je telefoon elke dag 15 minuten weg en geef die tijd aan je kleine cirkel: een gebed, een bladzijde Risale, je moeder helpen, een goed woord voor een vriend."
  }
 },
 "bolumler": [
  {"baslik": "Bu sohbette ne var?", "giris": True, "aciklama": [
    "Bugün yeni bir kitaba başlıyoruz: Asâ-yı Mûsâ, yani Hz. Mûsâ’nın asası. Hz. Mûsâ asasını taşa vurunca su fışkırmıştı, denize vurunca deniz yarılmıştı. Üstad bu kitaba iman delillerinin o asa gibi her engeli açtığını anlatmak için bu ismi vermiş.",
    "Kitabın birinci kısmı Meyve Risalesi. Üstad bu risaleyi İkinci Dünya Savaşı yıllarında, haksız yere konduğu Denizli Hapishanesi’nde, oradaki mahpuslar için yazdı. Hapishanenin bir meyvesi olduğu için adı Meyve Risalesi.",
    "Bugün onun Dördüncü Mesele’sini okuyacağız. Konusu bizim çağımıza çok yakın: Dünyada çok büyük olaylar olurken insan neyle meşgul olmalı? Haberler, savaşlar, gündem… Bunlar mı daha önemli, yoksa başka bir şey mi?",
    "Bu sohbetin sonunda kendimize bir soru soracağız: Benim ömrüm nereye gidiyor?"
  ]},
  {"baslik": "Açılış: Ekran süresi bildirimi", "aciklama": [
    "Pazar akşamları telefonlarımıza bir bildirim gelir: “Bu hafta ekran süren ortalama günde şu kadar saat.” Çoğumuz o bildirimi görünce biraz şaşırırız, sonra hemen kaydırıp geçeriz.",
    "Şimdi bir dakikalığına o sayıyı ciddiye alalım. Günde birkaç saat, bir haftada bir iş günü kadar, bir yılda haftalarca eder. Bu saatlerin ne kadarı gerçekten bizim hayatımızla ilgili? Ne kadarı başka insanların kavgaları, başka ülkelerin haberleri, hiç tanımadığımız ünlülerin hayatları?",
    "Üstad bugün okuyacağımız mesele bunu söylüyor: Ömür bir sermayedir. Sermaye, ticarete başlamak için elinde olan paradır. Onu nereye harcarsan, kazancın oradan gelir. Ömrümüz de böyle: Her gün harcanıyor ve geri gelmiyor.",
    "Efendimiz (s.a.v.) bunu çok kısa bir cümleyle söylemiş: “İki nimet vardır ki insanların çoğu onlarda aldanmıştır: sağlık ve boş vakit.” (Buhârî) Aldanmak, değerli bir şeyi ucuza satmak demek. Boş vaktimizi ucuza satıyor muyuz?"
  ], "ornek": [
    "Bir genç bir gece “Beş dakika bakıp uyuyacağım” diye yatağa uzanıyor. Bir video, sonra bir tane daha… Saate bakıyor, gece ikiyi geçmiş. Ne izlediğini sorsan, üç tanesini bile hatırlamıyor. Üç saat gitmiş, elinde hiçbir şey kalmamış.",
    "İnternet paketini düşün. Ayın başında 10 GB veriyor. Gereksiz videoları otomatik oynatmaya bırakırsan, ayın ortasında paket bitiyor; tam yol tarifi lazım olduğunda internetin yok. Ömür de böyle bir paket. Fark şu: Bunun yeni ayı yok."
  ]},
  {"baslik": "Soru: Dünya savaşta, sen niye sormuyorsun?", "sayfa": 32, "metin": [P1], "aciklama": [
    "Yıl 1939. İkinci Dünya Savaşı başlamış, bütün dünya altüst. Türkiye savaşa girecek mi, girmeyecek mi, kimse bilmiyor. O zamanın en hızlı haber aracı radyo. İnsanlar radyonun başına toplanıyor; hatta Üstad’ın dediğine göre bazı dindar ve âlim kimseler cemaati ve camiyi bırakıp radyo dinlemeye koşuyor.",
    "Üstad ise elli gündür bir kere bile sormamış. Talebeleri şaşırıyor ve iki soru soruyor: Birincisi, bundan daha büyük bir olay mı var? İkincisi, bununla uğraşmanın bir zararı mı var?",
    "Parantez içindeki not da ilginç: “Şimdi yedi seneden geçti, aynı hâl.” Yani yıllar geçmiş, Üstad hâlâ aynı yerde duruyor. Bu bir anlık tavır değil, bir hayat tarzı.",
    "Üstad önce ikinci soruya, yani zararına cevap veriyor; sonra birinci soruya, yani daha büyük olaya geçiyor. Biz de onun sırasıyla gideceğiz."
  ], "ornek": [
    "Bugün radyoya koşmamıza gerek yok; haber cebimizde. Bir yerde bir olay olsa, iki dakika sonra telefonumuz titriyor: canlı yayın, video, yorum, tartışma. Haber bize koşuyor. Bu yüzden Üstad’ın sorusu bugün 1939’dan bile daha önemli.",
    "Bir arkadaş grubunda biri sürekli gündemi konuşuyor: hangi ülke ne yaptı, hangi siyasetçi ne dedi, hangi ünlü kiminle kavga etti. Bir gün biri ona soruyor: “Peki sen bu hafta annene ne yaptın, namazların nasıl gidiyor?” Bir an susuyor. Talebelerin Üstad’a sorduğu sorunun tersi bu."
  ]},
  {"baslik": "İç içe daireler", "sayfa": 32, "metin": [P2], "aciklama": [
    "Üstad cevabına bir cümleyle başlıyor: “Ömür sermayesi pek azdır; lüzumlu işler pek çoktur.” Bütün meselenin özeti bu cümlede.",
    "Sonra bir resim çiziyor: İç içe halkalar. En içte kalbin ve miden, yani senin iç dünyan ve bedenin. Onun dışında evin ve ailen. Sonra mahallen, şehrin. Sonra ülken. Sonra bütün insanlık ve bütün dünya.",
    "Her dairede bir vazifemiz olabilir. Ama Üstad çok önemli bir kural koyuyor: En küçük dairede en büyük, en önemli ve kalıcı vazife var. En büyük dairede ise en küçük, geçici ve arada bir yapılan vazife var. Yani daire büyüdükçe vazifen küçülüyor; daire küçüldükçe vazifen büyüyor. Ters orantı.",
    "Neden? Çünkü kendi kalbinden, kendi namazından, kendi ailenden sen sorumlusun; bunu senin yerine kimse yapamaz. Ama bir ülkenin savaşını sen yönetmiyorsun. Orada senin elinden gelen dua ve imkân varsa küçük bir yardım; gerisi senin vazifen değil."
  ], "ornek": [
    "Durgun bir suya bir taş at. Taşın düştüğü yerde küçük bir halka oluşur, sonra daha büyükleri yayılır. En güçlü dalga ortadakidir; dışa doğru gittikçe halkalar zayıflar. Senin etkin de böyle: En çok kendi kalbini ve evini değiştirebilirsin.",
    "Yarın matematik sınavı var. Bir öğrenci bütün akşamını İspanya’daki bir futbolcunun transfer haberlerini okumakla geçiriyor: Kaç milyon? Hangi takım? Sabah sınava hazırlıksız giriyor. Transfer onun büyük dairesiydi; sınav ise küçük dairesiydi. Futbolcu o gece onun için bir dakika bile düşünmedi."
  ]},
  {"baslik": "Büyük dairenin cazibesi", "sayfa": 32, "metin": [P3], "aciklama": [
    "Şimdi zararına geldik. Büyük daire çekicidir, parlaktır, heyecanlıdır. Savaş, kavga, skandal, son dakika… Kendi küçük dairemiz ise sıradan görünür: namaz, ders, ev işi, annemizin hatırı.",
    "Üstad diyor ki: Büyük dairenin bu çekiciliği insanı küçük dairesindeki lüzumlu ve önemli hizmetten koparır; onu faydasız ve kendisini ilgilendirmeyen işlerle meşgul eder. Sonuç: Hayat sermayesi boş yere harcanır, kıymetli ömür kıymetsiz şeylerde öldürülür. Dikkat edin, Üstad “vakit geçirmek” demiyor, “ömrü öldürmek” diyor.",
    "Bir zarar daha var: Savaşı merakla takip eden, kalbiyle bir tarafı tutmaya başlar. Sonra o tarafın zulmünü hoş görür ve bu şekilde zulmüne ortak olur. Yani sadece vakit kaybetmiyor, kalbini de kirletiyor.",
    "Bu, mazlumları umursamamak demek değil. Zulme uğrayanlara dua etmek, elimizden gelen yardımı yapmak bizim vazifemiz. Üstad’ın uyardığı şey, saatlerce merakla takip edip vaktimizi öldürmek ve bir tarafın zulmünü alkışlamaktır. Efendimiz şöyle buyurmuş: “Kişinin kendisini ilgilendirmeyen şeyi bırakması, Müslümanlığının güzelliğindendir.” (Tirmizî)"
  ], "ornek": [
    "Sosyal medya uygulamaları sonsuz kaydırma ile yapılmıştır; aşağıda hep bir video daha var. Bunu yapan mühendisler senin orada ne kadar uzun kalacağını ölçüyor. Yani o çekicilik tesadüf değil; senin vaktini almak için tasarlanmış. Üstad’ın “câzibedârlık” dediği şey bugün bir sektör olmuş.",
    "Bir videonun altında iki grup kavga ediyor. Sen de bir tarafı tutuyorsun. Önce sadece okuyorsun, sonra beğeniyorsun, sonra sen de bir yorum yazıyorsun. Bir süre sonra kendi tarafının hakaretlerine bile gülmeye başlıyorsun. Üstad’ın dediği bu: Önce merak, sonra taraftarlık, sonra zulme ortaklık."
  ]},
  {"baslik": "Savaştan büyük dava", "sayfa": 32, "metin": [P4, P5], "aciklama": [
    "Şimdi birinci soruya cevap: “Bu savaştan daha büyük bir olay mı var?” Üstad diyor ki: Evet, var. Hem de bütün dünyaya hâkim olma kavgasından daha önemli bir dava. Bu dava herkesin, özellikle de Müslümanların başına açılmış.",
    "O kadar büyük bir dava ki, bir insanın Almanya ve İngiltere kadar gücü ve serveti olsa ve aklı da olsa, hiç düşünmeden hepsini o davayı kazanmak için harcardı.",
    "Peki nedir bu dava? Peygamberlerin, evliyanın ve insanlığın yol göstericilerinin hep birlikte haber verdiği şu hakikat: Herkes, iman karşılığında yeryüzü kadar büyük, bağlarla ve köşklerle süslü, hiç bitmeyecek bir mülkü kazanacak ya da kaybedecek. Bu mülk cennettir.",
    "Bu davayı kazanmanın belgesi imandır. Belgesi sağlam olmayan kaybeder. Üstad bu asırda maddeciliğin, yani “Sadece madde var, gerisi yok” düşüncesinin bir veba gibi yayıldığını ve birçok insana bu davayı kaybettirdiğini söylüyor. Sonra çok sarsıcı bir soru soruyor: Bu davayı kaybeden birine bütün dünya saltanatı verilse, o kaybın yerini doldurabilir mi?"
  ], "ornek": [
    "Büyük bir miras davası düşün. Sana koca bir arazi kalmış, ama karşı taraf itiraz ediyor. Mahkeme yarın. Elinde tapu var mı, sağlam mı? Böyle bir günden önceki gece kimse başkasının davasını televizyondan izlemez; herkes kendi belgesine bakar. Üstad diyor ki: Herkesin böyle bir davası var ve o mahkeme her gün biraz daha yaklaşıyor.",
    "Bir futbolcu dünyanın en büyük kulübüyle sözleşme imzalıyor; milyonlar kazanıyor, herkes onu konuşuyor. Ama ömür bitince o sözleşmenin hiçbir maddesi onunla gelmiyor. Bütün dünya saltanatı bile, ebedî bir mülkün yanında bir oyuncak kadar kalıyor."
  ]},
  {"baslik": "İyi bir avukat: Tahkikî iman", "sayfa": 33, "metin": [P6, P7], "aciklama": [
    "Üstad bu davayı kazandıracak hizmetleri bırakıp, sanki dünyada sonsuza kadar kalacakmış gibi boş ve kendisini ilgilendirmeyen işlerle uğraşmayı “tam bir akılsızlık” olarak görüyor. Hatta diyor ki: Yüz kat daha fazla aklımız olsa, onu da bu vazifeye harcamamız lazım.",
    "Sonra hapishanedeki yeni kardeşlerine dönüyor ve bu davayı kazandıran bir avukattan söz ediyor: Risale-i Nur. Risale-i Nur kendi kendine bir şey değil; Kur’ân’ın manevî mucizesinden doğmuş bir tefsir. Yirmi yılda yirmi bin kişiye bu davanın belgesini vermiş.",
    "O belgenin adı “îmân-ı tahkîkî”, yani delille, araştırarak ulaşılan iman. Bir de “îmân-ı taklîdî” var: “Annem babam böyle inanıyor, ben de inanıyorum.” Taklidî iman da imandır ve kıymetlidir; ama fırtınaya dayanıksızdır. Tahkikî iman ise “Neden?” sorusuna cevabı olan imandır.",
    "Bugün özellikle gençler için bu çok önemli. Okulda, internette, arkadaş çevresinde imana karşı birçok soru çıkıyor. Cevabını bilmeyen genç ya susuyor ya da kalbinde bir şüphe ile eve dönüyor. Risale-i Nur’un bu çağda yaptığı şey tam olarak bu: Kur’ân’ın delillerini aklın anlayacağı şekilde göstermek."
  ], "ornek": [
    "Biyoloji dersinde bir sınıf arkadaşın sana dönüyor: “Sen gerçekten Allah’a inanıyor musun? Neden?” İki cevap verebilirsin. Biri: “Ailem böyle.” Öbürü: “Şu hücreye bak; içinde bir kütüphane kadar bilgi var ve hepsi yerli yerinde. Bilgi bilgisiz olmaz, sanat sanatkârsız olmaz.” İkinci cevap tahkikî imanın bir parçası.",
    "Ehliyet sınavını düşün. Biri soruların cevaplarını ezberlemiş; soru biraz değişince şaşırıyor. Öbürü trafik kurallarının mantığını anlamış; soru nasıl gelirse gelsin cevaplıyor. Taklidî iman ezbere, tahkikî iman anlamaya benzer."
  ]},
  {"baslik": "Hapishaneden gelen umut", "sayfa": 33, "metin": [P8, P9], "aciklama": [
    "Bu satırları yazan kişi o sırada hapiste. Üstad diyor ki: On sekiz yıldır düşmanlarım, dinsizler ve maddeciler hileler kurup devletin bazı ileri gelenlerini kandırdılar ve bizi defalarca hapislere attırdılar. Ama Risale-i Nur bir çelik kale gibi; yüz otuz risalesinden sadece iki üçüne dokunabildiler.",
    "Sonra hapishanedeki arkadaşlarını teselli ediyor: “Korkmayın, Risale-i Nur yasak olmaz.” Milletvekillerinin ve devlet büyüklerinin ellerinde bile serbestçe dolaşıyor.",
    "Ve bir umut cümlesi: İnşallah bir gün mutlu müdürler ve memurlar, hapishaneleri gerçek birer ıslahhâneye, yani insanı düzelten yerlere çevirmek için bu nurları mahpuslara ekmek ve ilaç gibi dağıtacaklar.",
    "Bu umut boşa çıkmadı. Üstad başka bir yerde anlatır: Bu Meyve Risalesi Denizli Hapishanesi’ne girdikten sonra üç dört ay içinde iki yüzden fazla mahpus öyle değişti ki, üç dört adam öldürmüş biri, tahtakurusunu bile öldürmekten çekinir oldu. Üstad hapishaneye “Medrese-i Yûsufiyye”, yani Hz. Yûsuf’un okulu diyordu."
  ], "ornek": [
    "Genç bir futbolcu ağır bir sakatlık geçiriyor ve bir yıl evde kalıyor. Önce çok bunalıyor; telefonla, oyunlarla vakit öldürüyor. Sonra bir gün Kur’ân öğrenmeye karar veriyor. Bir yıl sonra yeniden sahaya çıktığında hem sakatlığı iyileşmiş hem de Kur’ân okumayı öğrenmiş. Zor bir dönem onun Medrese-i Yûsufiyye’si oldu.",
    "Hz. Yûsuf kuyuya atıldı, sonra haksız yere zindana kondu. Ama zindanda bile yanındaki mahpuslara Allah’ı anlattı. Üstad da aynısını yaptı. Hayatımızda bazen kendimizi bir “hapiste” gibi hissederiz: kötü bir okul dönemi, yalnızlık, hastalık. Asıl soru, o dönemi neye çevirdiğimiz."
  ]},
  {"baslik": "Kapanış: Senin küçük dairen", "aciklama": [
    "Dördüncü Mesele’yi bitirdik. Özetleyelim: Ömür sermayesi az, lüzumlu işler çok. En küçük dairede, yani kendi kalbimizde ve evimizde, en büyük vazife var. Büyük dairenin gürültüsü bizi oradan çekip almak istiyor; ömrümüzü öldürüyor, hatta bizi zulme ortak ediyor.",
    "Savaşlardan, gündemden daha büyük bir dava var: iman ile ebedî bir mülkü kazanmak. O davayı kazandıran belge de delile dayanan sağlam iman.",
    "Kur’ân bize bunu Asr sûresinde anlatır: “Zamana yemin olsun ki insan gerçekten ziyandadır. Ancak iman edip salih amel işleyenler, birbirlerine hakkı ve sabrı tavsiye edenler başka.” (Asr, 1-3) Zaman geçiyor; zarardan kurtulan, onu iman ve iyilikle dolduranlar.",
    "Haftanın görevi: Bu hafta her gün telefonunu 15 dakika kenara koy ve o vakti küçük dairene ver: bir namaz, bir sayfa Risale, annene bir yardım, kardeşine güzel bir söz. Gelecek hafta o 15 dakikaların neye dönüştüğünü konuşalım inşallah."
  ], "ornek": [
    "Bir genç her sabah uyanınca ilk iş telefonuna bakıyordu: haberler, mesajlar, videolar. Bir gün ilk on dakikayı başka bir şeye vermeye karar verdi: namaz, sonra pencereden dışarı bakıp bir “Elhamdülillah”. Birkaç hafta sonra şöyle dedi: “Günüm ben başlattığım için artık benim günüm gibi hissediyorum.”",
    "Bir anne çocuğunun odasının kapısını açıyor. Oğlu kulaklıkla bir tartışma yayını izliyor. Annesi sadece şunu soruyor: “Bugün nasılsın oğlum?” Genç kulaklığı çıkarıyor ve ilk defa uzun uzun konuşuyorlar. Bütün dünyanın tartışması, o bir dakikalık sohbetten daha önemli değildi."
  ]}
 ],
 "sorular": [
  "Dün telefonunda geçirdiğin vaktin ne kadarı senin küçük daireni ilgilendiriyordu?",
  "Bir haberi ya da kavgayı takip ederken farkında olmadan bir tarafı tutup onun yanlışını hoş gördüğün oldu mu?",
  "“Neden inanıyorsun?” diye sorulsa, kendi cümlelerinle ne cevap verirdin?",
  "Hayatında zor bir dönem olsa, onu nasıl bir Medrese-i Yûsufiyye’ye çevirebilirsin?"
 ],
 "kaynaklar": [
  "Bediüzzaman Said Nursî, Asâ-yı Mûsâ, Birinci Kısım (Meyve Risalesi), Dördüncü Mes'ele. Risale metni eRisale’den (s. 32-33), lügatler bizim.",
  "Denizli Hapishanesi’ndeki değişim: Üstad’ın kendi anlatımı (Şuâlar ve Tarihçe-i Hayat).",
  "Âyet: Asr, 1-3 (meal).",
  "Hadisler: “İki nimet vardır ki insanların çoğu onlarda aldanmıştır: sağlık ve boş vakit”: Buhârî, Rikak 1. “Kişinin kendisini ilgilendirmeyen şeyi bırakması, Müslümanlığının güzelliğindendir”: Tirmizî, Zühd 11; İbn Mâce, Fiten 12.",
  "Açıklamalar ve örnekler, 16–26 yaş gençlere sohbet için kendi cümlelerimizle yazıldı."
 ]
}

UST = '''/* ============================================================
   SOHBET: {baslik}

   Gençlerle Asâ-yı Mûsâ dizisi: Mecit kardeşin ailenin gençlerine (16–26 yaş) bir saatlik sohbeti.
   Risale metni eRisale’den (Asâ-yı Mûsâ, Meyve Risalesi, Dördüncü Mes'ele, s. 32-33); lügatler bizim.
   Mecit metni kendisi okur, Celil (ses_kipleri: ozet) sadece açıklama ve örnekleri okur.
   plan: dakikalı sohbet akışı. gencler: Türkçe/Felemenkçe kısa kart (sesli okunmaz).
   Üretim: python3 araclar/gencler/yap_asa4.py KOD
   ============================================================ */

'''
D['kilit']['kod'] = ozet(D['id'])
js = UST.format(baslik=D['baslik']) + 'RISALE.dersEkle(' + json.dumps(D, ensure_ascii=False, indent=1) + ');\n'
open(f"{REPO}/dersler/{D['id']}.js", 'w').write(js)
say = sum(len(x) for b in D['bolumler'] for k in ('metin', 'aciklama', 'ornek') for x in b.get(k, []))
print(D['id'], 'toplam', say)
