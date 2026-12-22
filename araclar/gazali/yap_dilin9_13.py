# Gazâlî – Dilin Âfetleri 9-13 (İhyâ 3/136-163) — serinin son partisi
# Kullanım: python3 yap_d9_13.py KOD   (kod dosyaya yazılmaz, sadece özeti)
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
D9 = {
 "id": "dilin-afetleri-9",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 9: Yalanın Ruhsatı ve Dolaylı Söz",
 "ozet": "Yalan bahsinin devamı: Yalana ruhsat verilen üç yer, terazinin iki kefesi, uydurma hadis koyanların hatası, dolaylı konuşmanın (maârîz) ölçüsü ve dilimize yerleşmiş küçük yalanlar: “İstemem”, “Yüz kere söyledim”, “Allah biliyor ki…”",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "لَيْسَ الْكَذَّابُ الَّذِي يُصْلِحُ بَيْنَ النَّاسِ فَيَنْمِي خَيْرًا أَوْ يَقُولُ خَيْرًا": "Leyse’l-kezzâbu’llezî yuslihu beyne’n-nâsi fe-yenmî hayran ev yekûlu hayrâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste yalanın ne kadar büyük bir günah olduğunu okuduk. Bu derste Gazâlî bize çok ince bir konuyu anlatıyor: Yalanın istisnai olarak caiz, hatta bazen vacip olduğu yerler.",
    "Ama dikkat: Bu istisnalar bir kapı değil, dar bir aralıktır. Gazâlî bunu bir terazi ile anlatıyor ve hemen ardından uyarıyor: Şüphe olursa doğruluğa dön.",
    "Sonra “maârîz”i, yani doğru olan ama karşıdakinin farklı anlayabileceği dolaylı sözleri okuyacağız. En sonda da dilimize o kadar yerleşmiş ki yalan olduğunu fark etmediğimiz küçük sözler var."
  ]},
  {"baslik": "Yalan neden haramdır?", "sayfa": 136, "metin": [
    "Bil ki yalan, kendi zatı için değil, içindeki zarar sebebiyle haramdır. Bu zarar ya muhataba ya da başkasınadır.",
    "Meymûn b. Mihrân şöyle demiştir: “Bazı yerlerde yalan doğruluktan hayırlıdır. Bir adamın, bir insanın arkasından kılıçla onu öldürmek için koştuğunu düşün. O insan bir eve girdi; adam sana geldi ve ‘Falanı gördün mü?’ dedi. Ne dersin? ‘Görmedim’ demez misin? Doğruyu söylemezsin. İşte bu yalan vaciptir.”",
    "O hâlde şöyle deriz: Söz, maksatlara ulaşmanın bir vasıtasıdır. Övülen bir maksada hem doğrulukla hem yalanla ulaşılabiliyorsa, orada yalan haramdır. Ona yalnız yalanla ulaşılabiliyorsa ve o maksat mubahsa yalan mubahtır; vacipse yalan da vaciptir. Mesela bir Müslümanın kanını korumak vaciptir. Doğru söylemek, bir zalimden saklanan bir Müslümanın kanının dökülmesine yol açacaksa, orada yalan vaciptir.",
    "Ama yine de insan, imkân ölçüsünde yalandan sakınmalıdır. Çünkü kendine yalan kapısını açınca, ihtiyacı olmayan yerlere ve zaruret sınırını aşan şeylere sürüklenmesinden korkulur. Yalan aslında haramdır; ancak zaruret hâlinde müstesnadır."
  ], "aciklama": [
    "Gazâlî’nin bu yaklaşımı çok derindir: İslâm, yalanı bir put gibi değil, bir zarar olarak yasaklar. Doğruluk da bir kural olarak değil, insanları korumak için emredilir. İki değer çatıştığında, daha büyük olan korunur.",
    "Meymûn’un örneği bunu herkesin anlayacağı bir dille anlatıyor: Bir zalime masum bir insanın yerini söylemek “doğruluk” değil, bir cinayete ortaklıktır. Orada susmak ya da “Görmedim” demek vaciptir.",
    "Ama Gazâlî’nin uyarısı da çok önemli: Bu istisna, “Yalan bazen caiz” diye her yalana bahane yapılmamalı. Kapıyı bir kere açan, sonra her şeyi o kapıdan geçirir."
  ], "ornek": [
    "Bir kadın, kendisini döven eşinden kaçıp bir komşusuna sığınıyor. Kocası kapıya gelip “Karım burada mı?” diye bağırıyor. Komşunun “Burada değil” demesi, Gazâlî’nin dediği vacip yalanın bugünkü bir örneğidir.",
    "Ama aynı komşu, başka bir gün kendi işine gelmeyen bir misafire “Evde yokuz” derse, bu artık zaruret değil, rahatlıktır. İstisna, kuralı yıkmak için değil, bir hayatı korumak içindir."
  ]},
  {"baslik": "Ruhsat verilen üç yer", "sayfa": 136, "metin": [
    "Bu istisnaya delil, Ümmü Gülsûm’ün rivayetidir. Şöyle demiştir: “Resûlullah’ın insanların söylediği yalanlardan hiçbirine ruhsat verdiğini duymadım; ancak üç yer hariç: savaşta, insanların arasını düzeltmekte ve kocanın karısına, karının da kocasına (gönlünü hoş etmek için) söylediği sözde.” (Müslim)",
    "Peygamber Efendimiz şöyle buyurmuştur:",
    "لَيْسَ الْكَذَّابُ الَّذِي يُصْلِحُ بَيْنَ النَّاسِ فَيَنْمِي خَيْرًا أَوْ يَقُولُ خَيْرًا ((“İnsanların arasını düzelten, hayırlı söz ileten ya da hayırlı bir söz söyleyen yalancı değildir.” Buhârî, Müslim))",
    "Hz. Ali şöyle demiştir: “Size Resûlullah’tan bir şey anlattığımda, gökten yere düşmem, ona yalan isnat etmemden bana daha sevimlidir. Ama aramızdaki bir şeyi anlatırsam, bilin ki harp hiledir.” (Buhârî, Müslim)",
    "Hz. Ömer’in zamanında İbn Ebî Uzre ed-Düelî adında bir adam, evlendiği kadınları boşuyordu. Hakkında hoşlanmadığı bir söz yayıldı. Karısına, “Allah aşkına söyle, benden nefret ediyor musun?” dedi. Kadın “Evet” dedi. Adam bunu bir şahidin önünde söyletip Hz. Ömer’e gitti. Hz. Ömer kadını çağırdı. Kadın, “Bana Allah aşkına diye sordu; yalan söylemekten çekindim. Yalan mı söyleseydim, ey müminlerin emîri?” dedi. Hz. Ömer, “Evet, yalan söyleseydin. Biriniz kocasını sevmiyorsa bunu ona söylemesin. Evlerin çok azı sevgi üzerine kurulur; insanlar İslâm ve şeref ile bir arada yaşarlar” dedi."
  ], "aciklama": [
    "Üç yer: savaş, barıştırmak ve karı kocanın birbirinin gönlünü hoş etmesi. Üçünün de ortak noktası, büyük bir zararı önlemek ya da büyük bir hayrı korumaktır.",
    "Barıştırmak için söylenen söz çok güzel bir örnek: Küs iki kişiden birine “O seni çok iyi anıyordu” demek. Bu, belki tam olarak doğru değildir; ama iki kalbi birleştirir. Hadis bunu yapanı yalancı saymıyor.",
    "Karı koca arasındaki ruhsat ise gönül hoşluğu içindir: “Bu yemek çok güzel olmuş”, “Sen benim için dünyanın en güzel kadınısın” gibi sözler. Bu ruhsat, birbirinin hakkını yemek, birbirini aldatmak için değildir. Âlimler bunu açıkça söyler.",
    "Hz. Ömer’in sözü bu konudaki en hikmetli sözlerden biridir: “Evlerin çok azı sevgi üzerine kurulur; insanlar İslâm ve şeref ile bir arada yaşarlar.” Yani bir evliliği ayakta tutan sadece duygu değil, sorumluluk, merhamet ve sadakattir. Bazen bir kırgınlığı dile getirmemek, bir yuvayı kurtarır."
  ], "ornek": [
    "İki kardeş miras yüzünden küs. Bir dayı, birine gidip “Kardeşin seni çok özlüyor, bayramda gelmek istiyor ama mahcup” diyor. Öbürüne de aynısını söylüyor. Bayramda iki kardeş birbirine sarılıyor. Hadis bu dayıyı yalancı saymıyor.",
    "Bir koca, eşinin yaptığı yemeği beğenmedi. “Eline sağlık, çok güzel olmuş” diyor. Sonra da bir dahaki sefere “Biraz daha az tuzlu olsa harika olur” diye yumuşakça söylüyor. Gönül hoş edildi, ölçü de korundu."
  ]},
  {"baslik": "Terazinin iki kefesi", "sayfa": 137, "metin": [
    "Bu üç yerde açık bir istisna gelmiştir. Doğru bir maksada bağlı olan benzeri durumlar da bunların manasındadır. Mesela bir zalim insanı yakalayıp malını sorarsa, onu inkâr edebilir. Bir sultan onu yakalayıp Allah ile kendisi arasında işlediği bir günahı sorarsa, onu da inkâr edebilir. Çünkü günahı açığa vurmak, başka bir günahtır. İnsan, haksız yere alınacak canını, malını ve namusunu diliyle koruyabilir.",
    "Bunun ölçüsü şudur: Yalan sakıncalıdır. Bu yerlerde doğru söylemek de bir sakınca doğurur. O hâlde ikisini karşılaştırmalı ve adalet terazisiyle tartmalıdır. Doğruluğun doğuracağı sakıncanın şeriatta yalandan daha ağır olduğunu bilirse yalan söyleyebilir. O maksat doğruluğun maksadından daha hafifse doğru söylemek vaciptir.",
    "Bazen iki taraf eşit olur ve insan tereddüt eder. O zaman doğruluğa meyletmek daha iyidir. Çünkü yalan ancak bir zaruret ya da önemli bir ihtiyaç için mubah olur. İhtiyacın önemli olup olmadığında şüphe ederse, asıl olan haramlıktır; ona döner.",
    "İnsanların yalanlarının çoğu ise kendi nefislerinin payı içindir: mal ve makam artırmak için, kaybedilmesi hiçbir sakınca doğurmayacak şeyler için. Bu haramdır. Bir kadın, kumasına üstünlük taslamak için kocasının yapmadığı şeyleri anlatıp övünse, bu da haramdır. Esmâ’nın rivayetine göre bir kadın Efendimiz’e bunu sordu. Efendimiz şöyle buyurdu: “Kendisine verilmeyen bir şeyle doymuş gibi görünen, iki yalan elbise giymiş gibidir.” (Buhârî, Müslim)"
  ], "aciklama": [
    "Gazâlî’nin terazisi her zor durumda kullanılabilecek bir ölçüdür: Bir kefede yalanın zararı, öbür kefede doğruluğun zararı. Hangisi ağır basıyor? Ama bu terazi dürüstçe tutulmalıdır; nefis her zaman kendi lehine tartar.",
    "En önemli kural ise şu: Şüphe varsa, doğruluğa dön. Yani “Belki caizdir” diye yalan söylenmez. Yalan ancak açık bir zaruret için söylenir.",
    "Günahı gizlemek de bu istisnadandır. Peygamber Efendimiz şöyle buyurmuştur: “Ümmetimin hepsi affedilir; ancak günahlarını açığa vuranlar hariç.” (Buhârî, Müslim) Allah’ın örttüğü bir günahı açmak, ikinci bir günahtır.",
    "“İki yalan elbise” hadisi bugün çok geçerli: Sahip olmadığımız bir hayatı varmış gibi göstermek, sosyal medyada başkasının arabasıyla, başkasının evinde fotoğraf paylaşmak… Bu, kendisine verilmeyen bir şeyle doymuş gibi görünmektir."
  ], "ornek": [
    "Biri gençliğinde içki içmiş, sonra tövbe etmiş ve yıllardır namazında niyazında. Bir sohbette biri ona “Hiç içtin mi?” diye soruyor. Allah’ın örttüğünü açmak zorunda değildir. “Allah hepimizi korusun” deyip geçebilir.",
    "Bir genç, düğünde kendini zengin göstermek için kredi çekip lüks bir araba kiralıyor. Herkes “Ne kadar başarılı!” diyor. Hadis tam bunu anlatıyor: Kendisine verilmeyenle doymuş görünmek, yalandan bir elbise giymektir."
  ]},
  {"baslik": "Efendimiz’e yalan isnat etmek", "sayfa": 138, "metin": [
    "Bazıları, amellerin faziletleri ve günahların korkunçluğu hakkında hadis uydurmanın caiz olduğunu, bunun maksadının doğru olduğunu zannetmiştir. Bu tam bir hatadır. Çünkü Peygamber Efendimiz şöyle buyurmuştur: “Kim bile bile bana yalan isnat ederse, cehennemdeki yerine hazırlansın.” (Buhârî, Müslim)",
    "Bu ancak bir zaruret için yapılabilirdi; ama burada hiçbir zaruret yoktur. Çünkü doğrulukta yalana ihtiyaç bırakmayacak bir genişlik vardır. Gelen âyetler ve hadisler, başka bir şeye ihtiyaç bırakmayacak kadar yeterlidir.",
    "Birinin “Bunlar kulaklarda çok tekrarlandı, etkisi kalmadı; yeni olanın etkisi daha büyük olur” demesi ise bir vesvesedir. Bu, Resûlullah’a ve Allah’a yalan isnat etmenin sakıncasına karşı koyabilecek bir maksat değildir. Bu kapıyı açmak, şeriatı karıştıracak işlere götürür. Resûlullah’a yalan isnat etmek, hiçbir şeyin karşılayamayacağı büyük günahlardandır."
  ], "aciklama": [
    "Bu bölüm bugün belki her zamankinden daha önemli. İnsanları namaza, oruca teşvik etmek için uydurulmuş “hadisler”, Recep ve Şaban için uydurulmuş namazlar, “Bunu okuyan şu kadar sevap alır” diye dolaşan mesajlar…",
    "Gazâlî’nin cevabı kesin: İyi niyet, yalanı meşru kılmaz. Allah’ın kitabında ve sahih hadislerde, insanı ömür boyu ağlatacak, harekete geçirecek kadar söz var. Uydurmaya hiç ihtiyaç yok.",
    "Bu yüzden bu sitedeki derslerde de, Gazâlî gibi büyük bir âlimin naklettiği rivayetler bile, sahih olmadığında metne alınmadı. Bu, Gazâlî’ye saygısızlık değil, Efendimiz’e karşı bir edeptir. Gazâlî de bunu isterdi."
  ], "ornek": [
    "Ramazan’da bir WhatsApp mesajı dolaşıyor: “Peygamberimiz buyurdu ki: Bu mesajı on kişiye atan cennete girer.” Niyet güzel olabilir; ama bu, Efendimiz’e yalan isnat etmektir. Mesajı silmek ve “Bunun kaynağı yok” diye yazmak bir sevaptır.",
    "Bir vaiz, cemaati ağlatmak için kaynağı olmayan bir hikâyeyi “Hadiste geçer” diye anlatıyor. Belki o gece herkes ağlıyor. Ama Gazâlî’nin dediği gibi, sahih bir âyetin ve hadisin etkisi, uydurma bir hikâyeden daha derin ve daha kalıcıdır."
  ]},
  {"baslik": "Dolaylı söz (maârîz)", "sayfa": 138, "metin": [
    "Selef’ten şöyle nakledilmiştir: “Maârîzde yalandan kurtulmak için bir genişlik vardır.” Hz. Ömer şöyle demiştir: “Maârîzde, insanı yalandan müstağni kılacak bir şey yok mu?” Bundan maksatları, insan yalana mecbur kaldığı zamandır. Bir ihtiyaç ve zaruret yoksa ne açık yalan ne de dolaylı söz caizdir; ama dolaylı söz daha hafiftir.",
    "Dolaylı sözün örneği şudur: Mutarrif, Ziyâd’ın yanına girdi. Ziyâd onun geç kaldığını söyleyince Mutarrif hastalığını öne sürdü ve şöyle dedi: “Emîrden ayrıldığımdan beri, Allah’ın kaldırdığı dışında yanımı yerden kaldırmadım.”",
    "Muâz b. Cebel, Hz. Ömer’in valisiydi. Dönünce karısı, “Valilerin ailelerine getirdiklerinden ne getirdin?” dedi. Hiçbir şey getirmemişti. “Yanımda bir gözetleyici vardı” dedi. Kadın, “Sen Resûlullah’ın ve Ebû Bekir’in yanında güvenilir biriydin; Ömer seninle bir gözetleyici mi gönderdi?” dedi ve bunu kadınlar arasında yayıp Hz. Ömer’den şikâyet etti. Hz. Ömer bunu duyunca Muâz’ı çağırdı: “Seninle bir gözetleyici mi gönderdim?” Muâz, “Ona özür olarak bundan başka bir şey bulamadım” dedi. Hz. Ömer güldü ve ona bir şey verip “Bununla onu razı et” dedi. Muâz’ın “gözetleyici” sözüyle kastettiği Allah’tı.",
    "İbrâhim en-Nehaî, istemediği biri onu evde ararsa hizmetçiye, “Ona ‘Yok’ deme; ‘Onu mescitte arayın’ de” derdi; yalan olmasın diye. Kızına da “Sana şeker alacağım” demez, “Sana şeker alsam ne dersin?” derdi; çünkü belki alamazdı.",
    "Bunların hepsi ihtiyaç hâlindedir. İhtiyaç yoksa caiz değildir. Çünkü bu, lafız yalan olmasa da yalanı anlatmaktır. Abdullah b. Utbe şöyle anlatır: Babamla Ömer b. Abdülazîz’in yanına girdim. Üzerimde bir elbiseyle çıktım. İnsanlar “Bunu sana emîru’l-mü’minîn mi giydirdi?” demeye başladılar. Ben de “Allah emîru’l-mü’minîn’e hayırlar versin” diyordum. Babam bana, “Oğlum, yalandan ve ona benzeyenden sakın” dedi. Çünkü bunda övünmek için yanlış bir zannı onaylamak vardı."
  ], "aciklama": [
    "Maârîz, sözün kendisi doğru olduğu hâlde karşıdakinin farklı anlayacağı bir şekilde konuşmaktır. Muâz’ın “gözetleyici” sözü harika bir örnek: Kastettiği Allah’tı, karısı ise Hz. Ömer’in bir memurunu anladı.",
    "Ama Gazâlî burada da bir sınır koyuyor: Maârîz bile ancak ihtiyaç hâlinde caizdir. Çünkü amaç yine karşıdakini yanlış bir şeye inandırmaktır. Abdullah b. Utbe’nin hikâyesi bunu gösteriyor: Söylediği söz bir duaydı; ama insanların yanlış zannını övünmek için onaylıyordu.",
    "İbrâhim en-Nehaî’nin kızına söylediği “Şeker alsam ne dersin?” sözü ise anne babalar için çok güzel bir örnek: Söz vermeden sevindirmek. Böylece hem çocuk sevinir hem de bir yalan yazılmaz.",
    "Gazâlî bir de şunu ekliyor: Biri gönlünü hoş etmek için yapılan şakalarda maârîz caizdir. Efendimiz’in “Cennete yaşlı girmez” şakası buna örnektir. Ama birini kandırıp ona eziyet veren şaka, açık bir yalandır."
  ], "ornek": [
    "Telefon çalıyor; konuşmak istemediğimiz biri. Çocuğumuza “Babam evde yok de” demek yerine, gerçekten uygun bir an değilse “Şu an müsait değil, sonra arayacak” demek hem doğru hem nazik bir yoldur. Ve sonra gerçekten aramak.",
    "Bir anne, çocuğuna “Yarın lunaparka gideceğiz” demek yerine “Hava güzel olursa yarın lunaparka gidelim mi?” diyor. Çocuk sevindi, söz de doğru kaldı. İbrâhim en-Nehaî’nin şeker hikâyesinin bugünkü hâli."
  ]},
  {"baslik": "Dilimize yerleşmiş küçük yalanlar", "sayfa": 139, "metin": [
    "Fısk gerektirmeyen yalanlardan biri de, âdet olmuş abartılardır. Mesela “Seni şu kadar kere aradım”, “Sana yüz kere söyledim” gibi. Bununla sayının kendisi değil, çokluk anlatılmak istenir. Ama ancak bir kere aradıysa yalan söylemiş olur. Âdet olarak çok sayılacak kadar aradıysa, yüze varmasa da günah olmaz. Arada dereceler vardır; dilini abartıya salıveren, yalanın tehlikesine kendini açar.",
    "Yalanın çok yapıldığı ve gevşek davranıldığı yerlerden biri de, birine “Yemek ye” denince “İstemem” demesidir; hâlbuki canı istemektedir. Bu da, doğru bir sebep yoksa yasaklanmış ve haramdır.",
    "Takva sahipleri böyle yalanlarda gevşek davranmaktan sakınırlardı. Leys b. Sa‘d şöyle anlatır: Saîd b. Müseyyeb’in gözleri çapaklanırdı. Ona, “Gözlerini silsen” derlerdi. O da şöyle derdi: “Ya doktorun ‘Gözlerine dokunma’ sözü ne olacak? Ben de ‘Dokunmam’ demiştim.”",
    "Rebî‘ b. Huseym’in kız kardeşi, onun hasta oğlunu ziyarete geldi. Çocuğun üzerine eğilip “Nasılsın oğlum?” dedi. Rebî‘ doğrulup oturdu: “Sen onu emzirdin mi?” “Hayır” dedi. “O hâlde ‘Yeğenim’ desen, doğru söylemiş olurdun.”",
    "Âdet olan sözlerden biri de, bilinmeyen bir şey için “Allah biliyor ki…” demektir. Îsâ aleyhisselâm şöyle demiştir: “Allah katında günahların en büyüklerinden biri, kulun bilmediği bir şey için ‘Allah biliyor’ demesidir.” Bir de rüya anlatırken yalan söylemek vardır; bunun günahı büyüktür. Peygamber Efendimiz şöyle buyurmuştur: “İftiraların en büyüklerinden biri, kişinin gözüne görmediği bir rüyayı göstermesidir.” (Buhârî) Yine şöyle buyurmuştur: “Kim görmediği bir rüyayı gördüm derse, kıyamet günü iki arpa tanesini birbirine düğümlemekle yükümlü tutulur; ama bunu asla yapamaz.” (Buhârî)"
  ], "aciklama": [
    "Bu bölüm belki de bize en yakın olanı. “Yüz kere söyledim”, “İstemem, tokum”, “Hemen geliyorum” (yarım saat sonra), “Yoldayım” (henüz evden çıkmadan)… Bunlar o kadar sıradan ki yalan olduklarını düşünmüyoruz bile.",
    "Saîd b. Müseyyeb’in hikâyesi bir veranın ne kadar ince olabileceğini gösteriyor: Doktora “Gözlerime dokunmam” demiş; artık çapak bile olsa elini götürmüyor. Bu belki bize aşırı görünür; ama bir sözün değerini ne kadar ciddiye aldığını gösterir.",
    "Rebî‘ b. Huseym’in uyarısı da çok tatlı: Hepimiz yeğenimize “oğlum”, komşu çocuğuna “kızım” deriz. Bu bir sevgi ifadesidir ve âlimlerin çoğu bunu caiz görür. Ama Rebî‘ bize, sevgimizi bile doğru kelimelerle ifade edebileceğimizi hatırlatıyor.",
    "Rüya yalanı hadisi ise özellikle dikkat çekici: Görmediği bir rüyayı anlatmak, Allah’a yalan isnat etmeye benzer; çünkü rüya, Allah’ın gösterdiği bir şey gibi sunulur. Bugün “Rüyamda şunu gördüm, sana söylemem lazım” diye insanları etkilemeye çalışanlar için bir uyarıdır.",
    "Gazâlî yalan bahsini burada bitiriyor. Bir sonraki dersten itibaren dilin belki de en yaygın âfetine geçeceğiz: gıybet."
  ], "ornek": [
    "Bir misafirlikte ev sahibi çay ikram ediyor, biz de “Yok, sağ olun, içmeyeceğim” diyoruz; aslında canımız istiyor. Sonra ısrar edilince içiyoruz. Bu küçük âdet, Gazâlî’ye göre haramdır. “Teşekkür ederim, bir bardak içerim” demek hem doğru hem güzeldir.",
    "Bir arkadaşımız arıyor: “Neredesin?” “Yoldayım, beş dakikaya oradayım.” Aslında daha ayakkabılarımızı giymedik. Bu cümleyi her gün kaç kişi söylüyor? Bir dakikalık bir rahatlık için yazılan bir yalan."
  ]}
 ],
 "sorular": [
  "Gazâlî’nin terazisini kendi hayatında hiç kullandın mı? Doğruyu söylemenin bir zarara yol açacağı bir durumu nasıl çözdün?",
  "“İstemem”, “Yoldayım”, “Yüz kere söyledim” gibi dilinde yerleşmiş küçük yalanlar var mı? Bu hafta bunlardan birini değiştirmeyi dene.",
  "Telefonuna gelen bir “hadis” mesajını paylaşmadan önce kaynağını sorduğun oldu mu?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Hadisler: Ümmü Gülsûm, üç yerde ruhsat: Müslim, Birr. “İnsanların arasını düzelten yalancı değildir”: Buhârî, Sulh; Müslim, Birr. Hz. Ali’nin “Harp hiledir” sözü: Buhârî, Menâkıb; Müslim, Zekât. “Ümmetimin hepsi affedilir, günahlarını açığa vuranlar hariç”: Buhârî, Edeb; Müslim, Zühd. “Kendisine verilmeyenle doymuş görünen…”: Buhârî, Nikâh; Müslim, Libâs. “Kim bile bile bana yalan isnat ederse…”: Buhârî, İlim; Müslim, Mukaddime. Rüya yalanı ve arpa düğümlemek: Buhârî, Ta‘bîr ve Menâkıb.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (Ebû Kâhil’in barıştırması; “Eşime yalan söyleyebilir miyim?” rivayeti; Nevvâs b. Sem‘ân rivayeti; “Bu pisliklerden birini işleyen…” rivayeti; “Kişi şakadaki yalanı bırakmadıkça imanı kemale ermez”; Esmâ bint Umeys’in “Açlıkla yalanı birleştirmeyin” rivayeti) hadis olarak metne alınmadı. Nuaymân’ın kör adamla şakası kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D10 = {
 "id": "dilin-afetleri-10",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 10: Gıybet – Tarifi ve Şekilleri",
 "ozet": "On beşinci âfet, gıybet: Ölü kardeşinin etini yemek. “Söylediğin onda varsa gıybettir, yoksa iftiradır”, denizi bulandıracak bir söz, yüzlerini tırmalayanlar, dille, elle ve kalemle yapılan gıybet, dindar görünen gıybet ve dinleyenin payı.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "وَلَا يَغْتَبْ بَعْضُكُمْ بَعْضًا أَيُحِبُّ أَحَدُكُمْ أَنْ يَأْكُلَ لَحْمَ أَخِيهِ مَيْتًا فَكَرِهْتُمُوهُ": "Ve lâ yağteb ba‘dukum ba‘dâ, e-yuhibbu ehadukum en ye’kule lahme ehîhi meyten fe-kerihtümûh."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Dilin âfetlerinin en yaygını ve belki de en çok hafife alınanı: gıybet. Gazâlî ona çok geniş yer ayırır; biz de iki derste okuyacağız.",
    "Bu derste gıybetin kötülüğünü, tarifini ve şekillerini okuyacağız. Gıybetin sadece dille değil, elle, kaşla, kalemle, hatta dua kılığında da yapılabildiğini göreceğiz.",
    "Bir sonraki derste de gıybetin sebeplerini, ilacını, kalpten yapılan gıybeti (sû-i zan), gıybetin caiz olduğu altı yeri ve keffâretini okuyacağız."
  ]},
  {"baslik": "Ölü kardeşin eti", "sayfa": 140, "metin": [
    "Allah Teâlâ Kitabında gıybeti kötülemiş ve gıybet edeni ölü eti yiyene benzetmiştir:",
    "وَلَا يَغْتَبْ بَعْضُكُمْ بَعْضًا أَيُحِبُّ أَحَدُكُمْ أَنْ يَأْكُلَ لَحْمَ أَخِيهِ مَيْتًا فَكَرِهْتُمُوهُ ((“Birbirinizin gıybetini yapmayın. Biriniz ölmüş kardeşinin etini yemekten hoşlanır mı? İşte bundan tiksindiniz!” Hucurât, 12))",
    "Peygamber Efendimiz şöyle buyurmuştur: “Her Müslümanın kanı, malı ve namusu başka bir Müslümana haramdır.” (Müslim)",
    "Enes b. Mâlik’in rivayetine göre Efendimiz şöyle buyurmuştur: “Mi‘rac’a yükseltildiğimde, bakırdan tırnakları olan ve bu tırnaklarla yüzlerini ve göğüslerini tırmalayan bir topluluğun yanından geçtim. ‘Ey Cebrâil, bunlar kim?’ dedim. ‘Bunlar insanların etini yiyen ve onların namuslarına dil uzatanlardır’ dedi.” (Ebû Dâvûd)",
    "Ebû Berze’nin rivayetine göre Efendimiz şöyle buyurmuştur: “Ey diliyle iman edip de iman kalbine girmemiş olanlar! Müslümanların gıybetini yapmayın, onların ayıplarını araştırmayın. Kim onların ayıplarını araştırırsa, Allah da onun ayıbını araştırır. Allah kimin ayıbını araştırırsa, onu evinin içinde rezil eder.” (Ebû Dâvûd)",
    "Saîd b. Zeyd’in rivayetine göre de şöyle buyurmuştur: “Faizin en büyüklerinden biri, haksız yere bir Müslümanın namusuna dil uzatmaktır.” (Ebû Dâvûd)"
  ], "aciklama": [
    "Âyetteki benzetme Kur’ân’ın en sarsıcı benzetmelerinden biridir: Gıybet, ölmüş kardeşinin etini yemek gibidir. Neden ölü? Çünkü gıybet edilen kişi orada değildir, kendini savunamaz; tıpkı bir ölü gibi. Neden kardeş? Çünkü bütün mü’minler kardeştir.",
    "Âyetin sonu da çok ince: “İşte bundan tiksindiniz!” Yani Allah bizim fıtratımıza soruyor: Bundan tiksinmiyor musunuz? O hâlde gıybetten de tiksinin.",
    "Mi‘rac hadisi, gıybetin cezasının şeklini gösteriyor: İnsanların yüzüne ve namusuna saldıranlar, kendi yüzlerini tırmalıyorlar. Ceza, suçun aynasıdır.",
    "“Faizin en büyüğü” hadisi de çok ilginç: Faiz, birinin malını haksız yere artırarak almaktır. Gıybet de birinin namusundan haksız yere bir şey almaktır. Namus ise maldan daha kıymetlidir."
  ], "ornek": [
    "Bir cenaze evinde herkes ölen kişiyi hayırla anıyor. Kimse onun arkasından kötü konuşmaya cesaret edemiyor; çünkü “Ölünün arkasından konuşulmaz” deriz. Âyet bize şunu soruyor: Dirinin arkasından konuşmak, ölünün etini yemekten farklı mı?",
    "Bir anne çay saatinde komşu kadınlarla oturuyor; konu bir başka komşunun gelinine geliyor. Herkes bir şey ekliyor. Âyetin benzetmesini o masaya koysak: Ortada bir tabak var ve herkes ondan bir parça alıyor."
  ]},
  {"baslik": "Gıybet nedir?", "sayfa": 142, "metin": [
    "Gıybetin tarifi şudur: Kardeşini, duysa hoşlanmayacağı bir şeyle anmak. Bu, onun bedenindeki, soyundaki, ahlâkındaki, fiilindeki, sözündeki, dinindeki ya da dünyasındaki bir eksiklik olabilir; hatta elbisesi, evi ve bineği bile.",
    "Bedeninde: gözünün çapaklı, şaşı, kel, kısa ya da uzun, siyah ya da sarı olduğunu söylemek gibi. Soyunda: “Babası şuydu, ayakkabı tamircisiydi, çöpçüydü” gibi hoşlanmayacağı her şey. Ahlâkında: “Huysuz, cimri, kibirli, gösterişçi, çok öfkeli, korkak” demek gibi. Dinî fiillerinde: “Hırsız, yalancı, içkici, namazında gevşek, rükûsunu düzgün yapmaz, anne babasına iyi davranmaz” demek gibi. Dünya işlerinde: “Edepsiz, insanları hafife alır, çok konuşur, çok yer, çok uyur” demek gibi. Elbisesinde: “Kolu geniş, eteği uzun, elbisesi kirli” demek gibi.",
    "Peygamber Efendimiz bir gün sahabesine sordu: “Gıybet nedir, biliyor musunuz?” “Allah ve Resûlü bilir” dediler. Şöyle buyurdu: “Kardeşini hoşlanmayacağı bir şeyle anmandır.” Biri, “Ya söylediğim şey kardeşimde varsa?” dedi. Efendimiz şöyle buyurdu: “Söylediğin onda varsa gıybet etmiş olursun; yoksa ona iftira etmiş olursun.” (Müslim)",
    "Hz. Âişe şöyle anlatır: Peygamber Efendimiz’e, “Safiyye’nin şöyle şöyle olması sana yeter” dedim; yani kısa olduğunu kastettim. Efendimiz şöyle buyurdu: “Öyle bir söz söyledin ki, denize karışsa onu bulandırırdı.” (Ebû Dâvûd, Tirmizî)"
  ], "aciklama": [
    "Gazâlî’nin listesi çok uzun ve çok bilerek uzun. Çünkü biz gıybeti genellikle sadece “büyük ayıpları söylemek” sanırız. Hâlbuki “Çok uyuyor”, “Elbisesi hep buruşuk”, “Babası ayakkabıcıydı” gibi sözler de gıybettir.",
    "Hadisteki ölçü çok net ve çok önemli: Gıybetin şartı, söylenen şeyin doğru olmasıdır. Hepimizin en çok söylediği bahane “Ama doğru söylüyorum!”dur. Efendimiz’in cevabı: Doğruysa gıybet, yanlışsa iftira. Yani her iki durumda da günah.",
    "Hz. Âişe hadisi de çok etkileyici: Tek bir kelime, “kısa”. Hatta sadece bir işaret. Ve Efendimiz diyor ki: Bu söz denize karışsa denizi bulandırırdı. Biz bir okyanusu bulandıracak kadar kirli sözleri her gün söylüyoruz da farkında değiliz.",
    "Bazıları, “Dindeki kusurları söylemek gıybet değildir; çünkü Allah’ın kötülediği bir şeyi kötülemektir” demiştir. Gazâlî bunu kabul etmez. Birinin namazındaki ya da ahlâkındaki bir kusuru arkasından konuşmak da, ona faydası yoksa, gıybettir."
  ], "ornek": [
    "Bir düğünde gelinin elbisesi hakkında: “Biraz sade olmuş, değil mi?” Bir öğretmen hakkında: “Ders anlatmayı bilmiyor ama iyi adam.” Bir komşu hakkında: “Arabası hep kirli.” Hepsi küçük; ama hadisin tarifine göre hepsi gıybet.",
    "Biri, “Ben gıybet etmiyorum, sadece doğruyu söylüyorum” diyor. Efendimiz’in cevabını hatırlayalım: Doğruyu söylüyorsan gıybet ediyorsun; doğru değilse iftira ediyorsun. Üçüncü bir ihtimal yok."
  ]},
  {"baslik": "Gıybet sadece dille olmaz", "sayfa": 143, "metin": [
    "Bil ki dille anmak, kardeşinin eksikliğini başkasına anlattığı ve hoşlanmadığı şeyi bildirdiği için haram kılınmıştır. Bu yüzden ima açıkça söylemek gibidir, fiil de söz gibidir. İşaret, ima, kaş göz hareketi, yazı ve maksadı anlatan her hareket gıybete girer ve haramdır.",
    "Bunlardan biri, Hz. Âişe’nin şu sözüdür: “Yanımıza bir kadın girdi. Dönüp gidince, elimle onun kısa olduğunu işaret ettim. Efendimiz, ‘Onu gıybet ettin’ buyurdu.” Taklit de bundandır: Topallayarak ya da onun yürüdüğü gibi yürümek. Bu, gıybetten de ağırdır; çünkü tarifte ve anlatmada daha etkilidir.",
    "Kalemle yapılan gıybet de böyledir; çünkü kalem iki dilden biridir. Bir yazarın kitabında belirli bir kişiyi anıp sözünü kötülemesi gıybettir; ancak onu anmayı gerektiren bir mazeret varsa başka. Ama “Bir topluluk şöyle dedi” demek gıybet değildir. Gıybet, belirli bir kişiye, diri ya da ölü, dil uzatmaktır.",
    "“Bugün yanımızdan geçenlerden biri” ya da “Gördüğümüz biri” demek de, dinleyen kişi bundan belirli birini anlıyorsa gıybettir. Çünkü yasak olan, kimin kastedildiğini anlatmaktır; nasıl anlatıldığı değil.",
    "Peygamber Efendimiz birinden hoşlanmadığı bir şey görünce, “Bazı insanlara ne oluyor ki şöyle şöyle yapıyorlar?” derdi. (Buhârî, Ebû Dâvûd) Böylece kimseyi belirtmezdi."
  ], "aciklama": [
    "Bu bölüm gıybetin kapsamını genişletiyor. Bir arkadaşımız odadan çıkınca göz göze gelip gülmek, kaşımızı kaldırmak, birinin yürüyüşünü taklit etmek… Bunlar ağzımızdan tek kelime çıkmasa da gıybettir.",
    "Taklit hakkındaki söz çok dikkat çekici: Taklit, gıybetten de ağırdır. Çünkü bir sözle anlatılandan çok daha canlı bir resim çizer. Televizyonlarda insanların taklit edilip güldürüldüğü programları bu ölçüyle bir düşünelim.",
    "“Kalem iki dilden biridir” sözü bugün çok daha geniş bir alana bakıyor: Mesajlar, yorumlar, gönderiler. Bir WhatsApp grubunda birinin hakkında yazılan bir cümle, söylenmiş bir söz kadar gıybettir; hatta kalıcı olduğu için belki daha ağırdır.",
    "Efendimiz’in “Bazı insanlara ne oluyor?” yöntemi ise bir öğretmen, bir anne baba, bir sohbet hocası için harika bir örnek: Hatayı düzeltmek için kişiyi teşhir etmeye gerek yok."
  ], "ornek": [
    "Bir toplantıda yöneticimiz konuşurken iki arkadaş birbirine bakıp gözlerini deviriyor. Tek kelime yok; ama herkes ne demek istediklerini anladı. Gazâlî’ye göre bu da gıybettir.",
    "Bir caminin imamı hutbede “Bazı kardeşlerimiz namaz sırasında telefonla konuşuyor” diyor. Kimseyi işaret etmiyor ama herkes kendi payına düşeni alıyor. Bu, Efendimiz’in yöntemidir."
  ]},
  {"baslik": "Dindar görünen gıybet", "sayfa": 144, "metin": [
    "Gıybetin en kötü türü, riyakâr okuyucuların gıybetidir. Çünkü onlar maksatlarını salih insanların diliyle anlatırlar; böylece kendilerini gıybetten sakınıyor gibi gösterirler. Ama cahillikleri yüzünden, iki çirkin şeyi, gıybet ile riyayı bir araya getirdiklerini bilmezler.",
    "Mesela yanında bir insan anılınca şöyle der: “Bizi sultanların kapısına girmekle ve dünyalık peşinde koşmakla imtihan etmeyen Allah’a hamdolsun.” Ya da “Hayâsızlıktan Allah’a sığınırız; Allah’tan bizi korumasını dileriz” der. Hâlbuki maksadı, başkasının ayıbını dua kılığında anlatmaktır.",
    "Bazen de gıybet etmek istediği kişiyi önce över: “Falanın hâli ne güzeldir! İbadetlerinde hiç kusur etmezdi. Ama ona da hepimizin başına gelen bir şey geldi: sabrı azaldı.” Kendini de anar; ama maksadı, bunun içinde başkasını kötülemek ve kendini kötüler gibi yaparak salihlere benzetip kendini övmektir. Böylece hem gıybet etmiş, hem riya yapmış, hem de kendini temize çıkarmış olur; üç çirkinliği birleştirir. Cahilliği yüzünden kendini gıybetten sakınan salihlerden sanır.",
    "Bundan biri de, gıybeti hayret ederek dinlemektir. Hayretini gösterir ki gıybet edenin şevki artsın ve daha çok anlatsın: “Hayret! Ben onu böyle bilmezdim; hep hayırla bilirdim. Allah bizi böyle bir beladan korusun!” Bunların hepsi gıybet edeni tasdik etmektir. Gıybeti tasdik etmek de gıybettir; hatta susan bile gıybet edenin ortağıdır."
  ], "aciklama": [
    "Bu bölüm belki de dindar insanlar için yazılmış en sert bölümdür. Gazâlî, gıybetin en sinsi şeklinin, dindar bir kılığa bürünmüş gıybet olduğunu söylüyor: “Allah bizi korusun”, “Ne yazık”, “Allah ıslah etsin” diye başlayan cümleler.",
    "Bu cümlelerin kendisi güzeldir. Ama bir insanın kusurunu anlatmak için bir paravan olarak kullanılırsa, Gazâlî’ye göre üç günah birden işlenir: gıybet, riya (gösteriş) ve kendini temize çıkarmak.",
    "Dinleyenin payı da çok önemli: “Hayret! Gerçekten mi?” diyerek dinlemek, gıybeti besler. Gazâlî’ye göre susarak dinleyen bile ortaktır. Dinleyenin vazifesi, dili ile karşı çıkmak; korkarsa kalbiyle karşı çıkmak; kalkıp gidebiliyorsa gitmek ya da konuyu değiştirmektir.",
    "Gazâlî bir incelik daha ekliyor: “Sus” dediği hâlde kalbinde dinlemeye devam etmek istiyorsa, bu da nifaktır. Sadece elle “Sus” işareti yapmak da yetmez; gıybet edilen kişiyi açıkça savunmak gerekir. Peygamber Efendimiz şöyle buyurmuştur: “Kim kardeşinin namusunu (onun yokluğunda) savunursa, Allah kıyamet günü onun yüzünü ateşten korur.” (Tirmizî)"
  ], "ornek": [
    "Cami çıkışında biri: “Allah hepimizi korusun, falanın oğlu da içkiye başlamış diyorlar. Rabbim ailesine sabır versin.” Dua gibi başlıyor, dua gibi bitiyor; ama arada bir gencin namusu dağıtılıyor.",
    "Bir arkadaşımız gıybete başladığında “Abi, onun yerine bir salavat getirelim” demek ya da “O benim tanıdığım en cömert insanlardan biridir” diyerek onu savunmak… Hadisin müjdesi bu kişiye: Allah onun yüzünü ateşten korur."
  ]}
 ],
 "sorular": [
  "Gazâlî’nin listesine bak: Beden, soy, ahlâk, din, dünya, elbise. Bu hafta hangisi hakkında birinin arkasından konuştun?",
  "“Ama doğru söylüyorum” bahanesini hiç kullandın mı? Efendimiz’in cevabı bu bahaneyi nasıl ortadan kaldırıyor?",
  "Bir mecliste gıybet başladığında ne yapıyorsun? Gıybet edilen kişiyi savunmak için kullanabileceğin bir cümle belirle."
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyet: Hucurât, 12.',
  'Hadisler: “Her Müslümanın kanı, malı, namusu haramdır”: Müslim, Birr. Mi‘rac’da yüzlerini tırmalayanlar: Ebû Dâvûd, Edeb. “Ey diliyle iman edip…”: Ebû Dâvûd, Edeb. “Faizin en büyüklerinden biri, namusa dil uzatmaktır”: Ebû Dâvûd, Edeb. “Gıybet nedir, biliyor musunuz?”: Müslim, Birr. “Denize karışsa onu bulandırırdı”: Ebû Dâvûd, Edeb; Tirmizî, Kıyâmet. “Bazı insanlara ne oluyor ki…”: Buhârî, Edeb; Ebû Dâvûd, Edeb. “Kim kardeşinin namusunu savunursa…”: Tirmizî, Birr.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Gıybet zinadan daha ağırdır”; oruçlu iki kadının kusması; faiz ve otuz altı zina rivayeti; Mâiz hakkındaki leş rivayeti; Hz. Ebû Bekir ve Hz. Ömer’in katık rivayeti; “Dinleyen de gıybet edenlerden biridir”; “Huzurunda bir mü’min aşağılanıp da ona yardım etmeyen…”) hadis olarak metne alınmadı. İki kabir hadisi, Buhârî ve Müslim’deki sahih şekliyle (koğuculuk) Ders 12’de verilmiştir.'
 ]
}

