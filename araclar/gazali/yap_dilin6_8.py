# Gazâlî – Dilin Âfetleri 6-8 (İhyâ 3/125-136)
# Kullanım: python3 yap_d6_8.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Gazâlî – Dilin Âfetleri'
KITAP = 'İhyâü Ulûmi’d-Dîn'
BASKI = 'sayfalar Dâru’l-Ma’rife baskısına göre (3. cilt)'
KILIT_NOT = 'Mecit kardeşin Gazâlî hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
KAYNAK_ORTAK = [
    'Gazâlî, İhyâü Ulûmi’d-Dîn, Kitâbu Âfâti’l-Lisân (Dâru’l-Ma’rife, Beyrut, 3. cilt). Metin, Arapça aslından bizim yaptığımız sade bir çeviridir; bazı yerler kısaltılmıştır. Arapça dijital metin: OpenITI külliyatı (Shamela 9472).',
    'Hadislerin değerlendirmesi: Hâfız Irâkî, el-Muğnî an hamli’l-esfâr (İhyâ’daki hadislerin tahrici). Senedi zayıf olan rivayetler metne alınmadı.',
]

# ------------------------------------------------------------------
D6 = {
 "id": "dilin-afetleri-6",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 6: Şiir ve Şaka",
 "ozet": "Dokuzuncu ve onuncu âfet: Güzeli güzel, çirkini çirkin olan şiir ve tadı kaçınca kalbi öldüren şaka. “Ben şaka yaparım ama doğrudan başka bir şey söylemem”, Ebû Umeyr’in serçesi, Hz. Âişe ile yarış ve ölçüyü kaçırmanın tehlikesi.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "إِنَّ مِنَ الشِّعْرِ حِكْمَةً": "İnne mine’ş-şi‘ri hikmeh."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste kötü sözü ve laneti okuduk. Bu derste daha hafif görünen, hatta çoğu zaman güzel olan iki şeye geliyoruz: şiir ve şaka.",
    "Gazâlî ikisini de yasaklamıyor. Şiirin güzeli güzel, çirkini çirkindir. Şaka da az ve doğru olursa sünnettir. Ama ikisinde de bir tehlike var: ölçüyü kaçırmak ve ona dalıp gitmek.",
    "Bu derste Peygamber Efendimiz’in şakalarından tatlı örnekler de okuyacağız. Onun şakaları bize, bir müminin nasıl hem neşeli hem ağırbaşlı olabileceğini gösteriyor."
  ]},
  {"baslik": "Dokuzuncu âfet: Şiir", "sayfa": 125, "metin": [
    "Şarkının haram ve helal olanını “Semâ‘ Kitabı”nda anlattık; burada tekrar etmiyoruz. Şiire gelince: O bir sözdür; güzeli güzel, çirkini çirkindir. Ama kendini tamamen ona vermek kötülenmiştir.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Birinizin içinin, onu çürütecek kadar irinle dolması, şiirle dolmasından daha hayırlıdır.” (Buhârî, Müslim)",
    "Mesrûk’a bir şiir beytini sordular; hoşlanmadı. Sebebini sorunca, “Amel defterimde şiir bulunmasından hoşlanmam” dedi. Büyüklerden birine de bir şiir sorulduğunda, “Bunun yerine zikir koyayım; Allah’ı anmak şiirden hayırlıdır” dedi.",
    "Kısacası, içinde çirkin bir söz yoksa şiir okumak ve yazmak haram değildir. Peygamber Efendimiz şöyle buyurmuştur:",
    "إِنَّ مِنَ الشِّعْرِ حِكْمَةً ((“Şiirin bir kısmı hikmettir.” Buhârî))",
    "Evet, şiirin maksadı övmek, yermek ve gönül duygularını anlatmaktır; içine yalan da girebilir. Peygamber Efendimiz, Hassân b. Sâbit’e kâfirleri hicvetmesini emretmiş ve “Onları hicvet; Cebrâil seninle beraberdir” buyurmuştur. (Buhârî, Müslim)",
    "Şiirdeki abartı, haram olmakta yalan gibi değildir. Mesela bir şair cömert bir adamı övüp “Elinde canından başka bir şey olmasa, isteyene onu da verirdi” derse, bu cömertliğin en uç hâlinin bir tarifidir. Abartı şiirin sanatındandır; ondan bu sözün olduğu gibi inanılması kastedilmez."
  ], "aciklama": [
    "Gazâlî şiir hakkında çok dengeli konuşuyor: Şiir bir sözdür. İçindeki söz güzelse güzeldir, çirkinse çirkindir. Mesele kalıp değil, içeriktir.",
    "İrin hadisi korkutucu görünür ama âlimler onu şöyle anlamışlardır: Kalbi tamamen şiirle dolup Kur’ân’a, zikre, ilme yer kalmayan kimseyi anlatır. Yani yasak olan şiir değil, şiirin bütün kalbi kaplamasıdır.",
    "“Şiirin bir kısmı hikmettir” hadisi de bunun öbür yüzü. Yunus Emre’nin, Mevlânâ’nın, Bürde sahibi Busîrî’nin şiirleri asırlardır kalpleri ihya ediyor. Hassân b. Sâbit’e Mescid-i Nebevî’de bir minber kurulmuş ve oradan şiir okumuştur.",
    "Şiirdeki abartı hakkındaki ölçü de çok yerinde: “Ayı kıskandıran yüz” diyen bir şaire kimse “Yalan söyledin” demez. Çünkü herkes bunun bir benzetme olduğunu bilir."
  ], "ornek": [
    "Bir genç bütün gün kulağında şarkılarla dolaşıyor; Kur’ân okumaya, bir sohbet dinlemeye vakti kalmıyor. Mesele müzik ya da şiir değil; kalbin tamamen onunla dolmasıdır. İrin hadisinin korkuttuğu hâl budur.",
    "Bir başka genç ise “Sevdim seni Mabûdum” ilahisini dinlerken gözleri doluyor, sonra kalkıp namaz kılıyor. Aynı sanat, birini Allah’tan uzaklaştırıyor, öbürünü Allah’a yaklaştırıyor. Gazâlî’nin dediği gibi: Güzeli güzel, çirkini çirkin."
  ]},
  {"baslik": "Abbâs b. Mirdâs’ın şiiri", "sayfa": 126, "metin": [
    "Peygamber Efendimiz Huneyn günü ganimetleri dağıtırken Kureyş’in ve Arapların ileri gelenlerine yüzer deve verdi. Abbâs b. Mirdâs’a ise daha az verdi. Bunun üzerine Abbâs bir şiir okudu. Şiirinin sonunda şöyle diyordu:",
    "“Ne Bedr ne de Hâbis, bir toplulukta Mirdâs’tan üstün değildi. Ben de onlardan aşağı değildim. Bugün kimi alçaltırsan, o bir daha yükselmez.”",
    "Bunun üzerine Peygamber Efendimiz ona da yüz deveyi tamamladı. (Müslim)"
  ], "aciklama": [
    "Bu hikâye, Efendimiz’in şiire ve şaire nasıl baktığını gösteriyor. Abbâs b. Mirdâs bir şiirle kırgınlığını söyledi; Efendimiz kızmadı, onun gönlünü aldı.",
    "Burada şiir, kalbin kırgınlığını edepli bir dille anlatmanın aracı oldu. Kavga etmek, bağırıp çağırmak yerine bir şiir… Ve karşılık olarak bir gönül alma.",
    "Bu da bize şunu öğretiyor: Söz, nasıl söylenirse öyle karşılık bulur. Kırgınlığımızı bile güzel bir dille söyleyebiliriz."
  ], "ornek": [
    "Bir torun, dedesinin kendisini unuttuğunu düşünüyor ve ona küçük bir şiir yazıp bırakıyor: “Dedemin dizinde yerim var mı hâlâ?” Dede şiiri okuyunca gözleri doluyor ve torununu bağrına basıyor. Kızgın bir sözün yapamayacağını bir şiir yaptı.",
    "Bir eş, eşine kırgınlığını kavgayla değil, küçük bir notla anlatıyor. O not, bin kavgadan daha çok şey değiştiriyor."
  ]},
  {"baslik": "Onuncu âfet: Şaka", "sayfa": 126, "metin": [
    "Şakanın aslı kötülenmiş ve yasaklanmıştır; ancak az bir miktarı bundan müstesnadır.",
    "Şöyle diyebilirsin: “Münakaşada eziyet var; çünkü onda kardeşi yalanlamak ya da cahil yerine koymak vardır. Şaka ise bir hoşluktur; onda gönül açılması, kalp ferahlığı vardır. Neden yasaklansın?” Bil ki yasaklanan, şakada aşırıya gitmek ya da ona devam etmektir.",
    "Devam etmek, oyun ve eğlenceyle meşgul olmaktır. Oyun mubahtır, ama ona sürekli devam etmek kötülenmiştir. Aşırıya gitmek ise çok gülmeyi doğurur. Çok gülmek kalbi öldürür, bazı hâllerde kin doğurur, heybeti ve ağırbaşlılığı düşürür. Bunlardan uzak olan şaka ise kötülenmez.",
    "Peygamber Efendimiz’e “Ya Resûlallah, sen bizimle şakalaşıyorsun” dediler. Şöyle buyurdu: “Ben doğrudan başka bir şey söylemem.” (Tirmizî) Ama onun gibisi şaka yapar ve doğrudan başka bir şey söylemez. Başkası ise şaka kapısını açınca, maksadı ne şekilde olursa olsun insanları güldürmek olur.",
    "Hz. Ömer şöyle demiştir: “Çok gülenin heybeti azalır. Şaka yapan hafife alınır. Bir şeyi çok yapan onunla tanınır. Sözü çok olanın hatası çok olur. Hatası çok olanın hayâsı azalır. Hayâsı azalanın takvası azalır. Takvası azalanın kalbi ölür.”"
  ], "aciklama": [
    "Gazâlî şakayı tamamen yasaklamıyor; ama ona iki sınır koyuyor: aşırılık ve devamlılık. Arada bir yapılan, doğru, kimseyi incitmeyen şaka sünnettir. Sürekli şaka yapmak ve her şeyi şakaya vurmak ise kalbi öldürür.",
    "Peygamber Efendimiz’in “Ben şakada da doğrudan başka bir şey söylemem” sözü, bütün şakaların ölçüsüdür. Bugün çoğumuzun şakası ya bir yalana ya da birinin kusuruna dayanır. Efendimiz’in şakası ise doğruydu ve kimseyi incitmiyordu.",
    "Peygamber Efendimiz şöyle de buyurmuştur: “Çok gülmeyin; çünkü çok gülmek kalbi öldürür.” (İbn Mâce)",
    "Hz. Ömer’in sözü bir zincir gibi: Çok gülmekle başlayan bir yol, adım adım kalbin ölümüne kadar gidiyor. İlk halkayı kontrol eden, zinciri de kontrol eder."
  ], "ornek": [
    "İş yerinde her şeyi şakaya vuran bir arkadaşımız var. Başlangıçta herkes ona gülüyor. Ama bir gün ciddi bir şey söylediğinde kimse onu ciddiye almıyor. Hz. Ömer’in “Bir şeyi çok yapan onunla tanınır” sözü onu anlatıyor.",
    "Bir babanın çocuklarıyla arada bir şakalaşması evin neşesidir. Ama her sözü alaycı olan bir baba, çocuklarının gözünde zamanla saygınlığını kaybeder. Ölçü, tatlı ve az olmaktır."
  ]},
  {"baslik": "Gülmek ve tebessüm", "sayfa": 127, "metin": [
    "Gülmek, âhiretten gaflete delalet eder. Peygamber Efendimiz şöyle buyurmuştur: “Benim bildiklerimi bilseydiniz az güler, çok ağlardınız.” (Buhârî, Müslim)",
    "Bir adam kardeşine şöyle dedi: “Kardeşim, cehenneme uğrayacağın sana haber verildi mi?” “Evet” dedi. “Oradan çıkacağın da haber verildi mi?” “Hayır” dedi. “O hâlde bu gülme niye?” Rivayete göre o adam ölünceye kadar bir daha gülerken görülmedi.",
    "Vüheyb b. Verd, bir Ramazan bayramında gülen bir topluluğa baktı ve şöyle dedi: “Eğer bunlar bağışlanmışlarsa, bu şükredenlerin yapacağı iş değildir. Bağışlanmamışlarsa, bu korkanların yapacağı iş değildir.”",
    "Muhammed b. Vâsi‘ şöyle demiştir: “Cennette ağlayan bir adam görsen, onun ağlamasına şaşmaz mısın?” “Evet” dediler. “Dünyada gülüp de nereye gideceğini bilmeyen, ondan daha şaşılacak durumdadır.”",
    "Gülmenin kötülenen kısmı, kahkahaya boğulmaktır. Övülen kısmı ise dişlerin göründüğü ama sesin duyulmadığı tebessümdür. Peygamber Efendimiz’in gülmesi de böyleydi. Hz. Âişe şöyle der: “Resûlullah’ı, küçük dili görünecek şekilde kahkahayla gülerken hiç görmedim; o sadece tebessüm ederdi.” (Buhârî)"
  ], "aciklama": [
    "Bu bölümdeki büyüklerin sözleri ilk bakışta çok sert görünebilir: Hiç gülmemek, bayramda bile gülmeyi kınamak… Gazâlî bunları, kalbin âhireti unutmamasını hatırlatmak için naklediyor. Ama asıl ölçüyü sonda veriyor: Kötülenen kahkahadır; tebessüm ise sünnettir.",
    "Peygamber Efendimiz en güler yüzlü insandı. Sahabe onu hep tebessüm eder hâlde görürdü. Ama kahkaha atmazdı. Yani mesele, sevinci yasaklamak değil; sevinci ölçülü yaşamaktır.",
    "Vüheyb’in sözü bayramı yasaklamak değildir; bayramda sevinmek sünnettir. Onun uyarısı, sevincin gaflete dönmemesidir. Bayram sevinci, şükürle karışık bir sevinç olmalıdır.",
    "“Benim bildiklerimi bilseydiniz” hadisi bize âhiretin ciddiyetini hatırlatır. Kahkaha atarken bile kalbin bir köşesinde bu bilgi durmalıdır."
  ], "ornek": [
    "Bir düğünde herkes kahkahalarla gülüyor, bir dede ise sadece tebessüm ederek oturuyor. Kimse onu soğuk bulmuyor; aksine onun tebessümünde bir huzur, bir ağırlık var. Efendimiz’in tebessümü de böyle bir tebessümdü.",
    "Bir komedi programı izleyip saatlerce kahkaha atmak… Ertesi sabah kalktığımızda içimizde bir boşluk hissederiz. Kalp, kahkahadan değil, huzurdan beslenir."
  ]},
  {"baslik": "Efendimiz’in şakaları", "sayfa": 128, "metin": [
    "Şöyle diyebilirsin: “Resûlullah’tan ve ashabından şaka nakledilmiştir; o hâlde nasıl yasaklanır?” Derim ki: Eğer Resûlullah’ın ve ashabının gücü yettiği şeye senin de gücün yeterse, yani şaka yapıp doğrudan başka bir şey söylemezsen, kimsenin kalbini incitmezsen, aşırıya gitmezsen ve onu nadiren yaparsan, sana bir sakıncası yoktur. Ama insanın şakayı bir meslek edinip ona devam etmesi, aşırıya gitmesi ve sonra Resûlullah’ın yaptığını delil getirmesi büyük bir hatadır. Bazı küçük günahlar ısrarla büyük günah olur; bazı mubahlar da ısrarla küçük günah olur.",
    "Enes şöyle anlatır: Bir adam Resûlullah’tan kendisini bir deveye bindirmesini istedi. Efendimiz, “Seni bir deve yavrusuna bindireceğim” buyurdu. Adam, “Ya Resûlallah, deve yavrusunu ne yapayım?” dedi. Efendimiz, “Deveyi de deve doğurmaz mı?” buyurdu. (Ebû Dâvûd, Tirmizî)",
    "Yaşlı bir kadın Efendimiz’e gelip “Allah’a dua et de beni cennete koysun” dedi. Efendimiz, “Ey falanın annesi, cennete yaşlı kadın girmez” buyurdu. Kadın ağlayarak dönünce şöyle buyurdu: “Ona söyleyin, oraya yaşlı olarak girmeyecek. Çünkü Allah Teâlâ ‘Biz onları yeniden yarattık, onları bakire kıldık’ buyuruyor.” (Vâkıa, 35-36) (Tirmizî, Şemâil)",
    "Enes şöyle anlatır: Ebû Talha’nın Ebû Umeyr adında küçük bir oğlu vardı. Efendimiz onlara gelir ve “Ebû Umeyr, serçecik ne yaptı?” derdi. O serçe, çocuğun oynadığı küçük bir kuştu. (Buhârî, Müslim)",
    "Hz. Âişe şöyle anlatır: Bir yolculukta Resûlullah ile koşu yaptık; onu geçtim. Sonra kilo aldığım bir zamanda yine yarıştık; bu sefer o beni geçti ve “Bu, o yarışın karşılığı” buyurdu. (Ebû Dâvûd)"
  ], "aciklama": [
    "Gazâlî’nin cevabı çok dengeli: Efendimiz’in şakası beş şartı taşıyordu: doğruydu, kimseyi incitmiyordu, ölçülüydü, nadirdi ve faydalıydı. Bu şartları taşıyan şaka sünnettir.",
    "“Deveyi de deve doğurmaz mı?” şakası ne kadar zarif! Hem güldürüyor hem doğru, hem de adamın isteğini karşılıyor. Efendimiz ona gerçekten bir deve verdi.",
    "Yaşlı kadının hikâyesi ise şakanın arkasında bir müjde saklıyor: Cennete herkes genç girecek. Efendimiz kadını ağlattığı gibi bırakmadı; hemen müjdesini verdi.",
    "Ebû Umeyr’in serçesi bize Efendimiz’in çocuklarla nasıl ilgilendiğini gösteriyor: Bir çocuğun kuşunu soruyor, kuş ölünce onu teselli ediyor. Peygamber bile bir çocuğun derdine eğiliyor.",
    "Hz. Âişe ile koşu ise aile içindeki neşeyi gösteriyor. Efendimiz, eşiyle oyun oynayan, onunla yarışan, ona gülen bir eşti."
  ], "ornek": [
    "Bir babanın küçük oğluna “Yarın seni kuş uçuracağım” deyip ertesi gün ona bir uçurtma alması… Hem şaka hem doğru, hem sevinç. Efendimiz’in deve şakası gibi.",
    "Bir anne, çocuğunun kaybolan oyuncağını gerçekten önemseyip onunla birlikte arar. Bir oyuncak çocuk için dünyadır. Efendimiz’in “Serçecik ne yaptı?” sorusu, bir çocuğun dünyasına saygıdır."
  ]},
  {"baslik": "Merhamet etmeyene merhamet edilmez", "sayfa": 129, "metin": [
    "Ebû Hureyre şöyle anlatır: Peygamber Efendimiz torunu Hasan b. Ali’yi öptü. Yanında Akra‘ b. Hâbis vardı. Akra‘, “Benim on çocuğum var, hiçbirini öpmedim” dedi. Efendimiz ona baktı ve şöyle buyurdu: “Merhamet etmeyene merhamet edilmez.” (Buhârî, Müslim)",
    "Efendimiz’in bu tatlı şakalarının çoğu hanımları ve çocuklarla nakledilmiştir. Bu, onun hazlarına yönelmesinden değil, onların kalplerinin zayıflığına karşı bir tedaviydi.",
    "Suhayb’ın gözü ağrıyordu ve hurma yiyordu. Efendimiz ona, “Gözün ağrıyorken hurma mı yiyorsun?” dedi. Suhayb, “Ya Resûlallah, öbür taraftan yiyorum” dedi. Efendimiz tebessüm etti. (İbn Mâce)",
    "İşte bunlar, ara sıra yapılırsa mubah olan tatlı şakalardır; sürekli değil. Onlara devam etmek kötülenmiş bir eğlencedir ve kalbi öldüren gülmenin sebebidir."
  ], "aciklama": [
    "Gazâlî burada çok ince bir şey söylüyor: Efendimiz’in şakalarının çoğu kadınlar ve çocuklarlaydı. Bu bir tesadüf değil, bir merhametti. Çocuklar ve kalbi kırılgan olanlar, şakayla, yumuşaklıkla, neşeyle daha kolay ısınırlar.",
    "Akra‘ b. Hâbis’in sözü bir zihniyeti gösteriyor: Çocuklarını öpmeyi, onlarla şakalaşmayı ağırbaşlılığa aykırı sanmak. Efendimiz’in cevabı bu zihniyeti tamamen yıkıyor: Merhamet, ağırbaşlılığın zıddı değil; tam merkezidir.",
    "Suhayb’ın cevabı da çok tatlı: Hem şaka hem doğru. Efendimiz’in tebessümü de onun bu zekâsına bir takdirdir. Yani şakanın her iki tarafı da doğru söyleyince, sohbet bir neşe kaynağı olur."
  ], "ornek": [
    "Bazı babalar çocuklarını sevdiklerini söylemekten, onları öpmekten çekinir; “Şımarır” derler. Akra‘ b. Hâbis de öyle düşünüyordu. Ama Efendimiz torununu herkesin önünde öptü. Bir babanın öpücüğü, bir çocuğun ömür boyu taşıyacağı bir hazinedir.",
    "Hasta bir arkadaşı ziyarete gittik. Hep hastalıktan konuşmak yerine küçük, tatlı bir şakayla yüzünü güldürmek… Bazen bir tebessüm, ilaç kadar şifa verir."
  ]}
 ],
 "sorular": [
  "Dinlediğin ve okuduğun şiirler, ilahiler ve şarkılar kalbini Allah’a mı yaklaştırıyor, uzaklaştırıyor mu? Bu hafta neyi değiştirebilirsin?",
  "Senin şakaların Efendimiz’in beş şartını (doğru olmak, incitmemek, ölçülü olmak, nadir olmak, faydalı olmak) taşıyor mu?",
  "Bu hafta çocuklarına ya da ailene Efendimiz’in “Serçecik ne yaptı?” sorusundaki gibi nasıl bir ilgi gösterebilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyet: Vâkıa, 35-36.',
  'Hadisler: “İçinin irinle dolması şiirle dolmasından hayırlıdır”: Buhârî, Edeb; Müslim, Şiir. “Şiirin bir kısmı hikmettir”: Buhârî, Edeb. Hassân’a “Onları hicvet; Cebrâil seninle”: Buhârî, Bed’ü’l-halk; Müslim, Fezâilü’s-Sahâbe. Abbâs b. Mirdâs: Müslim, Zekât. “Ben doğrudan başka bir şey söylemem”: Tirmizî, Birr. “Çok gülmeyin; çok gülmek kalbi öldürür”: İbn Mâce, Zühd. “Benim bildiklerimi bilseydiniz…”: Buhârî, Rikak; Müslim, Salât. Efendimiz’in tebessümü: Buhârî, Edeb. Deve yavrusu: Ebû Dâvûd, Edeb; Tirmizî, Birr. Yaşlı kadın: Tirmizî, Şemâil. Ebû Umeyr’in serçesi: Buhârî, Edeb; Müslim, Âdâb. Hz. Âişe ile koşu: Ebû Dâvûd, Cihâd. “Merhamet etmeyene merhamet edilmez”: Buhârî, Edeb; Müslim, Fezâil. Suhayb ve hurma: İbn Mâce, Tıb.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (Ebû Kebîr el-Hüzelî’nin şiiri ve Hz. Âişe; “Kardeşinle şakalaşma”; “Araplar şiiri bırakmaz”; deve üzerindeki bedevi; geniş elbise şakası; gözdeki beyazlık; Sevde ile harîre; Dahhâk b. Süfyân; Nuaymân’ın hediyeleri) metne alınmadı. Havvât b. Cübeyr’in hikâyesi, uzunluğu sebebiyle kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D7 = {
 "id": "dilin-afetleri-7",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 7: Alay, Sır ve Söz",
 "ozet": "On birinci, on ikinci ve on üçüncü âfet: İnsanlarla alay etmek, birinin sırrını açmak ve tutulmayacak bir söz vermek. Hz. Âişe’nin taklidi, “Etrafına bakınarak söylenen söz emanettir”, Hz. Fâtıma’nın sakladığı sır ve münafığın alametleri.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "يَا أَيُّهَا الَّذِينَ آمَنُوا لَا يَسْخَرْ قَوْمٌ مِنْ قَوْمٍ عَسَى أَنْ يَكُونُوا خَيْرًا مِنْهُمْ": "Yâ eyyühe’llezîne âmenû lâ yeshar kavmun min kavmin asâ en yekûnû hayran minhum."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste şiir ve şakayı okuduk; şakanın ölçüsünü öğrendik. Bu derste şakanın ölçüsü kaçınca ne olduğunu göreceğiz: alay.",
    "Sonra iki âfet daha okuyacağız: Birinin bize emanet ettiği sırrı açmak ve tutmayacağımız bir söz vermek. Üçü de insanlar arasındaki güveni yıkan âfetlerdir.",
    "Gazâlî bu bölümleri kısa anlatıyor. Biz de açıklamalarda, sır tutmanın güzel örneklerini sahih hadislerden ekledik."
  ]},
  {"baslik": "On birinci âfet: Alay", "sayfa": 130, "metin": [
    "Alay etmek, birine eziyet verdiği sürece haramdır. Allah Teâlâ buyurur:",
    "يَا أَيُّهَا الَّذِينَ آمَنُوا لَا يَسْخَرْ قَوْمٌ مِنْ قَوْمٍ عَسَى أَنْ يَكُونُوا خَيْرًا مِنْهُمْ ((“Ey iman edenler! Bir topluluk bir başka toplulukla alay etmesin; belki onlar kendilerinden daha hayırlıdır. Kadınlar da kadınlarla alay etmesin; belki onlar kendilerinden daha hayırlıdır.” Hucurât, 11))",
    "Alayın manası, birini hafife almak, küçük görmek ve onun ayıplarını, eksiklerini güldürecek şekilde ortaya koymaktır. Bu bazen onun hareketini ya da sözünü taklit ederek olur, bazen de işaretle, imayla. Alay edilen kişinin yanında yapılırsa buna gıybet denmez; ama içinde gıybetin manası vardır.",
    "Hz. Âişe şöyle anlatır: Birini taklit ettim. Peygamber Efendimiz bana şöyle buyurdu: “Bana şu kadar şu kadar dünya verilse bile, birini taklit etmeyi istemem.” (Ebû Dâvûd, Tirmizî)",
    "İbn Abbâs, “Bu nasıl bir kitapmış, küçük büyük hiçbir şeyi bırakmadan saymış!” (Kehf, 49) âyetini şöyle açıklamıştır: “Küçük, bir mü’minle alay ederek tebessüm etmektir; büyük ise ona kahkahayla gülmektir.” Bu, insanlara gülmenin günahlardan, hatta büyük günahlardan sayıldığına işarettir.",
    "Abdullah b. Zem‘a şöyle anlatır: Resûlullah bir hutbesinde, insanların istemeden yellenen birine gülmesi hakkında onlara öğüt verdi ve şöyle buyurdu: “Biriniz, kendisinin de yaptığı bir şeye niçin güler?” (Buhârî, Müslim)"
  ], "aciklama": [
    "Âyetin gerekçesi çok derin: “Belki onlar kendilerinden daha hayırlıdır.” Alay eden, kendini üstün görür. Ama Allah katında kimin daha hayırlı olduğunu bilmeyiz. Belki güldüğümüz kişi, Allah’ın sevdiği bir kuldur.",
    "Hz. Âişe’ye verilen cevap çok etkileyici: Bütün dünya verilse bile birini taklit etmek istemem. Bugün televizyonlarda, sosyal medyada insanların konuşmasını, yürüyüşünü, aksanını taklit edip gülmek bir eğlence hâline geldi. Efendimiz’in ölçüsü ise net.",
    "Abdullah b. Zem‘a hadisi de çok insanî: Herkesin başına gelebilecek bir şeye gülmek… Efendimiz, insanlara kendi insanlıklarını hatırlatıyor: “Sen de yapmıyor musun?”",
    "Gazâlî bir ayrım da yapıyor: Kendisiyle şakalaşılmasından hoşlanan, kendini güldürmeyi seven birine şaka yapmak alay sayılmaz; bu şaka bölümüne girer. Haram olan, karşıdakinin incindiği alaydır."
  ], "ornek": [
    "Sınıfta kekeme bir çocuk var. Arkadaşları onun konuşmasını taklit edip gülüyorlar. Çocuk o günden sonra derste hiç parmak kaldırmıyor. Alayın bir insanın hayatından neler alıp götürdüğünü biz çoğu zaman bilmeyiz.",
    "Bir düğünde yaşlı bir amca dans etmeye çalışıyor, bazıları gülüp telefonla çekiyor. O video belki internette dolaşacak. Âyetin sorusunu soralım: Belki o amca, Allah katında hepimizden daha hayırlıdır."
  ]},
  {"baslik": "Neye gülüyoruz?", "sayfa": 131, "metin": [
    "Bütün bunlar, başkasını küçük görmeye ve onu hafife alarak ona gülmeye dayanır. Allah Teâlâ’nın “Belki onlar kendilerinden daha hayırlıdır” sözü de buna dikkat çeker: Onu küçük görüp hafife alma; belki o senden hayırlıdır.",
    "Bu, ancak bundan incinen kimse hakkında haramdır. Ama kendini başkalarının güldüğü biri hâline getiren, hatta kendisine gülünmesinden hoşlanan kimseye yapılan alay, şaka kısmına girer. Onun kötülenen ve övülen yanlarını daha önce anlattık.",
    "Haram olan, alay edilen kişiyi incitecek şekilde küçük görmektir. Çünkü bunda onu hor görmek ve hafife almak vardır. Bu bazen, konuşurken karıştırıp düzgün söyleyemediği sözüne gülmekle olur; bazen yazısına, yaptığı işe ya da dağınık hareketlerine gülmekle; bazen de boyu kısaysa ya da bir kusuru varsa onun yüzüne ve yaratılışına gülmekle. Bunların hepsine gülmek, yasaklanan alaya girer."
  ], "aciklama": [
    "Gazâlî alayın en sık görülen alanlarını sayıyor: konuşma, yazı, iş, hareket ve yaratılış. Dikkat edelim: Bunların çoğu insanın elinde olmayan şeylerdir. Kimse kekeme, kısa boylu ya da çirkin olmayı seçmez.",
    "Yaratılışa gülmek ise en tehlikelisidir; çünkü aslında Yaratan’ın sanatına gülmektir. O yüzü, o bedeni Allah yaratmıştır.",
    "“Lakap takmak” da bu âfetin bir çeşididir. Aynı âyetin devamı şöyledir: “Birbirinize kötü lakaplar takmayın.” (Hucurât, 11) Okullarda, mahallelerde takılan lakaplar bazen insanın ömür boyu taşıdığı bir yara olur."
  ], "ornek": [
    "Yeni Türkçe öğrenen bir gelin, kelimeleri yanlış söylüyor ve aile sofrada gülüyor. Gelin gülümsüyor ama o akşam odasında ağlıyor. Biz eğlendiğimizi sanıyoruz; ama Gazâlî’nin dediği gibi, birinin dağınık sözüne gülmek alayın ta kendisidir.",
    "Hollanda’da büyüyen bir çocuğumuz Türkçeyi aksanlı konuşuyor; Türkiye’ye gidince akrabalar ona gülüyor. Çocuk bir daha Türkçe konuşmak istemiyor. Bir kahkaha, bir dili bile çocuğun kalbinden silebilir."
  ]},
  {"baslik": "On ikinci âfet: Sırrı açmak", "sayfa": 131, "metin": [
    "Sırrı açmak yasaklanmıştır; çünkü onda eziyet vardır, tanıdıkların ve dostların hakkını hafife almak vardır.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Bir adam bir söz söyler, sonra etrafına bakınırsa, o söz bir emanettir.” (Ebû Dâvûd, Tirmizî)"
  ], "aciklama": [
    "Hadis çok ince bir ölçü veriyor: Birinin bize bir şey söylerken etrafına bakınması, “Bunu kimse duymasın” demesi demektir. O an, söylediği söz bize bir emanet olur. Emaneti açmak ise hıyanettir.",
    "Sahabe sır tutmanın en güzel örneklerini vermiştir. Enes b. Mâlik küçük bir çocukken Efendimiz onu bir işe göndermişti. Eve geç kalınca annesi sordu: “Ne işti?” Enes, “Bu bir sırdır” dedi. Annesi de “Resûlullah’ın sırrını kimseye söyleme” dedi. Enes yıllar sonra şöyle der: “Onu birine söyleseydim, sana söylerdim.” (Müslim)",
    "Hz. Fâtıma’nın hikâyesi de öyle: Efendimiz vefatından önce ona bir şey fısıldadı; ağladı. Sonra bir şey daha fısıldadı; güldü. Hz. Âişe ne olduğunu sorduğunda Fâtıma, “Resûlullah’ın sırrını açmam” dedi. Ancak Efendimiz vefat ettikten sonra anlattı: Önce vefatının yaklaştığını, sonra da ailesinden ona ilk kavuşacak kişinin kendisi olduğunu söylemişti. (Buhârî, Müslim)",
    "Hz. Ebû Bekir de, Hz. Ömer ona kızı Hafsa ile evlenmeyi teklif ettiğinde cevap vermemişti. Sonra Efendimiz Hafsa ile evlenince, “Resûlullah’ın onu andığını biliyordum; onun sırrını açmak istemedim” dedi. (Buhârî)"
  ], "ornek": [
    "Bir arkadaşımız bize evliliğindeki bir sıkıntıyı anlatıyor, “Aramızda kalsın” diyor. Birkaç gün sonra başka bir sofrada “Bilmiyor musunuz, onların arası açıkmış” diye bir cümle ağzımızdan kaçıyor. O cümle belki bir evliliği değil ama bir dostluğu bitirir.",
    "WhatsApp’ta bir kişinin bize özelden yazdığı mesajın ekran görüntüsünü bir gruba atmak… Bugünün en yaygın sır ifşası budur. Hadisteki “etrafına bakınmak”, bugün “özelden yazmak” demektir."
  ]},
  {"baslik": "On üçüncü âfet: Tutulmayan söz", "sayfa": 131, "metin": [
    "Dil, söz vermeye çok çabuk koşar. Sonra nefis çoğu zaman vefa göstermez; böylece söz, sözünden dönmeye dönüşür. Bu da nifak alametlerindendir.",
    "Büyüklerden biri, “Bir adam bir başkasıyla buluşmak için sözleşir de o gelmezse ne yapmalı?” diye soruldu. “Bir sonraki namazın vakti girinceye kadar onu bekler” dedi. İbn Mes‘ûd da hiçbir söz vermez ki “inşallah” demesin. Doğrusu da budur.",
    "Sonra kesin bir söz verildiği anlaşılırsa, imkânsız olmadıkça ona vefa etmek gerekir. Söz verirken onu yerine getirmemeye niyetliyse, bu nifakın ta kendisidir.",
    "Ebû Hureyre’nin rivayet ettiğine göre Peygamber Efendimiz şöyle buyurmuştur: “Münafığın alameti üçtür: Konuşunca yalan söyler, söz verince sözünde durmaz, kendisine bir şey emanet edilince hıyanet eder. Oruç tutsa, namaz kılsa ve Müslüman olduğunu iddia etse bile.” (Buhârî, Müslim)",
    "Abdullah b. Amr’ın rivayet ettiğine göre de şöyle buyurmuştur: “Dört şey kimde bulunursa o tam bir münafıktır. Kimde bunlardan biri bulunursa, onu bırakıncaya kadar onda nifaktan bir haslet vardır: Kendisine bir şey emanet edilince hıyanet eder, konuşunca yalan söyler, söz verince sözünden döner, tartışınca haddi aşar.” (Buhârî, Müslim)",
    "Bu hüküm, sözünden dönmeye niyetli olana ya da hiçbir mazeret olmadan sözünü tutmayana göredir. Ama sözünü tutmaya kararlı olup da kendisine onu engelleyen bir mazeret çıkan kişi münafık olmaz; başına nifakın görüntüsü gelse bile. Yine de insan, nifakın hakikatinden sakındığı gibi görüntüsünden de sakınmalı, zaruret olmadan kendini mazur saymamalıdır."
  ], "aciklama": [
    "Gazâlî ilk cümlede çok gerçekçi bir şey söylüyor: Dil, söz vermeye çok hızlı koşar. “Tamam, yarın gelirim”, “Hallederim”, “Söz veriyorum” demek çok kolaydır. Ama nefis, o sözün ağırlığını sonra hisseder.",
    "İbn Mes‘ûd’un “inşallah” demesi hem bir edep hem bir korumadır. Kur’ân da bunu öğretir: “Hiçbir şey için ‘Ben bunu yarın yapacağım’ deme; ancak ‘Allah dilerse’ de.” (Kehf, 23-24) Ama “inşallah”ı sözünü tutmamanın bahanesi yapmak da ayrı bir yanlıştır.",
    "Münafık hadisleri çok sarsıcı: Namaz kılsa, oruç tutsa bile… Yani ibadet yapan biri de bu hasletleri taşıyabilir. Bu yüzden her birimiz kendi hayatımıza bakmalıyız: Sözümü tutuyor muyum?",
    "Gazâlî’nin son ayrımı da çok adil: Gerçek bir mazeret yüzünden sözünü tutamayan münafık değildir. Kur’ân, İsmâil aleyhisselâmı “sözüne sadık” diye över. (Meryem, 54) Bir mü’minin sözü de böyle olmalıdır."
  ], "ornek": [
    "Bir baba çocuğuna “Hafta sonu seni parka götüreceğim” diyor. Hafta sonu geliyor, yorgun, unutuyor. Çocuk kapıda ayakkabılarını giymiş bekliyor. Bir söz, bir çocuğun güvenini ya inşa eder ya yıkar.",
    "Bir arkadaşımıza “Saat yedide oradayım” diyoruz ve yedi buçukta geliyoruz. “Trafik vardı” diyoruz. Bazen gerçekten mazerettir; ama her seferinde ise, Gazâlî’nin dediği gibi, kendimizi zaruret olmadan mazur sayıyoruz demektir."
  ]}
 ],
 "sorular": [
  "Son zamanlarda birinin konuşmasına, aksanına ya da hâline güldüğün oldu mu? Âyetin sorusunu kendine sor: “Belki o benden daha hayırlıdır.”",
  "Sana emanet edilen bir sırrı koruyabiliyor musun? Enes’in ve Hz. Fâtıma’nın örneğinden ne öğreniyorsun?",
  "Bu hafta verdiğin sözleri bir yere yaz. Hafta sonunda kaçını tuttuğuna bak."
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Hucurât, 11; Kehf, 23-24 ve 49; Meryem, 54.',
  'Hadisler: Hz. Âişe’nin taklidi: Ebû Dâvûd, Edeb; Tirmizî, Kıyâmet. Abdullah b. Zem‘a hadisi: Buhârî, Tefsîr; Müslim, Cennet. “Etrafına bakınarak söylenen söz emanettir”: Ebû Dâvûd, Edeb; Tirmizî, Birr. Enes’in sırrı: Müslim, Fezâilü’s-Sahâbe. Hz. Fâtıma’nın sırrı: Buhârî, Menâkıb; Müslim, Fezâilü’s-Sahâbe. Hz. Ebû Bekir ve Hafsa: Buhârî, Nikâh. Münafığın üç alameti: Buhârî, Îmân; Müslim, Îmân. Dört haslet: Buhârî, Îmân; Müslim, Îmân.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (alay edenlere cennet kapısının açılıp kapanması; “Kardeşini tövbe ettiği bir günahla ayıplayan…”; “Söz arasındaki konuşma emanettir”; “Söz vermek bir hediyedir”; “Söz borç gibidir”; üç gün bekleme rivayeti; “asâ” deme; Ebu’l-Heysem ve Huneyn’deki seksen koyun rivayetleri; “Vefa niyetiyle söz verene günah yoktur”) metne alınmadı.'
 ]
}