# ------------------------------------------------------------------
D11 = {
 "id": "dilin-afetleri-11",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 11: Gıybet – Sebepleri, İlacı ve Keffâreti",
 "ozet": "Gıybetin on bir sebebi, her birinin ilacı, kalpten yapılan gıybet (sû-i zan) ve tecessüs, gıybetin caiz olduğu altı yer ve gıybetin keffâreti. Müflis kimdir ve Hasan-ı Basrî’nin hurma tabağı.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "يَا أَيُّهَا الَّذِينَ آمَنُوا اجْتَنِبُوا كَثِيرًا مِنَ الظَّنِّ إِنَّ بَعْضَ الظَّنِّ إِثْمٌ وَلَا تَجَسَّسُوا": "Yâ eyyühe’llezîne âmenü’ctenibû kesîran mine’z-zann, inne ba‘da’z-zanni ismun ve lâ tecessesû."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste gıybetin ne olduğunu ve şekillerini okuduk. Bu derste Gazâlî bir doktor gibi davranıyor: Önce hastalığın sebeplerini sayıyor, sonra ilacını veriyor.",
    "Sonra gıybetin kalpteki kökünü, kötü zannı ve onun meyvesi olan tecessüsü (ayıp araştırmayı) okuyacağız. Ardından gıybetin caiz olduğu altı istisnai yeri ve en sonda da gıybet eden kişinin nasıl temizleneceğini, yani keffâreti.",
    "Bu ders, Dilin Âfetleri serisinin belki de en pratik dersidir."
  ]},
  {"baslik": "Gıybetin sebepleri", "sayfa": 145, "metin": [
    "Gıybete sevk eden sebepler çoktur; ama hepsi on bir sebepte toplanır. Sekizi herkeste görülür, üçü ise dindarlara ve havassa mahsustur.",
    "Birincisi öfkeyi dindirmektir. Biri öfkelenince onun kötülüklerini anarak içini soğutur. Öfke dindirilemezse içte birikir ve kalıcı bir kine dönüşür; bu kin de sürekli kötülükleri anmaya sebep olur. İkincisi arkadaşlara uymaktır. Onlar namuslarla eğleniyorsa, karşı çıkarsa kendisini ağır bulup ondan uzaklaşacaklarını düşünür; onlara uyar ve bunu iyi geçinmek sanır.",
    "Üçüncüsü, birinin kendisini kötüleyeceğini sezip ondan önce davranmaktır. Dördüncüsü, bir şeyle itham edilince ondan sıyrılmak için onu yapanı anmaktır. Beşincisi gösteriş ve övünmektir: “Falan cahildir, anlayışı kıttır” diyerek kendi üstünlüğünü göstermek. Altıncısı hasettir: İnsanların övdüğü, sevdiği birini kıskanıp ondan o nimetin gitmesini istemek; bunun yolu olarak da onu kötülemek. Yedincisi eğlence ve vakit geçirmektir: İnsanları güldürmek için başkalarının ayıplarını anlatmak. Sekizincisi alay ve küçük görmektir.",
    "Dindarlara mahsus üç sebep ise en gizli ve en ince olanlardır. Çünkü bunlar, şeytanın hayır kılığında sakladığı şerlerdir. Birincisi, dinî bir yanlışa hayret etmektir: “Falandan gördüğüm şeye ne kadar şaşırdım!” Doğru söylüyor, hayreti de münkere karşı; ama hakkı, hayret edip ismini anmamaktı. İkincisi merhamettir: “Zavallı falan, onun durumu beni çok üzdü.” Üzüntüsü samimi; ama üzüntü onu ismini anmaktan sakınmaktan alıkoyuyor. Üçüncüsü Allah için öfkelenmektir: Bir münkeri görünce öfkelenip onu yapanın ismini anmak. Hâlbuki vazifesi, öfkesini o kişiye emr-i bi’l-ma‘rûf ile göstermekti."
  ], "aciklama": [
    "Bu liste bir ayna gibi. Gıybet ettiğimizde neden ettiğimize dürüstçe bakarsak, mutlaka bu on bir sebepten birini buluruz: öfke, arkadaşlara uymak, kendini savunmak, kendini öne çıkarmak, kıskançlık, eğlence…",
    "En dikkat çekici olanlar son üç sebep: hayret, merhamet ve Allah için öfke. Bunların üçü de güzel duygulardır. Ama şeytan bu güzel duyguları gıybetin kapısına çevirir. “Zavallı falanın oğlu” diye başlayan bir cümle, merhamet kılığında bir gıybet olabilir.",
    "Gazâlî’nin bu sebepleri sayması boşuna değil: Bir hastalığı tedavi etmek için önce sebebini bilmek gerekir. Gıybetin ilacı da her sebebe göre farklıdır."
  ], "ornek": [
    "İş yerinde bir arkadaşımız terfi aldı. Biz de mutfakta “Aslında o kadar da çalışkan değil, patronla arası iyi” diyoruz. Bu cümlenin sebebi ne? Gazâlî’nin listesine göre altıncı sebep: haset.",
    "Bir arkadaş grubunda herkes bir öğretmenin arkasından konuşuyor. Biz de “Ben de bir şey ekleyeyim, yoksa dışlanırım” diye konuşuyoruz. İkinci sebep: arkadaşlara uymak. Ama Gazâlî’nin dediği gibi, insanların rızası için Allah’ın gazabını satın alıyoruz."
  ]},
  {"baslik": "İlacı: Hesabı bilmek", "sayfa": 147, "metin": [
    "Bil ki bütün kötü ahlâk, ilim ve amel karışımı bir macunla tedavi edilir. Her hastalığın ilacı, sebebine zıt olanı kullanmaktır.",
    "Genel ilaç şudur: Gıybet eden, gıybetiyle Allah’ın gazabına kendini maruz bıraktığını bilmelidir. Gıybetin kıyamet günü onun iyiliklerini götüreceğini, iyiliklerinin gıybet ettiği kişinin namusundan aldığının karşılığı olarak ona aktarılacağını bilmelidir. İyiliği yoksa, o kişinin günahları kendisine yüklenir. Belki tek bir günah aktarılır ve terazisi onunla ağır basıp ateşe girer.",
    "Bir adam Hasan-ı Basrî’ye, “Duydum ki beni gıybet ediyormuşsun” dedi. Hasan şöyle cevap verdi: “Senin değerin benim yanımda, seni iyiliklerimde hakem yapacak kadar büyük değil.”",
    "Bir ayıp bulursa, kendi nefsini kötülemeyi bırakıp başkasını kötülemekten utanmalıdır. O ayıp yaratılıştan gelen bir şeyse, onu kötülemek Yaratan’ı kötülemektir; çünkü bir sanatı kötüleyen, onun sanatkârını kötülemiş olur. Bir adam bir hakîme, “Ey çirkin yüzlü!” dedi. Hakîm şöyle cevap verdi: “Yüzümü yaratmak bana bırakılmıştı da güzel mi yapmadım?”",
    "Kendinde bir ayıp bulamazsa da Allah’a şükretsin; ayıpların en büyüğüyle kendini kirletmesin. Çünkü insanları kötülemek ve ölü eti yemek ayıpların en büyüğüdür. İnsaf etse, kendinin her ayıptan uzak olduğunu zannetmesinin, kendini tanımamak olduğunu ve bunun da en büyük ayıplardan olduğunu anlardı."
  ], "aciklama": [
    "Gazâlî’nin genel ilacı bir muhasebe: Kıyamet günü gıybet ettiğimiz kişiye iyiliklerimizi vereceğiz. Peygamber Efendimiz bunu “müflis” hadisinde anlatmıştır: “Ümmetimden müflis, kıyamet günü namaz, oruç ve zekâtla gelir. Ama şuna sövmüş, buna iftira etmiş, şunun malını yemiş, bunun kanını dökmüş, şunu dövmüştür. Bunun iyiliklerinden ona, şunun iyiliklerinden buna verilir. İyilikleri biterse, onların günahları alınıp onun üzerine atılır; sonra ateşe atılır.” (Müslim)",
    "Hasan-ı Basrî’nin cevabı ne kadar zarif: “Seni iyiliklerime hakem yapacak kadar değerli görmüyorum.” Yani gıybet ettiğin kişiye iyiliklerini hediye ediyorsun. Kime hediye ettiğine dikkat et!",
    "Hakîmin cevabı da çok derin: Bir insanın yaratılışındaki bir kusuru kötülemek, Allah’ın sanatına dil uzatmaktır.",
    "Son cümle ise bir tokat gibi: “Kendini ayıpsız sanmak, en büyük ayıptır.” Gıybet eden, farkında olmadan kendini başkalarından üstün görmektedir."
  ], "ornek": [
    "Bir mağazada kasada iken cüzdanımızı açıp içindeki paraları bir yabancıya dağıttığımızı düşünelim. Delilik deriz. Müflis hadisine göre gıybet ettiğimiz her seferinde, ahiret cüzdanımızdan bir şeyler veriyoruz. Hem de belki hiç sevmediğimiz birine.",
    "Biri bizim arkadaşımızın kilosu hakkında alaycı bir söz söylüyor. Hakîmin cevabını hatırlayalım: O bedeni o mu yarattı? Allah’ın yarattığı bir şeyle alay etmek, kimin sanatıyla alay etmektir?"
  ]},
  {"baslik": "Her sebebin ilacı", "sayfa": 148, "metin": [
    "Öfkenin ilacı, kendine şöyle demektir: “Ben öfkemi onun üzerinde yürütürsem, belki Allah da beni gıybet yüzünden gazabına uğratır; çünkü O beni bundan nehyetti, ben ise O’nun yasağına cüret ettim.” Peygamber Efendimiz şöyle buyurmuştur: “Kim öfkesini, onu yürütmeye gücü yettiği hâlde yutarsa, Allah kıyamet günü onu bütün insanların önünde çağırır ve hurilerden dilediğini seçmesini ister.” (Ebû Dâvûd, Tirmizî)",
    "Arkadaşlara uymanın ilacı şunu bilmektir: İnsanların rızası için Allah’ın gazabını istersen, Allah sana öfkelenir. Başkasını yüceltip Mevlâ’nı küçümsemeye nasıl razı olursun?",
    "“Falan da haram yiyor, falan da sultanın malını alıyor” diye kendini mazur göstermek cahilliktir. Çünkü kendine örnek alınmayacak birini örnek alıyorsun. Allah’ın emrine muhalefet eden, kim olursa olsun örnek alınmaz. Başkası ateşe girse ve sen girmemeye güç yetirsen, ona uymazsın. Senin hâlin, keçinin dağın tepesinden kendini attığını görüp kendini de atan koyunun hâline benzer. Koyunun dili olsa da “Keçi benden akıllıydı, o kendini helak etti, ben de öyle yapıyorum” dese, onun cahilliğine gülerdin. Kendi hâlin de onun gibi; ama kendine gülmüyorsun!",
    "Hasetle yapılan gıybet ise iki azabı birleştirmektir. Dünyada haset ile azap çekiyordun; buna kanaat etmeyip âhiret azabını da ekledin. Kıskandığın kişiyi hedef aldın ama kendini vurdun. İyiliklerini ona hediye ettin. Ona zarar vermedin, kendine zarar verdin. Hatta belki senin kıskançlığın ve kötülemen, onun faziletinin yayılmasına sebep oldu. Şair ne güzel söylemiş: “Allah bir faziletin yayılmasını isterse, onun için hasetçi bir dil hazırlar.”",
    "Kısacası bütün bunların ilacı sadece marifettir: Bu hakikatleri bilmek ve onlara iman etmek. İmanı bunların hepsine kuvvetli olanın dili, ister istemez gıybetten durur."
  ], "aciklama": [
    "Gazâlî her sebep için ayrı bir reçete yazıyor. Öfke için: Allah’ın senin üzerindeki öfkesini düşün. Arkadaşlara uymak için: Kimin rızasını kimin rızasına tercih ettiğine bak.",
    "Koyun ile keçi benzetmesi bu dersin en akılda kalan tablosu: “Herkes yapıyor” bahanesi, uçurumdan atlayan keçinin ardından atlayan koyunun mantığıdır.",
    "Haset hakkındaki söz de çok derin: Kıskandığın kişiyi kötülerken aslında ona iyilik yapıyorsun; iyiliklerini ona veriyorsun ve belki onu daha da meşhur ediyorsun. Şairin beyti tam bunu anlatıyor.",
    "Sonuç cümlesi bütün dersin özeti: İlaç, bilgidir. Ama kuru bir bilgi değil, iman olmuş bir bilgi. Kıyamet gününe gerçekten inanan, gıybet etmeye cesaret edemez."
  ], "ornek": [
    "Bir arkadaşımız bize haksızlık etti; içimiz yanıyor ve herkese anlatmak istiyoruz. Öfkemizi yutup sustuğumuzda, hadis bize bir müjde veriyor. O an zor; ama kıyamet günü bütün insanların önünde çağrılmak…",
    "“Herkes kocasını, karısını, kaynanasını konuşuyor, ben de konuşuyorum” diyen bir kadın düşünelim. Gazâlî’nin koyunu bize bakıyor: Keçi atladı diye sen de mi atlayacaksın?"
  ]},
  {"baslik": "Kalbin gıybeti: Kötü zan", "sayfa": 149, "metin": [
    "Bil ki kötü zan, kötü söz gibi haramdır. Başkasının kötülüklerini diliyle anlatmak sana haram olduğu gibi, kendi kendine konuşup kardeşin hakkında kötü zanda bulunmak da haramdır. Bununla kastettiğim, kalbin bir başkası hakkında kötülükle hüküm verip ona bağlanmasıdır. Gelip geçen düşünceler ve iç konuşmaları affedilmiştir; hatta şüphe de affedilmiştir. Yasak olan, zannetmektir; zan da nefsin dayandığı ve kalbin meylettiği şeydir.",
    "Allah Teâlâ şöyle buyurur:",
    "يَا أَيُّهَا الَّذِينَ آمَنُوا اجْتَنِبُوا كَثِيرًا مِنَ الظَّنِّ إِنَّ بَعْضَ الظَّنِّ إِثْمٌ وَلَا تَجَسَّسُوا ((“Ey iman edenler! Zannın çoğundan kaçının. Çünkü zannın bir kısmı günahtır. Birbirinizin ayıbını araştırmayın.” Hucurât, 12))",
    "Bunun haram olmasının sebebi şudur: Kalplerin sırlarını gaybleri bilen Allah’tan başkası bilmez. O hâlde, açıkça, yoruma yer bırakmayacak şekilde görmedikçe, başkası hakkında kötü bir inanca sahip olamazsın. Gözünle görmediğin, kulağınla duymadığın hâlde kalbine düşen şeyi şeytan sana atmıştır; onu yalanla. Çünkü o, fâsıkların en fâsıkıdır. Allah Teâlâ, “Bir fâsık size bir haber getirirse onu iyice araştırın” buyurur. (Hucurât, 6) İblîs’i tasdik etmek caiz değildir.",
    "Kötü zannın bağlandığının alameti şudur: Kalp ona karşı değişir; ondan biraz uzaklaşır, onu ağır bulur, ona ilgisini, ikramını ve onun için üzülmeyi azaltır. Şeytan bazen en küçük bir işaretle kalbe insanların kötülüğünü yerleştirir ve ona “Bu senin zekânın, çabuk anlamanın eseridir” der. Hâlbuki o kişi, Allah’ın nuruyla değil, şeytanın aldatmasıyla ve karanlığıyla bakmaktadır.",
    "Kötü zannın meyvelerinden biri de tecessüstür. Çünkü kalp zanla yetinmez, kesin bilgi ister ve araştırmaya başlar. Bu da yasaklanmıştır. Gıybet, kötü zan ve tecessüs tek bir âyette yasaklanmıştır. Tecessüs, Allah’ın kullarını Allah’ın örtüsü altında bırakmamak, perdeyi yırtıp gizli olanı ortaya çıkarmaya çalışmaktır."
  ], "aciklama": [
    "Gazâlî burada gıybetin kökünü gösteriyor: Kalp. Dilden önce kalp gıybet eder. Önce bir zan doğar, sonra araştırma başlar, sonra dil konuşur. Hucurât sûresindeki âyet bu üçünü sırayla yasaklıyor: zan, tecessüs, gıybet.",
    "Ama çok rahatlatıcı bir ayrım da yapıyor: Aklımızdan geçen düşünceler ve şüpheler affedilmiştir. Yasak olan, o düşünceye inanıp kalbimizi ona göre değiştirmektir.",
    "Kötü zannın alameti çok pratik bir ölçü: Biri hakkında bir şey duyduk ve ona karşı soğuduk mu? Selamımız azaldı mı? Ziyaretimiz kesildi mi? Bunlar, zannın kalbe yerleştiğini gösterir.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Zandan sakının; çünkü zan sözlerin en yalanıdır. Birbirinizin ayıbını araştırmayın, gizli hâllerini öğrenmeye çalışmayın…” (Buhârî, Müslim)",
    "Gazâlî bir tavsiye de veriyor: Bir Müslümanın bir hatasını kesin bir delille öğrenirsen, onu gizlice nasihat et. Ama nasihat ederken onun eksikliğini bildiğin için seviniyorsan ve kendini ondan üstün görüyorsan, bu da başka bir hastalıktır. Onun hatasını kendi hatan gibi üzülerek düzeltmeye çalış."
  ], "ornek": [
    "Bir komşu her gece geç saatte eve geliyor. Hemen bir zan doğuyor: “Nerede geziyor acaba?” Belki gece vardiyasında çalışıyor, belki hasta bir annesine bakıyor. Gazâlî’ye göre kalbe düşen bu zannı şeytan atmıştır; onu yalanlamak gerekir.",
    "Bir eşin, eşinin telefonunu gizlice karıştırması… Bugün en yaygın tecessüs budur. Âyet açık: “Ayıp araştırmayın.” Şüphe varsa konuşmak, sormak; ama gizlice perde yırtmamak."
  ]},
  {"baslik": "Gıybetin caiz olduğu altı yer", "sayfa": 151, "metin": [
    "Başkasının kötülüklerini anmaya ruhsat veren şey, şeriatta doğru olan ve ancak onunla ulaşılabilen bir maksattır. Bu da gıybetin günahını kaldırır. Bunlar altı yerdir.",
    "Birincisi zulmü bildirmektir. Bir hâkimi zulüm ve rüşvetle anan, zulme uğramamışsa gıybet etmiş olur. Ama zulme uğrayan kişi, hakkını alabilmek için onu daha üst bir makama şikâyet edebilir. Peygamber Efendimiz şöyle buyurmuştur: “Hak sahibinin söz hakkı vardır.” (Buhârî, Müslim) “Zenginin borcunu geciktirmesi zulümdür.” (Buhârî, Müslim)",
    "İkincisi bir münkeri değiştirmek ve günahkârı doğru yola döndürmek için yardım istemektir. Hz. Ömer’e, Ebû Cendel’in Şam’da içki içtiği haber verildiğinde, ona şu âyetleri yazdı: “Hâ Mîm. Bu Kitap, mutlak güç sahibi, her şeyi bilen Allah tarafından indirilmiştir. O, günahı bağışlayan, tövbeyi kabul eden, cezası çetin olandır…” (Mü’min, 1-3) Ebû Cendel tövbe etti. Hz. Ömer bunu haber vereni gıybet etmiş saymadı; çünkü maksadı nasihatti.",
    "Üçüncüsü fetva istemektir. Ebû Süfyân’ın hanımı Hind, Efendimiz’e, “Ebû Süfyân cimri bir adamdır; bana ve çocuğuma yetecek kadar vermiyor. Onun haberi olmadan alabilir miyim?” dedi. Efendimiz, “Sana ve çocuğuna yetecek kadarını örfe uygun şekilde al” buyurdu. (Buhârî, Müslim) Hind cimriliği söyledi; ama Efendimiz onu azarlamadı, çünkü maksadı fetva almaktı.",
    "Dördüncüsü bir Müslümanı bir kötülükten sakındırmaktır. Evlenmek ya da emanet bırakmak için danışılan kişi, bildiğini nasihat maksadıyla söyleyebilir. Fâtıma bint Kays, kendisini isteyen iki kişiyi Efendimiz’e danıştığında, Efendimiz onlardan biri için “Malı yoktur”, öbürü için de “Asasını omzundan indirmez (yani sert davranır)” buyurmuştur. (Müslim)",
    "Beşincisi, bir kişinin bir lakapla tanınmış olmasıdır: “A‘rec (topal)”, “A‘meş (gözü zayıf)” gibi. Âlimler bunu tanıtmak için kullanmışlardır. Ama başka bir şekilde tanıtmak mümkünse o daha iyidir. Altıncısı, günahını açıkça işleyen ve bundan utanmayan kimsedir. Onun açıkça yaptığı şeyi anmanın günahı yoktur; ama gizlediği şeyleri anmak yine gıybettir."
  ], "aciklama": [
    "Bu altı istisna, gıybet yasağının insanların hakkını korumak için olduğunu gösteriyor. Zulme uğrayan susmak zorunda değildir. Fetva isteyen, durumunu anlatabilir. Evlilik için danışılan, bildiğini söylemelidir.",
    "Fâtıma bint Kays hadisi özellikle önemli: Bugün bir aile, kızını isteyen bir genç hakkında bize soru sorduğunda, bildiğimiz önemli bir kusuru saklamak ihanettir. Ama bunu da sadece gerektiği kadar, nasihat niyetiyle ve abartmadan söyleriz.",
    "Gazâlî her istisnada aynı uyarıyı yapıyor: Niyet. Aynı söz, nasihat niyetiyle söylenirse caiz, haset ya da intikam niyetiyle söylenirse gıybettir. Şeytan bu kapıda çok oyun oynar: “Ben onu uyarmak için söylüyorum” dediğimiz şeyin altında bazen eski bir kırgınlık yatar.",
    "Ebû Cendel hikâyesi de çok güzel: Hz. Ömer, içki içen bir sahabiyi teşhir etmedi; ona bir âyetle mektup yazdı. Ve o âyet bir hayatı değiştirdi. Haber veren de bunu gıybet için değil, onun kurtulması için yapmıştı."
  ], "ornek": [
    "Bir anne, kızını isteyen gencin ailesini, o genci tanıyan bir komşusuna soruyor. Komşu, gencin kumar borcu olduğunu biliyor. Söylememek, bir genç kızın hayatını tehlikeye atmaktır. Fâtıma bint Kays hadisi bu komşuya yol gösteriyor: Sadece gerekeni, nasihat niyetiyle söyle.",
    "Bir kadın, eşinin kendisine şiddet uyguladığını bir hocaya anlatıp ne yapması gerektiğini soruyor. Bu gıybet değil, fetva istemektir. Hind’in hadisi bunun delilidir."
  ]},
  {"baslik": "Gıybetin keffâreti", "sayfa": 152, "metin": [
    "Gıybet edenin yapması gereken şudur: Pişman olmak, tövbe etmek ve yaptığına üzülmek; böylece Allah’ın hakkından kurtulmak. Sonra gıybet ettiği kişiden helallik istemek; böylece onun hakkından da kurtulmak. Helalliği de üzgün, pişman ve mahcup olarak istemelidir. Çünkü riyakâr kişi, sırf takvalı görünmek için helallik ister; hâlbuki içi pişman değildir. Bu da başka bir günah olur.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Kimin üzerinde kardeşinin namusundan ya da başka bir şeyden bir hakkı varsa, dinarın ve dirhemin olmadığı gün gelmeden bugün onunla helalleşsin. Eğer salih bir ameli varsa, zulmü kadar ondan alınır. Hiç iyiliği yoksa, arkadaşının günahlarından alınıp onun üzerine yüklenir.” (Buhârî)",
    "Gıybet edilen kişiye ulaşamıyorsa, ya uzaktaysa ya da ölmüşse, onun için çok istiğfar ve dua etmeli, çok iyilik yapmalıdır. Mücâhid şöyle demiştir: “Kardeşinin etini yemenin keffâreti, onu övmen ve ona hayır dua etmendir.”",
    "Helallik istemenin yolu, gıybet ettiği kişiyi çok övmek ve ona sevgi göstermek, bunu kalbi hoşnut oluncaya kadar sürdürmektir. Kalbi hoşnut olmazsa bile, özrü ve sevgisi kıyamette gıybet günahının karşısına konacak bir iyilik olarak yazılır.",
    "Rivayet edilir ki bir adam Hasan-ı Basrî’ye, “Falan seni gıybet etti” dedi. Hasan, o kişiye bir tabak taze hurma gönderdi ve şöyle dedi: “Duydum ki iyiliklerinden bir kısmını bana hediye etmişsin. Ben de karşılık vermek istedim. Beni mazur gör; çünkü senin hediyene tam karşılık vermeye gücüm yetmez.”"
  ], "aciklama": [
    "Gıybetin iki tarafı var: Allah’ın hakkı ve kulun hakkı. Allah’ın hakkı tövbeyle, kulun hakkı ise helallikle temizlenir. İkisi de gereklidir.",
    "Ama helallik isterken dikkat: Bazen helallik istemek, karşıdakini daha çok üzer. “Senin hakkında şöyle şöyle dedim, hakkını helal et” demek, onun bilmediği bir kırgınlığı ona taşımak olabilir. Âlimlerin bir kısmı, böyle durumlarda ayrıntı vermeden genel bir helallik istemeyi ve o kişi hakkında hayırla konuşmayı tavsiye eder.",
    "Mücâhid’in tavsiyesi çok güzel ve pratik: Gıybet ettiğin yerde onu övmek. Aynı mecliste, aynı kişilerin önünde onun bir iyiliğini anmak. Böylece bozduğun şeyi aynı yerde onarırsın.",
    "Hasan-ı Basrî’nin hurma tabağı bu dersin en güzel sonu olabilir: Gıybet edilen kişi aslında kazanandır; çünkü ona iyilikler hediye edilmektedir. Hasan bunu bildiği için kızmadı, aksine teşekkür etti. Hem de bir mizah ve hikmetle karşısındakini utandırarak uyardı."
  ], "ornek": [
    "Bir arkadaşımızın arkasından yıllar önce konuşmuştuk; o da duymuştu ve aramız soğumuştu. Bir bayram günü ona gidip elini sıkıyoruz: “Hakkını helal et, sana karşı hatalarım oldu.” O an belki zor; ama yıllardır taşıdığımız bir yük kalkıyor.",
    "Gıybet ettiğimiz kişi vefat etmiş. Artık helallik isteyemeyiz. Ama onun için bir Yasin okuyabilir, adına bir sadaka verebilir, onu hayırla anabiliriz. Kapı kapanmadı; sadece şekli değişti."
  ]}
 ],
 "sorular": [
  "Gazâlî’nin on bir sebebinden hangisi seni en çok gıybete sürüklüyor? Onun ilacı ne?",
  "Son zamanlarda birine karşı kalbin soğudu mu? Bu bir gerçeğe mi, yoksa bir zanna mı dayanıyor?",
  "Gıybet ettiğin ve helallik istemen gereken biri var mı? Mücâhid’in tavsiyesini nasıl uygulayabilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Hucurât, 6 ve 12; Mü’min, 1-3.',
  'Hadisler: Müflis hadisi: Müslim, Birr. Öfkeyi yutanın hurileri seçmesi: Ebû Dâvûd, Edeb; Tirmizî, Birr. “Zandan sakının; zan sözlerin en yalanıdır…”: Buhârî, Edeb; Müslim, Birr. “Hak sahibinin söz hakkı vardır”: Buhârî, İstikrâz; Müslim, Müsâkât. “Zenginin borcunu geciktirmesi zulümdür”: Buhârî, Havâle; Müslim, Müsâkât. Hind ve Ebû Süfyân: Buhârî, Nafakât; Müslim, Akdiye. Fâtıma bint Kays: Müslim, Talâk. “Dinarın ve dirhemin olmadığı gün gelmeden helalleşsin”: Buhârî, Mezâlim.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Ateş kuru otu yaktığı gibi gıybet de iyilikleri yakar”; cehennemin öfkesini günahla dindirenlere mahsus kapısı; “Allah Müslümanın kanını, malını ve hakkında kötü zannı haram kıldı”; “Mü’minde üç şey vardır…”; “Fâcirin ayıbını söylemekten çekinir misiniz?”; “Hayâ örtüsünü atanın gıybeti olmaz”; “Gıybet ettiğinin keffâreti onun için istiğfardır”; Ebû Damdam rivayeti) hadis olarak metne alınmadı. Âmir b. Vâsile’nin uzun hikâyesi kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D12 = {
 "id": "dilin-afetleri-12",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 12: Koğuculuk ve İki Dillilik",
 "ozet": "On altıncı ve on yedinci âfet: Söz taşımak (nemîme) ve iki düşman arasında iki yüzlü olmak. İki kabir, koğuculuk yapana karşı altı vazife, Ömer b. Abdülazîz’in iki âyetli cevabı, bir kölenin iki kabileyi birbirine düşürmesi ve ateşten iki dil.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "لَا يَدْخُلُ الْجَنَّةَ قَتَّاتٌ": "Lâ yedhulu’l-cennete kattât."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Gıybetten sonra onun kardeşi olan bir âfete geliyoruz: Koğuculuk, yani nemîme. Gıybet, birinin arkasından konuşmaktır. Nemîme ise o konuşmayı alıp sahibine taşımak, iki insanın arasını bozmaktır.",
    "Sonra da on yedinci âfet: İki dillilik. İki düşman arasında, ikisine de onların hoşuna gidecek şekilde konuşmak.",
    "Gazâlî bu derste bize bir de pratik bir yol gösteriyor: Biri bize söz taşıdığında ne yapmalıyız? Altı vazife."
  ]},
  {"baslik": "Söz taşıyan cennete giremez", "sayfa": 153, "metin": [
    "Allah Teâlâ şöyle buyurur: “Durmadan kusur arayan, söz taşıyıp duran… Kaba, bunun yanında da soysuz olan kimseye uyma.” (Kalem, 11-13) Yine şöyle buyurur: “Arkadan çekiştiren, yüze karşı ayıplayan her kişinin vay hâline!” (Hümeze, 1)",
    "Ebû Leheb’in karısı hakkında “Odun hamalı” buyrulmuştur (Tebbet, 4). Denildi ki o, söz taşıyan bir koğucu idi. Nûh ve Lût aleyhimesselâmın hanımları hakkında da “Onlar ikisine hıyanet ettiler” buyrulmuştur (Tahrîm, 10). Denildi ki Lût’un hanımı misafirleri haber verirdi, Nûh’un hanımı da onun deli olduğunu söylerdi.",
    "Huzeyfe’ye, bir adamın Hz. Osman’a söz taşıdığı söylendi. Huzeyfe şöyle dedi: “Resûlullah’ın şöyle buyurduğunu işittim:",
    "لَا يَدْخُلُ الْجَنَّةَ قَتَّاتٌ ((“Söz taşıyan cennete giremez.” Buhârî, Müslim))",
    "İbn Abbâs şöyle anlatır: Peygamber Efendimiz iki kabrin yanından geçti ve şöyle buyurdu: “Bu ikisi azap görüyor; ama büyük bir şeyden dolayı azap görmüyorlar. Evet, aslında büyüktür. Biri söz taşırdı, öbürü de idrarından sakınmazdı.” Sonra yaş bir hurma dalı istedi, onu ikiye bölüp her kabre birini dikti ve “Bunlar kurumadıkça belki azapları hafifler” buyurdu. (Buhârî, Müslim)",
    "Peygamber Efendimiz şöyle de buyurmuştur: “Kıyamet günü Allah katında insanların en kötüsü, insanların şerrinden korunmak için kendisini terk ettiği kimsedir.” (Buhârî, Müslim)"
  ], "aciklama": [
    "Kalem sûresindeki âyetler Kur’ân’ın en sert ifadelerinden biridir ve söz taşıyanı anlatır. “Hammâz” arkadan kusur arayan, “meşşâün bi-nemîm” de durmadan söz taşıyan demektir. Yani bu, bir defalık bir hata değil, bir hayat tarzıdır.",
    "Hadisteki “kattât” kelimesi çok ince bir anlam taşır: Gizlice dinleyip, sonra o sözü taşıyan kişi. Cennete girememek, bu günahın ne kadar ağır olduğunu gösteriyor.",
    "İki kabir hadisi ise korkutucu ve aynı zamanda çok öğretici: Efendimiz “Büyük bir şeyden değil” diyor, sonra düzeltiyor: “Evet, aslında büyüktür.” Yani insanların gözünde küçük olan şey, Allah katında büyüktür. Söz taşımak da insanlara küçük gelir: “Ben sadece söyleneni söyledim” deriz.",
    "Son hadis ise söz taşıyanın dünyadaki hâlini anlatıyor: İnsanlar onun yanında konuşmaktan korkar, ondan uzak durur. Herkes bilir ki ona söylenen her söz bir yere taşınacak."
  ], "ornek": [
    "Bir iş yerinde biri, her duyduğunu patrona taşıyor. Bir süre sonra herkes onun yanında susmaya başlıyor. Öğle yemeklerine çağrılmıyor, sohbetlere alınmıyor. Hadisin “insanların şerrinden korunmak için terk ettiği kimse” dediği budur.",
    "Bir gelin, kaynanasının bir sözünü kocasına taşıyor; koca annesine kırılıyor. Kaynana da bunu öğrenip geline kırılıyor. Bir aile, tek bir taşınan cümleyle bölünüyor."
  ]},
  {"baslik": "Nemîme nedir?", "sayfa": 154, "metin": [
    "Nemîme kelimesi çoğunlukla, birinin sözünü hakkında konuşulan kişiye taşıyan için kullanılır: “Falan senin hakkında şöyle şöyle konuşuyordu” demek gibi. Ama nemîme bununla sınırlı değildir.",
    "Onun tarifi şudur: Açılması istenmeyen bir şeyi açmak. Bunu, hakkında söz edilen kişi istemeyebilir, sözün taşındığı kişi istemeyebilir ya da üçüncü bir kişi istemeyebilir. Bu açma söz ile, yazı ile, işaret ile ya da ima ile olabilir. Taşınan şey bir fiil ya da söz olabilir; bir ayıp olabilir ya da olmayabilir. Nemîmenin hakikati, sırrı ifşa etmek ve açılması istenmeyen bir şeyin örtüsünü kaldırmaktır.",
    "Hatta insanın, insanların hâllerinden gördüğü hoşlanılmayacak her şey hakkında susması gerekir; ancak anlatmasında bir Müslümana fayda ya da bir günahı önlemek varsa başka. Mesela birinin başkasının malını aldığını görürse, mal sahibinin hakkını korumak için şahitlik etmelidir. Ama birinin kendi malını sakladığını görüp bunu anlatırsa, bu nemîme ve sırrı ifşa etmektir."
  ], "aciklama": [
    "Gazâlî nemîmeyi çok geniş tarif ediyor: Sadece “O senin hakkında şunu dedi” demek değil, açılması istenmeyen her şeyi açmak. Komşunun evine kimin girip çıktığını, birinin ne kadar kazandığını, bir ailenin kendi içindeki bir meselesini başkasına anlatmak da nemîmedir.",
    "Ölçü yine fayda: Bir zulmü önlemek ya da bir hakkı korumak için konuşmak vazifedir. Ama hiçbir faydası olmadan, sadece anlatmış olmak için konuşmak nemîmedir.",
    "Bu tarife göre bugün sosyal medyada başkalarının hayatlarını anlatan, ekran görüntüsü paylaşan, “Bakın ne yazmış” diye birinin özel mesajını gösteren herkes nemîmenin içindedir."
  ], "ornek": [
    "Komşumuzun kızı nişanını bozmuş. Ailesi bunu kimseye söylemek istemiyor. Biz de bir başka komşuya “Duydun mu, falanın kızının nişanı bozulmuş” diyoruz. Ne bir zulmü önlüyoruz ne bir hakkı koruyoruz; sadece bir örtüyü kaldırıyoruz.",
    "Bir arkadaşımız bize “Aramızda kalsın, bu ay maaşımı alamadım” diyor. Biz de başka bir arkadaşa “Onun maddi durumu kötüymüş” diyoruz. Belki iyi niyetle. Ama Gazâlî’nin tarifine göre bu da nemîmedir."
  ]},
  {"baslik": "Sana söz taşınınca: Altı vazife", "sayfa": 155, "metin": [
    "Kendisine söz taşınan ve “Falan senin hakkında şöyle dedi, sana şöyle yaptı, senin işini bozmaya çalışıyor, düşmanınla birlik oluyor” denilen her kişinin altı vazifesi vardır.",
    "Birincisi, onu tasdik etmemektir. Çünkü söz taşıyan fâsıktır ve şahitliği reddedilir. Allah Teâlâ buyurur: “Ey iman edenler! Bir fâsık size bir haber getirirse, bilmeden bir topluluğa kötülük edip sonra yaptığınıza pişman olmamak için onu iyice araştırın.” (Hucurât, 6)",
    "İkincisi, onu bundan sakındırmak, ona nasihat etmek ve yaptığını çirkin göstermektir. Üçüncüsü, onu Allah için sevmemektir; çünkü o, Allah katında sevimsizdir. Dördüncüsü, orada olmayan kardeşin hakkında kötü zanda bulunmamaktır. Allah Teâlâ buyurur: “Zannın çoğundan kaçının.” (Hucurât, 12) Beşincisi, sana anlatılanın seni araştırmaya ve gerçeği öğrenmek için tecessüse sevk etmemesidir. Allah Teâlâ buyurur: “Ayıp araştırmayın.” (Hucurât, 12)",
    "Altıncısı, söz taşıyana yasakladığın şeye kendin razı olmamaktır: Onun söz taşımasını başkasına anlatıp “Falan bana şöyle şöyle söyledi” dememektir. Yoksa sen de söz taşıyan ve gıybet eden olursun.",
    "Ömer b. Abdülazîz’in yanına bir adam girip ona başka bir adam hakkında bir şey söyledi. Ömer ona şöyle dedi: “İstersen işine bakarız. Yalancıysan sen şu âyetin ehlisin: ‘Bir fâsık size bir haber getirirse onu araştırın.’ Doğru söylüyorsan sen şu âyetin ehlisin: ‘Söz taşıyıp duran…’ İstersen seni affederiz.” Adam, “Affet ey müminlerin emîri, bir daha yapmam” dedi."
  ], "aciklama": [
    "Bu altı vazife, kendimizi korumak için harika bir rehber. Biri bize “Bak, falan senin hakkında şöyle dedi” dediğinde içimizde bir ateş yanar. Gazâlî’nin ilk vazifesi o ateşi söndürüyor: İnanma. Çünkü bunu sana taşıyan kişi, zaten fâsıklık yapıyor.",
    "Ömer b. Abdülazîz’in cevabı ise bir dâhinin cevabı: İki âyet, iki ihtimal. Yalan söylüyorsan fâsıksın; doğru söylüyorsan söz taşıyıcısın. İkisinde de suçlusun. Bu cevap karşısında söz taşıyanın söyleyecek bir şeyi kalmıyor.",
    "Altıncı vazife ise en zor olanı: Söz taşıyanı başkasına anlatmamak. Çünkü kızgınlıkla “Falan bana şunu getirdi, bak ne kadar kötü biri” dediğimizde biz de aynı şeyi yapmış oluruz.",
    "Hasan-ı Basrî şöyle demiştir: “Sana söz taşıyan, senden de söz taşır.” Bu söz, söz taşıyana neden güvenilmeyeceğini en kısa şekilde anlatıyor."
  ], "ornek": [
    "Bir akraba arayıp “Kayınbiraderin senin için düğünde çok kötü şeyler söyledi” diyor. İlk vazife: İnanmamak. İkinci vazife: “Bunları bana anlatman doğru değil” demek. Dördüncü vazife: Kayınbirader hakkında kötü zanda bulunmamak. Beşinci vazife: Gidip araştırmamak. Altıncı vazife: Bunu eşine anlatıp yeni bir yangın başlatmamak.",
    "Bir hikmet ehline bir dostu gelip başka bir dostu hakkında söz taşıdı. Hikmet ehli şöyle dedi: “Ziyaretini geciktirdin ve gelince üç cinayet işledin: Bana kardeşimi sevimsiz gösterdin, boş olan kalbimi meşgul ettin ve güvenilir olan kendini itham altına soktun.”"
  ]},
  {"baslik": "Bir köle, iki kabile", "sayfa": 156, "metin": [
    "Hz. Ali’ye bir adam başka bir adamı şikâyet etmek için geldi. Hz. Ali ona şöyle dedi: “Ey adam! Söylediğini araştıracağız. Doğru söylüyorsan sana öfkeleniriz; yalan söylüyorsan seni cezalandırırız. İstersen seni bırakalım.” Adam, “Beni bırak ey müminlerin emîri” dedi.",
    "Mus‘ab b. Zübeyr şöyle demiştir: “Biz, söz taşımayı kabul etmenin söz taşımaktan daha kötü olduğunu düşünüyoruz. Çünkü söz taşımak bir göstermedir; kabul etmek ise onaylamaktır.”",
    "Hammâd b. Seleme şöyle anlatır: Bir adam bir köle sattı ve alıcıya, “Bunda söz taşımaktan başka bir ayıp yok” dedi. Alıcı “Razıyım” deyip aldı. Köle birkaç gün kaldı, sonra efendisinin karısına şöyle dedi: “Efendim seni sevmiyor, başka bir kadın almak istiyor. Bir ustura al, o uyurken ensesinden birkaç tel saç kes ki onunla sana bir muska yapayım, seni sevsin.” Sonra kocaya da şöyle dedi: “Karın bir başkasını sevmiş, seni öldürmek istiyor. Uyuyormuş gibi yap da gör.” Adam uyuyormuş gibi yaptı. Kadın usturayla geldi. Adam onun kendisini öldüreceğini sanıp kalktı ve onu öldürdü. Kadının ailesi gelip kocayı öldürdü. Sonra iki kabile arasında savaş çıktı. Allah’tan güzel muvaffakiyet dileriz."
  ], "aciklama": [
    "Mus‘ab’ın sözü çok derin: Söz taşımayı kabul etmek, söz taşımaktan daha kötüdür. Çünkü söz taşıyan bir şey gösterir; ama onu kabul eden, o sözü bir gerçeğe dönüştürür. Söz taşıyanlar, dinleyenler olduğu için var olur. Dinleyen olmasa, söz taşıyan kalmaz.",
    "Kölenin hikâyesi bir masal gibi görünebilir; ama aslında her gün yaşanan bir şeyin büyütülmüş bir resmidir. Bir söz bir evliliği bitirir, bir aileyi küstürür, iki akrabayı yıllarca konuşturmaz. Bazen de gerçekten kan döker.",
    "Gazâlî’nin dediği gibi, söz taşıyanın kötülüğü çok büyüktür; ondan sakınmak gerekir. Ve sakınmanın en iyi yolu, ona kulak vermemektir."
  ], "ornek": [
    "Bir ailede iki kardeşin eşleri arasında biri söz taşıyor: Birine “Eltin senin hakkında şunu dedi”, öbürüne “O da senin için bunu söyledi.” Bir yıl sonra iki kardeş birbirine selam vermiyor. Kimse o söz taşıyan kişinin sözlerini sorgulamadı.",
    "Bir sosyal medya grubunda biri, iki grup arasında mesaj taşıyor; birinin yazdığını öbürüne atıyor. Kısa sürede iki taraf birbirine düşman oluyor. Hammâd’ın kölesi, bugün belki bir ekran görüntüsü atan bir parmak oluyor."
  ]},
  {"baslik": "On yedinci âfet: İki dillilik", "sayfa": 157, "metin": [
    "On yedinci âfet, iki dilli kişinin sözüdür: İki düşmanın arasında gidip gelen ve her birine onun hoşuna gidecek şekilde konuşan kişi. İki düşmanı gören biri bundan nadiren kurtulur. Bu, nifakın ta kendisidir.",
    "Ammâr b. Yâsir’in rivayetine göre Peygamber Efendimiz şöyle buyurmuştur: “Dünyada iki yüzlü olanın, kıyamet günü ateşten iki dili olur.” (Ebû Dâvûd)",
    "Ebû Hureyre’nin rivayetine göre de şöyle buyurmuştur: “İnsanların en kötüsünü, iki yüzlü olanı bulursunuz: Şunlara bir yüzle, bunlara başka bir yüzle gelir.” (Buhârî, Müslim)",
    "İbn Mes‘ûd şöyle demiştir: “Sizden biri imma‘a olmasın.” “İmma‘a nedir?” dediler. “Her rüzgârla birlikte esen kişidir” dedi.",
    "Peki insan ne zaman iki dilli olur? Bir kişi iki düşmanın yanına girip ikisiyle de iyi geçinirse ve bunda samimi olursa, münafık ya da iki dilli olmaz. Çünkü insan iki düşmanla da dost olabilir; ama bu zayıf bir dostluktur. Eğer birinin sözünü öbürüne taşırsa, iki dilli olur; bu nemîmeden de kötüdür. Söz taşımasa da her birine öbürüne olan düşmanlığını güzel gösterse, ya da her birine yardım edeceğini vaat etse, ya da birini huzurunda övüp çıkınca kötülese, yine iki dillidir. Gereken şey, ya susmak ya da iki düşmandan haklı olanı huzurunda da gıyabında da, düşmanının yanında da övmektir.",
    "İbn Ömer’e, “Biz emîrlerimizin yanına girip bir şey söylüyoruz, çıkınca başka bir şey söylüyoruz” dendi. İbn Ömer şöyle dedi: “Biz Resûlullah’ın zamanında bunu nifak sayardık.” (Buhârî)"
  ], "aciklama": [
    "İki dillilik, nemîmenin daha kötü bir şeklidir. Nemîme yapan bir taraftan öbürüne söz taşır; iki dilli kişi ise iki taraftan da taşır. Ateşten iki dil, iki tarafa da ayrı konuşan bir dilin cezasıdır.",
    "Gazâlî çok adil bir ayrım yapıyor: İki küs insanla da iyi geçinmek iki dillilik değildir. Mesela iki kardeş küsse, ikisini de ziyaret etmek, ikisine de selam vermek güzeldir. İki dillilik, birinin yanında öbürünü kötüleyip, öbürünün yanında da bunu kötülemektir.",
    "İbn Mes‘ûd’un “imma‘a” tarifi çok canlı: Her rüzgârla esen, her mecliste o meclisin havasına göre konuşan kişi. Bugün buna “her ortama uyan” deriz ve bazen bir meziyet sanırız. Ama ölçü şudur: Hakikati her ortamda aynı söylüyor muyum?",
    "İbn Ömer’in cevabı ise çok sarsıcı: Yöneticinin yanında bir şey söyleyip arkasından başka şey söylemek, sahabe zamanında nifak sayılırdı. Gazâlî bir istisna da veriyor: Şerrinden korkulan birine karşı yüze gülmek caizdir; ama onu övmek, ancak yalanın caiz olduğu bir zaruret hâlinde olur."
  ], "ornek": [
    "İki komşu küs. Biri bize öbürünü şikâyet edince “Haklısın, o zaten öyle biri” diyoruz. Öbürü şikâyet edince de “Haklısın, ben de ona hep şaşırırım” diyoruz. İkisi de bizi kendi tarafında sanıyor. Hadisteki “iki yüz” işte bu.",
    "İş yerinde yöneticinin yanında onun bir kararını övüyoruz, çıkınca arkadaşlarla “Saçma bir karar” diyoruz. İbn Ömer’e göre bu, sahabenin nifak saydığı şeydir. Belki susmak ya da kararı huzurunda yumuşakça eleştirmek daha doğru olurdu."
  ]}
 ],
 "sorular": [
  "Biri sana en son ne zaman söz taşıdı? Gazâlî’nin altı vazifesinden hangilerini yaptın?",
  "Mus‘ab b. Zübeyr diyor ki: “Söz taşımayı kabul etmek, söz taşımaktan kötüdür.” Sen bir söz taşıyıcıya nasıl kapını kapatabilirsin?",
  "Farklı ortamlarda farklı konuştuğun bir konu var mı? İbn Mes‘ûd’un “imma‘a” tarifine bak: Her rüzgârla esiyor musun?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Kalem, 11-13; Hümeze, 1; Tebbet, 4; Tahrîm, 10; Hucurât, 6 ve 12.',
  'Hadisler: “Söz taşıyan cennete giremez”: Buhârî, Edeb; Müslim, Îmân. İki kabir hadisi: Buhârî, Vudû ve Cenâiz; Müslim, Tahâret. “İnsanların şerrinden korunmak için terk ettiği kimse”: Buhârî, Edeb; Müslim, Birr. “Dünyada iki yüzlü olanın ateşten iki dili olur”: Ebû Dâvûd, Edeb. “İnsanların en kötüsü iki yüzlü olandır”: Buhârî, Edeb; Müslim, Birr. İbn Ömer’in sözü: Buhârî, Ahkâm.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Allah’ın en sevdikleriniz… en sevmedikleriniz söz taşıyanlardır” rivayeti; “Bir Müslümanı lekelemek için bir söz yayan…” rivayetleri; cennetin konuşması; “İnsanları birbirine şikâyet eden…” rivayeti; “Mal ve makam sevgisi kalpte nifak bitirir”; Allah’ın en sevmediği yaratıklar rivayeti) metne alınmadı. Abdullah b. Mübârek’in “zenîm” kelimesi hakkındaki yorumu ve Süleymân b. Abdülmelik’in hikâyesi kısaltıldı.'
 ]
}