# ------------------------------------------------------------------
D8 = {
 "id": "dilin-afetleri-8",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 8: Yalan",
 "ozet": "On dördüncü âfet: Sözde ve yeminde yalan. Doğruluğun cennete, yalanın ateşe götürmesi, kabirdeki yalancının azabı, çocuğa verilen sahte söz, yalan yeminle satılan mal ve büyüklerin doğruluk ölçüleri.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "إِنَّ الصِّدْقَ يَهْدِي إِلَى الْبِرِّ وَإِنَّ الْبِرَّ يَهْدِي إِلَى الْجَنَّةِ": "İnne’s-sıdka yehdî ile’l-birr, ve inne’l-birra yehdî ile’l-cenneh."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Dilin âfetlerinin belki de en bilineni olan yalana geldik. Gazâlî yalanı “günahların en çirkinlerinden ve ayıpların en kötülerinden” sayıyor.",
    "Bu derste yalanın kötülüğüne dair hadisleri ve büyüklerin sözlerini okuyacağız. Ticarette yalan yemin, çocuğa söylenen yalan, insanları güldürmek için söylenen yalan…",
    "Gazâlî yalan bahsine çok geniş yer ayırır. Bir sonraki derste de yalanın ruhsat verildiği istisnai yerleri ve dolaylı konuşmanın (maârîz) inceliklerini okuyacağız."
  ]},
  {"baslik": "Doğruluk cennete götürür", "sayfa": 132, "metin": [
    "On dördüncü âfet sözde ve yeminde yalandır. Yalan, günahların en çirkinlerinden ve ayıpların en kötülerindendir.",
    "Hz. Ebû Bekir, Resûlullah’ın vefatından sonra bir hutbe okudu ve şöyle dedi: “Geçen yıl Resûlullah şu benim durduğum yerde aramızda ayağa kalktı” dedi, sonra ağladı. Sonra şöyle dedi: “Yalandan sakının; çünkü yalan fücurla beraberdir, ikisi de ateştedir.” (İbn Mâce)",
    "Abdullah b. Mes‘ûd’un rivayet ettiğine göre Peygamber Efendimiz şöyle buyurmuştur:",
    "إِنَّ الصِّدْقَ يَهْدِي إِلَى الْبِرِّ وَإِنَّ الْبِرَّ يَهْدِي إِلَى الْجَنَّةِ ((“Doğruluk iyiliğe götürür, iyilik de cennete götürür.”))",
    "“Kişi doğru söyleye söyleye Allah katında sıddîk diye yazılır. Yalan ise kötülüğe götürür, kötülük de ateşe götürür. Kişi yalan söyleye söyleye Allah katında yalancı diye yazılır.” (Buhârî, Müslim)",
    "Peygamber Efendimiz şöyle de buyurmuştur: “Kardeşine, onun sana inandığı bir söz söylemen ve senin ona yalan söylemen ne büyük bir hıyanettir.” (Ahmed b. Hanbel)"
  ], "aciklama": [
    "Hz. Ebû Bekir’in hutbesi çok dokunaklı: Efendimiz’in vefatından bir yıl sonra onun durduğu yerde duruyor, onu hatırlayıp ağlıyor ve ilk söylediği şey yalandan sakındırmak oluyor. Sıddîk lakabını taşıyan sahabinin hutbesi, doğruluğa davetle başlıyor.",
    "İbn Mes‘ûd hadisi bir yol haritası çiziyor: Doğruluk bir kapıdır; arkasından iyilikler gelir, o iyilikler cennete götürür. Yalan da bir kapıdır; arkasından kötülükler gelir. İnsan yalanı bir kez söyler, sonra onu örtmek için ikinciyi, üçüncüyü söyler.",
    "“Yazılır” kelimesi çok önemli. Bir insan defalarca yalan söyleyince, bu artık onun kimliği olur. Allah katında “kezzâb”, yani çok yalancı diye anılır. Doğruluk da öyle: Defalarca doğru söyleyen, “sıddîk” olur.",
    "Son hadis yalanın en acı tarafını gösteriyor: Yalan, sana güvenen birine söylenir. Güvenmeyen birine yalan söylenmez ki! Yani her yalan, bir güvenin ihanetidir."
  ], "ornek": [
    "Bir çocuk vazoyu kırıyor ve “Kedi kırdı” diyor. Anne inanıyor. Sonra çocuk her hatasını bir başkasına yüklemeye başlıyor. Yıllar sonra o çocuk büyüyor ve hatasını kabul edemeyen bir yetişkin oluyor. Yalan “söyleye söyleye” bir kimliğe dönüşür.",
    "Bir arkadaşımız bize her şeyi anlatır, biz de onun her sözüne inanırız. Bir gün yalan söylediğini öğreniyoruz. O günden sonra doğru söylediklerine de şüpheyle bakıyoruz. Hadisin dediği gibi: Yalan, güvenene yapılan bir ihanettir."
  ]},
  {"baslik": "Ticarette yalan yemin", "sayfa": 133, "metin": [
    "Peygamber Efendimiz şöyle buyurmuştur: “Üç kişi vardır ki Allah kıyamet günü onlarla konuşmaz, onlara bakmaz, onları temize çıkarmaz; onlar için acı bir azap vardır: Verdiğini başa kakan, malını yalan yeminle satmaya çalışan ve elbisesini kibirle yerde sürüyen.” (Müslim)",
    "Yine şöyle buyurmuştur: “Bir kimse Allah adına yemin eder de içine sivrisinek kanadı kadar bir yalan katarsa, bu kıyamet gününe kadar onun kalbinde bir leke olur.” (Tirmizî)",
    "Yine şöyle buyurmuştur: “Kim bir Müslümanın malını haksız yere almak için günah olan bir yemin ederse, Allah’a, O ona öfkeli olduğu hâlde kavuşur.” (Buhârî, Müslim)",
    "Yine şöyle buyurmuştur: “İnsanları güldürmek için konuşup yalan söyleyene yazıklar olsun! Ona yazıklar olsun, ona yazıklar olsun!” (Ebû Dâvûd, Tirmizî)"
  ], "aciklama": [
    "Ticaret yalanın en çok girdiği alanlardan biridir. “Bu fiyata başka yerde bulamazsın”, “Vallahi zararına veriyorum”, “Son tane kaldı” gibi sözler pazarda, dükkânda çok sık duyulur. Hadis bunların ağırlığını gösteriyor: Allah kıyamet günü böyle birine bakmayacak.",
    "Sivrisinek kanadı hadisi çok ince: Yeminin içine çok küçük bir yalan katmak bile kalpte bir leke bırakır. Yani “ufak bir abartı” diye geçtiğimiz şey, kalbimizde iz bırakır.",
    "Güldürmek için yalan söyleyene üç kere “yazıklar olsun” denmesi de çok dikkat çekici. Fıkra anlatmak, bir olayı süsleyip anlatmak masum gibi görünür. Ama olmayan bir şeyi olmuş gibi anlatıp insanları güldürmek, Efendimiz’in üç kere uyardığı bir şeydir.",
    "Bunun ölçüsü şudur: Herkesin uydurma olduğunu bildiği bir hikâye ya da temsil, yalan değildir; çünkü kimse onu gerçek sanmaz. Ama “Dün gerçekten başıma geldi” deyip uydurmak yalandır."
  ], "ornek": [
    "Bir pazarcı domatesin iyilerini üste, ezilmişlerini alta koyuyor ve “Hepsi bu kalite, vallahi” diyor. Müşteri eve gidince poşetin altını görüyor. O pazarcı belki o gün biraz fazla kazandı; ama hem bir müşteri kaybetti hem de kalbine bir leke düştü.",
    "Bir arkadaş sohbetinde biri, başından geçmemiş komik bir olayı “Geçen gün bana oldu” diye anlatıyor; herkes gülüyor. Masum bir eğlence gibi görünüyor, ama Efendimiz’in üç kere “yazıklar olsun” dediği şey budur."
  ]},
  {"baslik": "Kabirdeki yalancı", "sayfa": 134, "metin": [
    "Peygamber Efendimiz uzun bir rüyasını anlatırken şöyle buyurmuştur: “İki melek gelip beni götürdüler. Sırtüstü yatan bir adama ve başında elinde demir bir kanca tutan bir adama vardık. Kancayı onun bir yanağına sokuyor, yanağını ensesine kadar yarıyordu; burnunu da gözünü de öyle. Sonra öbür tarafına geçip ona da aynısını yapıyordu. O tarafı bitirmeden ilk taraf eski hâline dönüyordu; sonra yine aynısını yapıyordu.” Efendimiz bunun kim olduğunu sordu. Melekler şöyle dedi: “O, sabah evinden çıkıp ufuklara ulaşacak bir yalan söyleyen adamdır.” (Buhârî)",
    "Peygamber Efendimiz şöyle de buyurmuştur: “Üç kişi vardır ki Allah kıyamet günü onlarla konuşmaz, onları temize çıkarmaz, onlara bakmaz; onlar için acı bir azap vardır: Zinâ eden yaşlı, yalancı hükümdar ve kibirli fakir.” (Müslim)"
  ], "aciklama": [
    "Bu rüya hadisi, Buhârî’de geçen uzun bir hadisin bir parçasıdır. Peygamberlerin rüyası vahiydir. Efendimiz burada yalancının kabirdeki azabını görüyor.",
    "Meleklerin tarifi çok dikkat çekici: “Ufuklara ulaşacak bir yalan.” Yani bir kişiye söylenen değil, yayılan, herkese ulaşan bir yalan. Bugün bir yalan haberin, bir iftiranın sosyal medyada saniyeler içinde milyonlara ulaştığını düşünelim. Hadis sanki bugünü anlatıyor.",
    "Azabın şekli de yalanın şekline benziyor: Yalan ağızdan çıkar ve yayılır; azap da ağızdan başlar ve yüzü yarar. Ceza, suçun aynası gibidir.",
    "İkinci hadisteki üç kişi de dikkat çekici: Her birinin günahı, o günaha sebebi en az olan kişidir. Yaşlının şehveti zayıflamıştır, hükümdarın yalana ihtiyacı yoktur, fakirin kibirlenecek bir şeyi yoktur. Yani bu günahları işlemeleri, kalplerinin bozukluğunu gösterir."
  ], "ornek": [
    "Bir mahallede birinin hakkında “Duydum ki…” diye başlayan bir haber çıkıyor. Kimse kaynağını bilmiyor, ama herkes birbirine anlatıyor. Bir hafta sonra o kişi mahallede başını kaldıramaz hâle geliyor. “Ufuklara ulaşan yalan” sadece internette değil, mahallede de yayılır.",
    "Bir haber sitesinde bir başlık görüyoruz ve hemen aile grubuna atıyoruz. Sonra yalan olduğu ortaya çıkıyor. Hadis bize şunu öğretiyor: Doğruluğundan emin olmadığımız bir şeyi yaymak, o yalanın ufuklara ulaşmasına ortak olmaktır."
  ]},
  {"baslik": "Çocuğa da yalan söylenmez", "sayfa": 134, "metin": [
    "Abdullah b. Âmir şöyle anlatır: Ben küçük bir çocukken Resûlullah evimize geldi. Ben oynamaya gidiyordum. Annem, “Ey Abdullah, gel sana bir şey vereceğim” dedi. Resûlullah, “Ona ne vermek istedin?” diye sordu. Annem, “Hurma” dedi. Resûlullah şöyle buyurdu: “Eğer vermeseydin, sana bir yalan yazılırdı.” (Ebû Dâvûd)",
    "Peygamber Efendimiz, Huneyn’den dönerken insanlar ondan ganimet isteyip onu sıkıştırdıklarında şöyle buyurdu: “Şu dikenli ağaçların sayısınca hayvanım olsaydı, onları da aranızda paylaştırırdım. Sonra beni ne cimri, ne yalancı, ne de korkak bulurdunuz.” (Buhârî)",
    "Yaslandığı yerden doğrulup şöyle buyurdu: “Size büyük günahların en büyüğünü haber vereyim mi? Allah’a şirk koşmak, anne babaya isyan etmek…” Sonra oturup “Dikkat edin, bir de yalan söz!” buyurdu ve bunu o kadar tekrarladı ki “Keşke sussa” dedik. (Buhârî, Müslim)"
  ], "aciklama": [
    "Abdullah b. Âmir hadisi her anne babanın kalbine yazılmalı. Çocuğu yanına çağırmak için “Gel, sana bir şey vereceğim” deyip hiçbir şey vermemek… Hepimizin yaptığı bir şey. Efendimiz’e göre bu bir yalandır ve öyle yazılır.",
    "Çocuk, yalanı en çok anne babasından öğrenir. Biz “Yalan söyleme” deriz; ama “Telefona bak, evde yokum de” diyerek çocuğa yalanı öğretiriz. Çocuk sözümüze değil, hayatımıza bakar.",
    "İkinci hadiste Efendimiz kendini üç sıfattan uzak tutuyor: cimrilik, yalancılık ve korkaklık. Bunlar bir önderin en büyük zaaflarıdır. Bir lider ne kadar zor durumda kalsa da yalan söylememelidir.",
    "Kebâir hadisinde Efendimiz’in yaslandığı yerden doğrulup “yalan söz” demesi, yalanın ne kadar ağır olduğunu gösteriyor. Sahabenin “Keşke sussa” demesi de onun bunu ne kadar tekrar ettiğini, ne kadar önemsediğini anlatıyor."
  ], "ornek": [
    "Bir anne çocuğunu doktora götürürken “Merak etme, iğne yok” diyor. Doktorda iğne yapılıyor ve çocuk bir daha annesinin “Acımayacak” sözüne inanmıyor. Belki “Biraz acıyacak, ama ben yanındayım” demek, hem doğru hem daha güven verici olurdu.",
    "Kapı çalınıyor, baba istemediği bir misafiri görüyor ve çocuğuna “Babam evde yok de” diyor. O gün çocuk, babasının yalan söyleyebildiğini öğreniyor. Ve bir gün o yalanı babasına karşı kullanacak."
  ]},
  {"baslik": "Son zamanda yayılacak yalan", "sayfa": 134, "metin": [
    "Hz. Ömer bir gün hutbe okudu ve şöyle dedi: “Resûlullah benim aranızda durduğum gibi aramızda durdu ve şöyle buyurdu: ‘İnsanların en hayırlısı benim asrımdaki insanlardır, sonra onlardan sonra gelenler, sonra onlardan sonra gelenler. Sonra öyle insanlar gelecek ki birinin şahitliği yemininden, yemini de şahitliğinden önce gelecek.’” (Buhârî, Müslim)",
    "Peygamber Efendimiz şöyle buyurmuştur: “Kim benden, yalan olduğunu bildiği bir söz naklederse, o da yalancılardan biridir.” (Müslim)",
    "Hz. Âişe şöyle demiştir: “Resûlullah’ın ashabı katında yalandan daha ağır bir ahlâk yoktu. Resûlullah, ashabından birinin bir yalanını öğrenirse, o kişinin Allah’a tövbe ettiğini bilinceye kadar kalbinden çıkmazdı.” (Ahmed b. Hanbel)"
  ], "aciklama": [
    "Hz. Ömer’in naklettiği hadis bir kehanet gibidir: Son zamanlarda insanlar, kendilerine sorulmadan yemin eder, istenmeden şahitlik yapar hâle gelecek. Yeminin, şahitliğin hafife alındığı bir zaman. “Vallahi”, “Billahi” sözlerinin her cümlede geçtiği bir zaman.",
    "Efendimiz’den yalan nakletmek ise yalanın en ağırıdır. Bugün sosyal medyada, kaynağı olmayan, hatta uydurma olduğu bilinen sözler “Peygamberimiz buyurdu ki…” diye paylaşılıyor. Hadis açık: Yalan olduğunu bilerek nakleden, yalancılardandır. Bu yüzden bir hadisi paylaşmadan önce kaynağını sormak bir dindarlık vazifesidir.",
    "Hz. Âişe’nin sözü de çok önemli: Efendimiz bir yalanı unutmazdı; ama tövbe edilince kalbinden çıkarırdı. Yani yalan söyleyen için bile kapı kapalı değildir; tövbe kalbi temizler."
  ], "ornek": [
    "Bir WhatsApp grubunda “Peygamber Efendimiz buyurdu ki: Bu mesajı on kişiye gönderen…” diye bir mesaj dolaşıyor. Hiçbir hadis kitabında böyle bir söz yok. Göndermeden önce durup “Bu hadisin kaynağı ne?” diye sormak, Efendimiz’e karşı bir edeptir.",
    "Bir esnaf her cümlesine “Vallahi” katıyor: “Vallahi taze”, “Vallahi zararına.” Müşteriler artık onun yeminlerine bile inanmıyor. Hz. Ömer’in naklettiği hadis tam bu hâli anlatıyor: Yeminin hafife alındığı bir zaman."
  ]},
  {"baslik": "Büyüklerin doğruluk ölçüleri", "sayfa": 135, "metin": [
    "Hz. Ali şöyle demiştir: “Allah katında günahların en büyüğü yalancı dildir. Pişmanlığın en kötüsü de kıyamet günündeki pişmanlıktır.”",
    "Ömer b. Abdülazîz şöyle demiştir: “Belime kuşak bağladığım günden beri, yani aklım erdiğinden beri, bir yalan söylemedim.”",
    "Hz. Ömer şöyle demiştir: “Sizi görmeden önce bize en sevimli olanınız, adı en güzel olanınızdır. Sizi görünce en sevimliniz, ahlâkı en güzel olanınızdır. Sizi denediğimizde ise en sevimliniz, sözü en doğru ve emaneti en büyük olanınızdır.”",
    "Meymûn b. Ebî Şebîb şöyle anlatır: Bir mektup yazmaya oturdum. Bir yere geldim ki, onu yazsam mektubu süsleyecektim ama yalan söylemiş olacaktım. Yazmamaya karar verdim. Evin bir köşesinden şu âyetin okunduğunu duydum: “Allah iman edenleri dünya hayatında da âhirette de sağlam bir sözle sabit kılar.” (İbrâhim, 27)",
    "Mâlik b. Dînâr şöyle demiştir: “Doğruluk ile yalan kalpte birbiriyle savaşır; sonunda biri öbürünü çıkarır.” Ömer b. Abdülazîz, Velîd b. Abdülmelik ile bir şey hakkında konuştu. Velîd ona “Yalan söyledin” dedi. Ömer şöyle cevap verdi: “Vallahi yalanın sahibini lekelediğini öğrendiğim günden beri hiç yalan söylemedim.”"
  ], "aciklama": [
    "Hz. Ömer’in sözü insanı tanımanın üç basamağını anlatıyor: Önce isim, sonra ahlâk, en sonunda da sınandığında doğruluk ve emanet. Yani bir insanın gerçek değeri, onu denediğimizde ortaya çıkar. Güzel bir isim ya da güzel bir görüntü yetmez.",
    "Meymûn’un hikâyesi çok güzel: Mektubu süsleyecek ama yalan olacak bir cümleyi yazmıyor ve o an bir âyet duyuyor: “Allah iman edenleri sağlam bir sözle sabit kılar.” Doğruluk bazen bir cümleyi feda etmektir.",
    "Mâlik b. Dînâr’ın sözü kalbin bir savaş meydanı olduğunu gösteriyor: Doğruluk ile yalan aynı kalpte uzun süre birlikte duramaz. Hangisini beslersek o kazanır.",
    "Bu dersin özü şu: Yalan sadece bir söz değil, bir kimliktir. Doğru söyleye söyleye sıddîk, yalan söyleye söyleye kezzâb olunur. Bir sonraki derste Gazâlî bize yalanın istisnai olarak caiz olduğu yerleri ve dolaylı konuşmanın inceliklerini anlatacak."
  ], "ornek": [
    "Bir iş başvurusunda özgeçmişimizi yazarken bir yeri biraz abartmak istiyoruz: “Bu programı çok iyi biliyorum.” Aslında az biliyoruz. Meymûn’un mektubu gibi: Süsleyecek ama yalan olacak. Yazmamak, belki o işi kaybettirir; ama kalbi kazandırır.",
    "Bir genç kızın ailesi, onu isteyen gence soruyor: “Namaz kılıyor musun?” Genç “Evet” diyor; aslında ara sıra kılıyor. Ömür boyu sürecek bir evlilik, bir yalanla başlıyor. Hz. Ömer’in ölçüsü: İnsan denendiğinde doğruluğuyla değerlenir."
  ]}
 ],
 "sorular": [
  "Bu hafta küçük de olsa söylediğin bir yalanı hatırla. Neden söyledin? Doğruyu söyleseydin ne olurdu?",
  "Çocuklarına ya da yakınlarına “Gel sana bir şey vereceğim” gibi farkında olmadan söylediğin sözler var mı?",
  "Bir hadisi ya da haberi paylaşmadan önce doğruluğunu kontrol ediyor musun? Bunu bir alışkanlık hâline nasıl getirebilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyet: İbrâhim, 27.',
  'Hadisler: Hz. Ebû Bekir’in hutbesi, “Yalandan sakının…”: İbn Mâce, Duâ. “Doğruluk iyiliğe götürür…”: Buhârî, Edeb; Müslim, Birr. “Kardeşine, onun sana inandığı bir söz söylemen…”: Ahmed b. Hanbel, Müsned. Üç kişi (başa kakan, yalan yeminle satan, elbisesini sürüyen): Müslim, Îmân. Sivrisinek kanadı kadar yalan: Tirmizî, Tefsîr. Yalan yeminle Müslümanın malını almak: Buhârî, Eymân; Müslim, Îmân. “Güldürmek için yalan söyleyene yazıklar olsun”: Ebû Dâvûd, Edeb; Tirmizî, Zühd. Kabirdeki yalancı (rüya hadisi): Buhârî, Cenâiz ve Ta‘bîr. Zinâ eden yaşlı, yalancı hükümdar, kibirli fakir: Müslim, Îmân. Abdullah b. Âmir ve hurma: Ebû Dâvûd, Edeb. “Beni ne cimri, ne yalancı, ne korkak bulurdunuz”: Buhârî, Cihâd. Büyük günahların en büyüğü ve yalan söz: Buhârî, Şehâdât; Müslim, Îmân. “İnsanların en hayırlısı benim asrımdakilerdir…”: Buhârî, Şehâdât; Müslim, Fezâilü’s-Sahâbe. “Benden yalan olduğunu bildiği bir söz nakleden…”: Müslim, Mukaddime. Hz. Âişe’nin sözü: Ahmed b. Hanbel, Müsned.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Yalan nifak kapılarındandır”; koyun satıcılarının yemini; “Yalan rızkı eksiltir”; “Mü’min yalan söyler mi?” rivayeti; “Allah’ım kalbimi nifaktan… temizle” duası; meleğin bir mil uzaklaşması; altı şey ve cennet; şeytanın sürmesi; şahitliği reddedilen adam; “Mü’min her huy üzere yaratılabilir, hıyanet ve yalan hariç”) metne alınmadı. Mâlik b. Dînâr’ın “eski kitaplarda okudum” diyerek naklettiği söz de alınmadı.'
 ]
}

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Gazâlî – İhyâ, Kitâbu Âfâti’l-Lisân (Dilin Âfetleri) dizisi.
   metin    : Gazâlî’nin Arapça aslından BİZİM çevirimiz. Yayınevi çevirileri
              telifli olduğu için kullanılmadı.
   Hadisler : Sadece sahih/sağlam olanlar (Irâkî’nin tahricine göre),
              kaynak olarak sadece kitap adı. Zayıf rivayetler alınmadı.
   ============================================================ */

'''
for d in (D6, D7, D8):
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