# ------------------------------------------------------------------
D13 = {
 "id": "dilin-afetleri-13",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 13: Övgü, Sözdeki İncelikler ve Son Söz",
 "ozet": "Serinin son dersi: Övmenin altı âfeti, “Kardeşinin boynunu kırdın”, övülene düşen vazife ve Hz. Ali’nin duası; “Allah ve sen dilersen” demenin inceliği; avamın derin meselelere dalması. Ve bütün âfetlerin özeti: “Susan kurtuldu.”",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "مَنْ صَمَتَ نَجَا": "Men samete necâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Dilin âfetleri serisinin son dersine geldik. Bu derste Gazâlî’nin son üç âfetini okuyacağız.",
    "On sekizinci âfet övgüdür. İlk bakışta güzel bir şey gibi görünür; ama Gazâlî onun hem öven hem de övülen için altı tehlikesini sayıyor. On dokuzuncu âfet, özellikle Allah’la ilgili sözlerde ince hatalara dikkat etmemektir. Yirminci âfet de avamın, ilmini aşan derin itikadî meselelere dalmasıdır.",
    "Ve en sonda Gazâlî bütün kitabı tek bir hadisle özetliyor. Biz de seriyi bir dua ile bitireceğiz."
  ]},
  {"baslik": "On sekizinci âfet: Övgü", "sayfa": 158, "metin": [
    "Övgü bazı yerlerde yasaklanmıştır. Övgüde altı âfet vardır; dördü övende, ikisi övülendedir.",
    "Övendeki birinci âfet, aşırıya kaçıp yalana düşmesidir. Hâlid b. Ma‘dân şöyle demiştir: “Bir yöneticiyi ya da herhangi birini, insanların önünde onda olmayan bir şeyle öven kimseyi, Allah kıyamet günü diline dolanarak sendeleyen biri olarak diriltir.” İkincisi, övgüye riyanın karışmasıdır: Sevgisini gösteriyor, ama içinde o sevgi yok ya da söylediklerinin hepsine inanmıyor. Böylece riyakâr ve münafık olur.",
    "Üçüncüsü, kesin olarak bilemeyeceği şeyleri söylemesidir. Bir adam, Peygamber Efendimiz’in yanında bir başkasını övdü. Efendimiz şöyle buyurdu: “Yazık sana! Arkadaşının boynunu kırdın.” Bunu birkaç kere söyledi. Sonra şöyle buyurdu: “Sizden biri mutlaka kardeşini övecekse şöyle desin: ‘Falanı böyle zannediyorum; onun hesabını Allah görür. Allah’a karşı kimseyi temize çıkarmam.’ Eğer onun gerçekten öyle olduğunu biliyorsa.” (Buhârî, Müslim)",
    "Bu âfet, “Takvalıdır, veradır, zâhittir, hayırlıdır” gibi genel sıfatlarla övmekte olur. Ama “Onu gece namaz kılarken, sadaka verirken gördüm” demek, kesin bilinen şeylerdir. Hz. Ömer, birini öven bir adama sordu: “Onunla yolculuk yaptın mı?” “Hayır.” “Onunla alışveriş yaptın mı?” “Hayır.” “Sabah akşam komşusu musun?” “Hayır.” Hz. Ömer şöyle dedi: “Kendisinden başka ilah olmayan Allah’a yemin ederim ki onu tanımıyorsun.”",
    "Dördüncüsü, övülen kişinin zalim ya da fâsık olup övgüyle sevinmesidir; bu caiz değildir. Hasan-ı Basrî şöyle demiştir: “Bir zalime uzun ömür dileyen, Allah’ın yeryüzünde isyan edilmesini istemiş olur.”"
  ], "aciklama": [
    "“Arkadaşının boynunu kırdın” hadisi övgünün tehlikesini çok çarpıcı bir şekilde anlatıyor. Bir insanı yüzüne karşı aşırı övmek, onu kibre ve gevşekliğe itmektir. Bu, ona manevî olarak zarar vermektir.",
    "Ama hadis övgüyü tamamen yasaklamıyor; bir ölçü veriyor: “Böyle zannediyorum, hesabını Allah görür.” Yani kesin hüküm vermeden, bildiğin kadarını söyle. Bu cümle, bugün bir tavsiye mektubunda, bir cenaze konuşmasında, bir düğün konuşmasında kullanılabilecek harika bir ölçüdür.",
    "Hz. Ömer’in üç sorusu ise insanı tanımanın en güzel testi: Onunla yolculuk ettin mi? Alışveriş yaptın mı? Komşusu oldun mu? İnsan bu üç yerde gerçek yüzünü gösterir. Camide birini görüp “Çok iyi biri” demek yetmez.",
    "Kur’ân da bu edebi öğretir: “Kendinizi temize çıkarmayın. O, kimin takvalı olduğunu en iyi bilendir.” (Necm, 32)"
  ], "ornek": [
    "Sosyal medyada birinin altına “Hocam, siz bu asrın en büyük âlimisiniz!” diye yorum yazılıyor. Belki iyi niyetle. Ama hadisin dediği gibi, bu belki o hocanın boynunu kırıyor. “Allah ilminizi artırsın, istifade ediyoruz” demek hem doğru hem daha güzeldir.",
    "Bir aile kızlarını isteyen genç hakkında bir tanıdığa soruyor. Tanıdık, “Çok iyi bir çocuk” diyor. Hz. Ömer’in sorularını soralım: Onunla hiç yolculuk yaptın mı? Hiç alışveriş yaptın mı? Komşusu oldun mu? Bilmeden verilen bir övgü, bir ömrü etkileyebilir."
  ]},
  {"baslik": "Övülenin tehlikesi", "sayfa": 159, "metin": [
    "Övülen kişiye ise iki yönden zarar verir. Birincisi, onda kibir ve kendini beğenme meydana getirir; bunlar ikisi de helâk edicidir.",
    "Hasan-ı Basrî şöyle anlatır: Hz. Ömer elinde değneğiyle oturuyordu, etrafında insanlar vardı. Cârûd b. Münzir geldi. Bir adam, “Bu, Rebîa’nın efendisidir” dedi. Hz. Ömer de etrafındakiler de bunu duydu, Cârûd da duydu. Cârûd yaklaşınca Hz. Ömer ona değnekle hafifçe vurdu. Cârûd, “Ne oluyor ey müminlerin emîri?” dedi. Hz. Ömer, “Onu duymadın mı?” dedi. “Duydum, ne olmuş?” dedi. Hz. Ömer şöyle dedi: “Kalbine ondan bir şey karışmasından korktum; seni biraz eğmek istedim.”",
    "İkincisi, kişi hayırla övülünce sevinir, gevşer ve kendinden razı olur. Kendini beğenenin çabası azalır. Amel için ancak kendini kusurlu gören çalışır. Diller onu övmeye başlayınca, artık hedefe ulaştığını zanneder.",
    "Ebû Mûsâ’nın rivayetine göre Peygamber Efendimiz, birinin bir başkasını aşırı övdüğünü duyunca şöyle buyurmuştur: “Onu helâk ettiniz” ya da “Adamın belini kırdınız.” (Buhârî, Müslim) Mikdâd şöyle anlatır: “Resûlullah bize, övücülerle karşılaştığımızda yüzlerine toprak serpmemizi emretti.” (Müslim)",
    "Ama Peygamber Efendimiz, sahabesini de övmüştür. Hz. Ömer için şöyle buyurmuştur: “Benden sonra bir peygamber olsaydı, Ömer olurdu.” (Tirmizî) Bundan daha büyük bir övgü olabilir mi? Ama o bunu doğrulukla ve basiretle söylüyordu. Sahabe de bunun kendilerinde kibir, kendini beğenme ve gevşeklik doğurmasından daha yüce bir derecedeydi."
  ], "aciklama": [
    "Hz. Ömer’in Cârûd’a vurması bize sert görünebilir; ama bir terbiye inceliği var: Bir övgü kalbe girmeden önce onu kırmak. Bir arkadaşın övülünce onu biraz şakayla yere indirmek, ona iyiliktir.",
    "Övgünün en büyük tehlikesi gevşekliktir. “Sen zaten çok iyisin” denen bir öğrenci çalışmayı bırakır. “Sen zaten çok dindar birisin” denen bir insan ibadetini artırmayı düşünmez. Gazâlî’nin dediği gibi: Amel için ancak kendini kusurlu gören çalışır.",
    "Peki Efendimiz’in övmesi nasıl oluyor? Gazâlî’nin cevabı çok güzel: Övgünün kötülüğü onun doğurduğu sonuçtandır. Efendimiz doğruyu söylüyordu ve övdüğü kişiler övgünün zarar veremeyeceği bir seviyedeydi. Ölçü buradan çıkıyor: Övgü doğruysa ve karşıdakine zarar vermeyecekse, güzeldir.",
    "Hatta bir cenazenin arkasından hayırla anmak sünnettir. Bir cenaze geçerken sahabe onu övdü; Efendimiz “Vacip oldu” buyurdu. Ne vacip oldu diye sorulunca, “Hayırla övdüğünüze cennet vacip oldu. Siz yeryüzünde Allah’ın şahitlerisiniz” buyurdu. (Buhârî, Müslim)"
  ], "ornek": [
    "Bir çocuk her yaptığı resim için “Dünyanın en büyük ressamı olacaksın!” diye övülüyor. Bir gün sınıfta daha iyi resim yapan bir arkadaşı görüyor ve bir daha kalem eline almıyor. Aşırı övgü, çocuğu cesaretlendirmez; kırılgan yapar. “Bu resimde renkleri çok güzel seçmişsin” demek ise hem doğru hem teşvik edicidir.",
    "Bir sohbet hocası her hafta “Hocam, sizin gibisi yok” sözlerini duyuyor. Bir gün kendini gerçekten öyle sanmaya başlıyor. Hz. Ömer’in değneği, onu belki de bir dostun şakası olarak bulabilir: “Hocam, siz de bizim gibi bir kulsunuz.”"
  ]},
  {"baslik": "Övülene düşen vazife", "sayfa": 160, "metin": [
    "Övülen kişiye düşen, kibir, kendini beğenme ve gevşeklik âfetinden çok sakınmaktır. Bundan ancak kendini tanıyarak, ölümün akıbetinin tehlikesini, riyanın inceliklerini ve amellerin âfetlerini düşünerek kurtulur. Çünkü o, kendinde, övenin bilmediği şeyleri bilir. Bütün sırları ve kalbinden geçenler övene açılsaydı, o kişi övmekten vazgeçerdi.",
    "Süfyân b. Uyeyne şöyle demiştir: “Kendini tanıyana övgü zarar vermez.” Salihlerden biri övülünce şöyle dedi: “Allah’ım! Bunlar beni tanımıyor; sen ise beni tanıyorsun.”",
    "Hz. Ali övüldüğünde şöyle dua ederdi: “Allah’ım! Bilmediklerini bana bağışla. Söyledikleri yüzünden beni sorumlu tutma. Beni zannettiklerinden daha hayırlı kıl.”",
    "Bir adam Hz. Ömer’i övdü. Hz. Ömer, “Beni de helâk ediyorsun, kendini de mi?” dedi. Bir adam da Hz. Ali’yi yüzüne karşı övdü; hâlbuki Ali, onun arkasından kendisini kötülediğini duymuştu. Hz. Ali şöyle dedi: “Ben söylediğinden aşağıyım; ama içindekinden yukarıyım.”"
  ], "aciklama": [
    "Bu bölümün en güzel cümlesi: “Bütün sırları övene açılsaydı, o kişi övmekten vazgeçerdi.” Biz kendimizi biliyoruz. İnsanların bizi övdüğü yerde, kendi kalbimizdeki kusurları hatırlamak, övgünün zehrini nötralize eder.",
    "Hz. Ali’nin duası, övülen herkesin ezberlemesi gereken bir dua: “Allah’ım, bilmediklerini bana bağışla; söyledikleri yüzünden beni sorumlu tutma; beni zannettiklerinden daha hayırlı kıl.” Üç cümlede bütün bir edep.",
    "Hz. Ali’nin son cevabı ise hem nükteli hem derin: Biri yüzüne övüyor, arkasından kötülüyor. Ali ona şöyle diyor: Söylediğin kadar iyi değilim; ama içinde düşündüğün kadar kötü de değilim. İki yüzlü bir övgüye, iki yönlü bir cevap."
  ], "ornek": [
    "Bir doğum günü kutlamasında, bir emeklilik töreninde, bir mezuniyette… İnsanlar bizi övüyor. O an içimizden Hz. Ali’nin duasını okumak: “Allah’ım, beni zannettiklerinden daha hayırlı kıl.” Böylece övgü bir kibre değil, bir duaya dönüşür.",
    "Bir hocamız sohbet bitince öğrencilerinden övgü duyuyor ve gülümseyerek şöyle diyor: “Beni övmeyin; beni sizin hüsnüzannınız ayakta tutuyor. Bana dua edin.” Süfyân’ın dediği gibi: Kendini tanıyana övgü zarar vermez."
  ]},
  {"baslik": "On dokuzuncu âfet: Sözdeki ince hatalar", "sayfa": 160, "metin": [
    "On dokuzuncu âfet, sözün içindeki ince hatalardan gaflettir; özellikle Allah ve sıfatlarıyla ilgili ve dinin işlerine bağlı sözlerde. Dinin işlerinde sözü düzgün kurmaya ancak fasih âlimler güç yetirir. İlmi ya da sözü kısa olanın sözü hatadan boş kalmaz; ama cahilliği yüzünden Allah onu affeder.",
    "Bunun örneği, Huzeyfe’nin rivayet ettiği hadistir: Peygamber Efendimiz şöyle buyurmuştur: “Sizden biri ‘Allah ve sen dilersen’ demesin; ‘Allah dilerse, sonra da sen dilersen’ desin.” (Ebû Dâvûd) Çünkü “ve” ile bağlamakta bir ortaklık ve eşitlik vardır; bu da saygıya aykırıdır. İbn Abbâs şöyle anlatır: Bir adam Efendimiz’e bir iş hakkında konuşurken “Allah ve sen dilersen” dedi. Efendimiz şöyle buyurdu: “Beni Allah’a denk mi tuttun? Hayır; yalnız Allah dilerse.” (Ahmed b. Hanbel)",
    "Bir adam Efendimiz’in yanında hutbe okurken şöyle dedi: “Allah’a ve Resûlüne itaat eden doğru yolu bulmuştur; ikisine isyan eden ise sapmıştır.” Efendimiz, “Ne kötü hatipsin! ‘Allah’a ve Resûlüne isyan eden’ de” buyurdu. (Müslim)",
    "İbrâhim en-Nehaî, birinin “Allah’a ve sana sığınırım” demesini hoş görmez, “Allah’a, sonra sana sığınırım” denmesini, “Allah olmasaydı ve falan olmasaydı” yerine “Allah olmasaydı, sonra falan olmasaydı” denmesini isterdi. İbn Abbâs da şöyle demiştir: “Sizden biri öyle şirk koşar ki köpeğine bile şirk koşar: ‘O olmasaydı bu gece hırsız girerdi’ der.”",
    "Hz. Ömer’in rivayetine göre Peygamber Efendimiz şöyle buyurmuştur: “Allah, babalarınız adına yemin etmenizi yasaklıyor.” Hz. Ömer şöyle der: “Vallahi bunu işittiğimden beri bir daha babam adına yemin etmedim.” (Buhârî, Müslim) Yine Efendimiz şöyle buyurmuştur: “Biriniz ‘kulum’, ‘câriyem’ demesin. Hepiniz Allah’ın kullarısınız. ‘Uşağım’, ‘hizmetçim’ desin.” (Buhârî, Müslim) “Münafığa ‘efendimiz’ demeyin. O sizin efendiniz olursa, Rabbinizi öfkelendirmiş olursunuz.” (Ebû Dâvûd)"
  ], "aciklama": [
    "Bu âfet bize sözün inceliğini öğretiyor. “Allah ve sen dilersen” ile “Allah dilerse, sonra sen dilersen” arasındaki fark tek bir kelimedir. Ama bu kelime, Allah’ın iradesini bir insanın iradesiyle eşit tutmak ile ona tabi tutmak arasındaki farktır.",
    "Bugün dilimizde de buna benzer sözler var: “Allah ve doktorlar sayesinde iyileştim”, “Önce Allah, sonra sen.” İkincisi doğrudur ve Gazâlî’nin istediği ölçüdür. Halkımız bu inceliği çok güzel korumuştur: “Önce Allah, sonra sen.”",
    "İbn Abbâs’ın köpek örneği çok ince: “Köpek olmasaydı hırsız girerdi.” Bu sözü söyleyen, farkında olmadan korumayı köpeğe veriyor. Doğrusu, “Allah korudu; köpeği de sebep kıldı.” Bu, Şükür Risalesi dersindeki kurye örneğine çok benziyor: Sebepler kuryedir; gönderen Allah’tır.",
    "Hz. Ömer’in tavrı da çok güzel bir örnek: Bir yasağı duyduğu günden itibaren bir daha yapmamak. Biz de bu dersteki incelikleri öğrendikten sonra dilimize dikkat edebiliriz."
  ], "ornek": [
    "Bir hasta taburcu oluyor ve doktoruna “Allah ve siz sayesinde iyileştim” diyor. Gazâlî’nin ölçüsüne göre daha güzeli: “Önce Allah, sonra sizin emeğiniz sayesinde.” Doktoru küçültmüyoruz; ama Allah’ın yerini de doğru koyuyoruz.",
    "Bir genç sinirlenince “Annemin mezarı üzerine yemin ederim ki…” diyor. Hadis açık: Allah’tan başkası adına yemin edilmez. Yemin edeceksek “Vallahi” deriz; ama en iyisi, hiç yemine gerek kalmayacak kadar doğru olmaktır."
  ]},
  {"baslik": "Yirminci âfet: Derin meselelere dalmak", "sayfa": 161, "metin": [
    "Yirminci âfet, avamın Allah’ın sıfatları, kelâmı, harfler ve bunların ezelî mi sonradan mı olduğu hakkında soru sormasıdır. Onların hakkı, Kur’ân’da olanlarla amel etmekle meşgul olmaktır. Ama bu nefse ağır gelir; fazla şeylerle uğraşmak ise kalbe hafif gelir. Avamdan biri ilme dalmaktan sevinir; çünkü şeytan ona “Sen âlimlerden ve fazilet sahiplerindensin” diye hayal ettirir. Bunu ona sevdirmeye devam eder; öyle ki, farkına varmadan küfür olan bir sözü ilim diye konuşur.",
    "Avamın vazifesi, ibadetlerle meşgul olmak, Kur’ân’da gelene iman etmek ve peygamberlerin getirdiğine araştırmadan teslim olmaktır. Bu, hayvanlara bakan seyislerin, kralların sırlarını sormasına benzer.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Ben sizi bıraktığım sürece siz de beni bırakın. Sizden öncekiler, ancak çok soru sormaları ve peygamberlerine muhalefet etmeleri yüzünden helâk oldular. Size bir şeyi yasakladığımda ondan kaçının; bir şey emrettiğimde de gücünüz yettiği kadarını yapın.” (Buhârî, Müslim) Yine dedikoduyu, malı israf etmeyi ve çok soru sormayı yasaklamıştır. (Buhârî, Müslim)",
    "Mûsâ ile Hızır aleyhimesselâmın kıssasında da zamanı gelmeden soru sormanın yasaklanmasına bir işaret vardır. Hızır şöyle demişti: “Eğer bana uyacaksan, ben sana kendisinden söz edinceye kadar bana hiçbir şey sorma.” (Kehf, 70)",
    "Avamın Kur’ân’ın harfleri hakkında konuşup onun hükümlerini bırakması, bir kralın kendisine emirler yazdığı bir mektubu alıp o emirlerden hiçbirini yapmayan, bütün vaktini mektubun kâğıdının eski mi yeni mi olduğunu tartışmakla geçiren adamın hâline benzer. Böyle biri şüphesiz cezayı hak eder."
  ], "aciklama": [
    "Gazâlî’nin bu son âfeti bugün çok farklı bir şekilde karşımızda: İnternette, sosyal medyada derin itikadî meseleler üzerine tartışan, ama namazını, orucunu, ahlâkını ihmal eden insanlar. “Kader nedir, Allah zamanın içinde mi, Kur’ân yaratılmış mı?” diye saatlerce tartışmak; ama sabah namazına kalkmamak.",
    "Kralın mektubu benzetmesi çok güzel: Kur’ân bize bir mektuptur. Onu okuyup içindekini yapmak yerine, kâğıdının kalitesini tartışmak… Gazâlî bunun kişiyi ilimden değil, amelden uzaklaştırdığını söylüyor.",
    "Bu, soru sormayı tamamen yasaklamak değildir. Bilmediğimiz bir ibadetin nasıl yapılacağını sormak, hayatımızla ilgili bir meseleyi öğrenmek vazifedir. Gazâlî’nin uyardığı şey, ilmimizi aşan ve amelimize hiçbir şey katmayan meselelere dalmaktır.",
    "Mûsâ ile Hızır kıssası da güzel bir örnek: Her sorunun bir zamanı vardır. Bazı soruların cevabı, yolu yürüdükçe kendiliğinden gelir."
  ], "ornek": [
    "Bir WhatsApp grubunda kader üzerine bir tartışma başlıyor. Saatlerce yüzlerce mesaj. Gece yarısını geçiyor ve kimse sabah namazı için alarm kurmuyor. Gazâlî’nin kralın mektubu benzetmesi tam bu grup için yazılmış gibi.",
    "Bir genç, internette bir videoda duyduğu derin bir itikadî soruyla kafası karışmış hâlde gelip soruyor. Belki en güzel cevap: “Önce namazına, Kur’ân’ına, anne babanın gönlüne bakalım. O soruların cevabını büyük âlimler vermiş; zamanı gelince birlikte okuruz.”"
  ]},
  {"baslik": "Son söz: Susan kurtuldu", "sayfa": 161, "metin": [
    "Bunlar ve benzerleri söze girer ve sayılmaları mümkün değildir. Dilin âfetlerinden anlattığımız her şeyi düşünen, dilini salıverince selamette kalamayacağını anlar. İşte o zaman Peygamber Efendimiz’in şu sözünün sırrını kavrar:",
    "مَنْ صَمَتَ نَجَا ((“Susan kurtuldu.” Tirmizî))",
    "Çünkü bu âfetlerin hepsi helâk edicidir ve konuşanın yolunun üzerindedir. Susarsa hepsinden kurtulur. Konuşursa kendini tehlikeye atar; ancak fasih bir dil, geniş bir ilim, koruyucu bir takva ve sürekli bir murakabe ona eşlik ederse ve sözünü azaltırsa, belki selamette kalır. Bununla birlikte yine de tehlikeden uzak değildir.",
    "O hâlde, konuşup kazananlardan olmaya gücün yetmiyorsa, susup selamette kalanlardan ol. Çünkü selamet de iki kazançtan biridir."
  ], "aciklama": [
    "Gazâlî Dilin Âfetleri kitabını başladığı yerde bitiriyor. Ders 0’da “Susmanın fazileti” ile başlamıştık; bugün “Susan kurtuldu” ile bitiriyoruz.",
    "Yirmi âfeti hatırlayalım: Boş söz, fazla söz, bâtıla dalmak, münakaşa, husûmet, yapmacık konuşma, kötü söz, lanet, şiir ve şakada ölçüsüzlük, alay, sır ifşası, yalan vaat, yalan, gıybet, koğuculuk, iki dillilik, övgü, sözdeki ince hatalar ve derin meselelere dalmak. Hepsi tek bir uzuvdan çıkıyor: dil.",
    "Ama Gazâlî bize umutsuzluk vermiyor; bir yol gösteriyor: Konuşacaksan, dört şeyle konuş: fasih bir dil, geniş bir ilim, koruyucu bir takva ve sürekli bir murakabe. Ve az konuş. Bunlar yoksa, sus. Çünkü selamet de bir kazançtır.",
    "Son cümle bütün serinin özeti gibi: “Konuşup kazanamıyorsan, susup selamette kal.” Bir sohbette, bir toplantıda, bir aile meclisinde ağzımızı açmadan önce bunu hatırlayalım.",
    "Rabbimiz bu seriyi okuyanların, dinleyenlerin ve anlatanların dillerini yirmi âfetten korusun. Dillerimizi zikrine, kalplerimizi şükrüne, sözlerimizi de hakka ve hayra vesile kılsın. Âmin."
  ], "ornek": [
    "Bir sofrada herkes konuşuyor; biri sessiz oturuyor. Sonunda o tek bir cümle söylüyor ve herkes onu hatırlıyor. Az söz, değerli sözdür.",
    "Bir akşam, yatmadan önce gün içinde söylediğimiz sözleri bir düşünelim: Hangisi bir âfetten kurtuldu, hangisi bir âfete takıldı? Belki o gece bir istiğfar, ertesi gün ise bir dikkat… Dilin âfetlerinden korunmak, bir günde değil, her gün atılan küçük adımlarla olur."
  ]}
 ],
 "sorular": [
  "Birini en son ne zaman aşırı övdün? Efendimiz’in “Böyle zannediyorum, hesabını Allah görür” ölçüsünü nasıl kullanabilirsin?",
  "Övüldüğün bir an için Hz. Ali’nin duasını ezberle: “Allah’ım, bilmediklerini bana bağışla; söyledikleri yüzünden beni sorumlu tutma; beni zannettiklerinden daha hayırlı kıl.”",
  "Dilin yirmi âfetinden sana en çok dokunan hangisiydi? Bu seriden sonra hayatında değiştirmeye karar verdiğin tek bir şey ne?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Necm, 32; Kehf, 70.',
  'Hadisler: “Arkadaşının boynunu kırdın… ‘Böyle zannediyorum’ desin”: Buhârî, Şehâdât; Müslim, Zühd. “Onu helâk ettiniz / Adamın belini kırdınız”: Buhârî, Şehâdât; Müslim, Zühd. Övücülerin yüzüne toprak: Müslim, Zühd. “Benden sonra bir peygamber olsaydı Ömer olurdu”: Tirmizî, Menâkıb. Cenaze ve “Vacip oldu”: Buhârî, Cenâiz; Müslim, Cenâiz. “Allah ve sen dilersen demeyin”: Ebû Dâvûd, Edeb. “Beni Allah’a denk mi tuttun?”: Ahmed b. Hanbel, Müsned. “Ne kötü hatipsin!”: Müslim, Cum‘a. Babalar adına yemin: Buhârî, Eymân; Müslim, Eymân. “Kulum, câriyem demesin”: Buhârî, Itk; Müslim, Elfâz. “Münafığa efendimiz demeyin”: Ebû Dâvûd, Edeb. “Ben sizi bıraktığım sürece…”: Buhârî, İ‘tisâm; Müslim, Hac. Dedikodu, israf ve çok soru: Buhârî, Zekât; Müslim, Akdiye. “Susan kurtuldu”: Tirmizî, Kıyâmet.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Fâsık övülünce Allah gazaplanır”; “Yüzüne övmek boğazından ustura geçirmek gibidir”; “Ebû Bekir’in imanı tartılsa…”; “Ben gönderilmeseydim sen gönderilirdin ey Ömer” lafzı; Mücâhid’in meleklerle ilgili sözü) hadis olarak metne alınmadı ya da sahih lafızlarıyla verildi.'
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
for d in (D9, D10, D11, D12, D13):
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
