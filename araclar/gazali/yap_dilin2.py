# Gazâlî – Dilin Âfetleri 2: Fazla söz ve bâtıla dalmak
# Kullanım: python3 yap_d2.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys
KOD = sys.argv[1]
import os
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

D2 = {
 "id": "dilin-afetleri-2",
 "grup": GRUP,
 "kitap": KITAP,
 "baski": BASKI,
 "baslik": "Dilin Âfetleri 2: Fazla Söz ve Bâtıla Dalmak",
 "ozet": "İkinci ve üçüncü âfet: Bir kelimeyle bitecek işe iki kelime harcamak ve günah meclislerinin hikâyesine dalmak. Sabah yazdırılan amel defteri, malı tutup dili salıvermek ve “Abdest alın!” diyen Ensârî.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "إِنَّ الرَّجُلَ لَيَتَكَلَّمُ بِالْكَلِمَةِ مِنْ رِضْوَانِ اللّٰهِ مَا يَظُنُّ أَنْ تَبْلُغَ مَا بَلَغَتْ": "İnne’r-racule le-yetekellemu bi’l-kelimeti min rıdvânillâhi mâ yezunnu en teblüga mâ belegat."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste dilin birinci âfetini, insanı ilgilendirmeyen sözü (mâlâyânî) okumuştuk. Gazâlî orada “Bu âfette günah yok, ama sermayeyi eritir” demişti.",
    "Bu derste iki âfeti birden okuyacağız; çünkü Gazâlî ikisini de kısa anlatıyor ve ikisi birbirine bağlı. İkinci âfet fuzûlü’l-kelâm, yani lüzumundan fazla söz: İşimizi gören bir cümleyi uzatıp durmak. Üçüncü âfet ise bâtıla dalmak: Günahların, günah meclislerinin hikâyesini keyifle anlatıp dinlemek.",
    "Dikkat edin, merdiven yavaş yavaş iniyor: Birinci âfet sadece kayıptı. İkincisi de çoğu zaman günah değil, kayıptır. Üçüncüsünde ise artık haram başlıyor. Gazâlî’nin uyarısı şu: Boş sözü çok konuşan, farkında olmadan bâtıla da kayar."
  ]},
  {"baslik": "Bir kelime yeterken iki kelime", "sayfa": 113, "metin": [
    "İkinci âfet fazla sözdür. Bu da kötülenmiştir. Hem insanı ilgilendirmeyen şeye dalmayı, hem de ilgilendiren şeyde ihtiyaçtan fazla konuşmayı içine alır.",
    "Çünkü bir işi ilgilendiren kişi, onu kısa bir sözle söyleyebilir; isterse büyütür, uzatır, tekrar tekrar söyler. Maksadı tek bir kelimeyle hâsıl oluyorsa ve o iki kelime söylemişse, ikincisi fazladır; yani ihtiyaçtan artandır. İçinde günah ve zarar olmasa bile bu da kötülenmiştir.",
    "Atâ b. Ebî Rebâh şöyle demiştir: “Sizden öncekiler fazla sözden hoşlanmazlardı. Onlar Allah’ın kitabı, Resûlullah’ın sünneti, iyiliği emretmek, kötülükten sakındırmak ya da geçimin için mutlaka gereken bir ihtiyacını söylemek dışında kalan her sözü fazla sayarlardı.”",
    "“Sağınızda ve solunuzda oturan, şerefli yazıcı koruyucular olduğunu inkâr mı ediyorsunuz? İnsan hiçbir söz söylemez ki yanında hazır bir gözetleyici bulunmasın. (Kâf, 17-18) Biriniz, sabahtan beri yazdırdığı defteri açıldığında, içindekilerin çoğunun ne dinine ne de dünyasına ait olmadığını görünce utanmaz mı?”",
    "Sahabeden biri de şöyle demiştir: “Bir adam bana bir söz söyler; ona cevap vermek bana, susamış birinin soğuk suyu istemesinden daha cazip gelir. Ama fazla söz olur korkusuyla cevabı bırakırım.”"
  ], "aciklama": [
    "Gazâlî fazla sözü çok net tarif ediyor: Maksat bir kelimeyle anlaşılıyorsa ikinci kelime fazladır. Bu, susmak demek değil; sözü ölçülü kullanmak demektir.",
    "Atâ’nın sözündeki beş ölçü çok güzel bir kontrol listesidir: Kur’an, sünnet, iyiliği emretmek, kötülükten sakındırmak ve hayatın zaruri ihtiyaçları. Bunların dışında kalan söz, günah değilse bile fazladır.",
    "Amel defteri benzetmesi de insanın tüylerini diken diken eder: Sabahtan beri iki melek yazıyor. Akşam o defteri açsak, sayfaların çoğunda ne yazıyor olurdu?",
    "Sahabînin sözü de çok samimi: Cevap vermek ona soğuk su kadar cazip geliyor. Yani susmak kolay değil; bir nefis mücadelesidir. Ama o, “Bu fazla mı?” diye düşünüp bırakıyor."
  ], "ornek": [
    "Biri bize yol soruyor: “Eczane nerede?” Cevap tek cümle: “Sağdan ikinci sokak.” Ama biz eczacının kim olduğunu, geçen yıl kapandığını, yerine ne açıldığını, o sokaktaki park sorununu anlatmaya başlıyoruz. Adam teşekkür edip giderken eczaneyi hâlâ bulamamış oluyor.",
    "Bir annenin akşam yemeğinde çocuğuna verdiği nasihati düşünelim: “Odanı topla.” Bu iki kelime yeterdi. Ama sonra “Zaten hiç dinlemiyorsun, abinin odası da böyleydi, ben senin yaşındayken…” diye uzayınca, çocuk ilk iki kelimeyi de unutuyor."
  ]},
  {"baslik": "Malı tutup dili salıvermek", "sayfa": 113, "metin": [
    "Mutarrif şöyle demiştir: “Allah’ın celâli kalplerinizde o kadar büyük olsun ki, birinizin köpeğe ya da eşeğe söylediği ‘Allah kahretsin!’ gibi sözlerin arasında O’nun adını anmayasınız.”",
    "Bil ki fazla sözün sınırı yoktur. Ama önemli olanın sınırı Allah’ın kitabında bellidir. Allah Teâlâ şöyle buyurur: “Onların gizli konuşmalarının çoğunda hayır yoktur; ancak sadakayı, iyiliği ya da insanların arasını düzeltmeyi emredenlerinki başka.” (Nisâ, 114)",
    "Bak, insanlar işi nasıl tersine çevirdiler: Malın fazlasını tuttular, dilin fazlasını salıverdiler.",
    "Mutarrif b. Abdullah babasından şöyle nakleder: Âmiroğulları’ndan bir heyetle Resûlullah’ın huzuruna geldik. Ona “Sen bizim efendimizsin, sen bizim en üstünümüzsün, sen en cömertimizsin…” diye uzun uzun övgüler dizdiler. Bunun üzerine Efendimiz şöyle buyurdu: “Sözünüzü söyleyin, ama şeytan sizi peşinden sürüklemesin.” (Ebû Dâvûd)"
  ], "aciklama": [
    "Gazâlî’nin “Malın fazlasını tuttular, dilin fazlasını salıverdiler” cümlesi bu dersin özüdür. Aslında yapılması gereken tam tersiydi: Malın fazlasını dağıtmak, dilin fazlasını tutmak. Biz cüzdanı sıkı tutup dili bol harcıyoruz.",
    "Nisâ sûresindeki âyet, sözün hayırlı olan üç kapısını gösteriyor: sadaka, iyilik ve insanların arasını düzeltmek. Bu üç kapıdan giren söz, ne kadar uzun olursa olsun fazla değildir.",
    "Âmiroğulları’nın hadisi de çok öğretici: Övgü güzeldir, ama ölçüsü kaçınca şeytanın oyununa döner. Efendimiz onları azarlamıyor; sadece “Sözünüzü söyleyin, şeytan sizi sürüklemesin” diyerek sınırı gösteriyor.",
    "Not: Gazâlî bu bölümde “Dilinin fazlasını tutup malının fazlasını infak edene ne mutlu” sözünü de hadis olarak nakleder. Hâfız Irâkî bu rivayetin senedinin zayıf olduğunu söyler; bu yüzden onu hadis olarak almadık. Ama Gazâlî’nin bu sözden çıkardığı ders, yukarıda okuduğumuz gibi, çok yerindedir. Ayrıca “Dilinin önünde kaç perde var?” rivayeti mürsel olduğu için metne alınmadı."
  ], "ornek": [
    "Bir düğünde mikrofonu eline alan amca: “Bir dakika konuşacağım” diyor, yarım saat konuşuyor. Herkes yemeğin soğuduğunu düşünürken o hâlâ anlatıyor. Söylediği bir dakikalık iyi dilek, uzun sözün altında kayboldu.",
    "Hepimizin telefonunda bir aile grubu vardır. Bir haber gelir, herkes yorum yazar, yorumlara yorum gelir, iki yüz mesaj olur. Asıl söylenmesi gereken belki tek bir “Allah şifa versin” idi."
  ]},
  {"baslik": "Selefin ölçüleri", "sayfa": 114, "metin": [
    "Ömer b. Abdülazîz şöyle demiştir: “Övünme korkusu, beni çok sözden alıkoyuyor.”",
    "Hakîmlerden biri de şöyle demiştir: “Bir mecliste konuşmak hoşuna gidiyorsa sus. Susmak hoşuna gidiyorsa konuş.”",
    "Yezîd b. Ebî Habîb şöyle demiştir: “Konuşmanın dinlemekten daha sevimli gelmesi, âlimin fitnelerindendir. Sözü yapacak birini bulursa ona bıraksın. Çünkü dinlemekte selamet vardır; konuşmada ise süsleme, ekleme ve eksiltme vardır.”",
    "İbn Ömer, “İnsanın temizlemeye en layık olduğu şey dilidir” demiştir. İbrâhim en-Nehaî de şöyle demiştir: “İnsanları iki haslet helâk eder: malın fazlası ve sözün fazlası.”",
    "İşte fazla sözün ve çok konuşmanın kötülüğü budur. Onu doğuran sebep ve ilacı, insanı ilgilendirmeyen söz bahsinde geçen şeylerdir."
  ], "aciklama": [
    "Hakîmin ölçüsü çok derin ve ilk bakışta ters görünüyor: “Konuşmak hoşuna gidiyorsa sus.” Çünkü konuşmaktan zevk alıyorsak, o zevkin içinde nefsin payı vardır: beğenilmek, dinlenmek, öne çıkmak. Susmak hoşumuza gidiyorsa da belki tembellik ya da kibir vardır; o zaman konuşmak bir hizmettir.",
    "Ömer b. Abdülazîz bir halifeydi; konuşsa herkes dinlerdi. Ama o, sözün içine karışacak övünmeden korkuyordu.",
    "Yezîd’in sözü de özellikle anlatmayı sevenlere bir uyarı: Konuşmada “süsleme, ekleme ve eksiltme” vardır. Bir olayı anlatırken farkında olmadan biraz abartırız, biraz kendimizi öne çıkarırız. Dinleyen ise bu tehlikelerden uzaktır.",
    "İbrâhim en-Nehaî’nin sözü dersin başına bağlanıyor: Malın fazlası ve sözün fazlası. Fazla mal infak edilmezse, fazla söz de tutulmazsa ikisi de insanı helâk eder."
  ], "ornek": [
    "Bir sohbet meclisinde herkes konuşurken sessiz oturan yaşlı bir amca vardır. Sonunda bir cümle söyler ve herkes o cümleyi hatırlar. Az konuştuğu için sözünün ağırlığı vardır.",
    "Bir arkadaşımız bir hikâyeyi her anlattığında biraz daha büyütür: İlk sefer “Biraz kızdı” der, beşinci seferde “Bağırdı, kapıyı çarptı” olur. Yezîd b. Ebî Habîb’in “süsleme, ekleme ve eksiltme” dediği şey budur."
  ]},
  {"baslik": "Üçüncü âfet: Bâtıla dalmak", "sayfa": 114, "metin": [
    "Üçüncü âfet bâtıla dalmaktır. Bu, günahlar hakkında konuşmaktır: kadınların hâllerini, içki meclislerini, fâsıkların ((açıkça günah işleyenlerin)) hâllerini, zenginlerin sefahatini, zorbaların zulmünü, onların kötü âdetlerini ve çirkin hâllerini anlatmak gibi. Bunların hepsine dalmak helal değildir; haramdır.",
    "İnsanı ilgilendirmeyen sözü ya da ilgilendirenden fazlasını konuşmak ise evlâ olanı ((daha iyi olanı)) terk etmektir; onda haramlık yoktur. Ama evet, insanı ilgilendirmeyen sözü çok konuşan kimse, bâtıla dalmaktan emin olamaz.",
    "İnsanların çoğu sohbetle eğlenmek için bir araya gelir. Sözleri de genellikle insanların namusuyla eğlenmekten ya da bâtıla dalmaktan öteye geçmez. Bâtılın çeşitleri o kadar çok ve o kadar renklidir ki sayılamaz. Bunun için ondan kurtuluşun tek yolu, dinin ve dünyanın önemli işlerinden insanı ilgilendiren şeylerle yetinmektir."
  ], "aciklama": [
    "Gazâlî burada bir sınır çiziyor: Birinci ve ikinci âfette haram yoktu; sadece kayıp vardı. Üçüncüde artık haram başlıyor. Bâtıla dalmak, günahı konuşmak, günahın hikâyesini keyifle anlatmak, dinlemek ve tekrarlamaktır.",
    "Ama ince bir nokta var: Bir günahın zararını anlatmak, birini uyarmak ya da bir hükmü öğrenmek için ondan bahsetmek bâtıla dalmak değildir. Gazâlî’nin dediği, “dinî bir ihtiyaç olmadan” günahın etrafında dolaşmaktır.",
    "En önemli uyarı da şu: Çok konuşan, bâtıla dalmaktan emin olamaz. Boş sohbetin sonu çoğu zaman ya gıybettir ya da günah hikâyeleri. Bu yüzden asıl çare, sohbetin kapısını baştan doğru açmaktır.",
    "“İnsanların çoğu sohbetle eğlenmek için toplanır” cümlesi bin yıl önce yazıldı; ama sanki bugünü anlatıyor. Bugün buna dizilerin, magazin programlarının ve sosyal medyanın sohbeti de eklendi."
  ], "ornek": [
    "Bir çay ocağında dört kişi oturuyor. Konu, mahalledeki bir gencin dün gece içkili hâlde eve gelmesi. Biri anlatıyor, biri ekliyor, biri gülüyor. O gence bir faydası yok; anlatanlara da bir faydası yok. Gazâlî’nin “bâtıla dalmak” dediği tam olarak bu sofradır.",
    "Akşam haberlerinden sonra magazin programı başlıyor: Ünlülerin boşanmaları, kavgaları, ihanetleri… Sonra ertesi gün işyerinde bunlar konuşuluyor. Ne dinimize ne dünyamıza dair bir şey var; ama saatlerce konuşuluyor."
  ]},
  {"baslik": "Bir kelimenin götürdüğü yer", "sayfa": 115, "metin": [
    "Bu cinsten öyle kelimeler söylenir ki, sahibi onu küçük görür ama onunla helâk olur. Bilâl b. Hâris, Resûlullah’ın şöyle buyurduğunu nakleder:",
    "إِنَّ الرَّجُلَ لَيَتَكَلَّمُ بِالْكَلِمَةِ مِنْ رِضْوَانِ اللّٰهِ مَا يَظُنُّ أَنْ تَبْلُغَ مَا بَلَغَتْ ((“Kişi Allah’ın rızasına uygun bir söz söyler; o sözün ulaşacağı yere ulaşacağını hiç düşünmez.”))",
    "“…Allah onunla kıyamet gününe kadar ona rızasını yazar. Kişi de Allah’ın gazabına uygun bir söz söyler; onun ulaşacağı yere ulaşacağını hiç düşünmez. Allah onunla kıyamet gününe kadar ona gazabını yazar.” (Tirmizî, İbn Mâce)",
    "Alkame şöyle derdi: “Bilâl b. Hâris’in hadisi beni nice sözden alıkoydu.”",
    "Peygamber Efendimiz şöyle buyurmuştur: “Kul, hiç önemsemeden Allah’ın rızasına uygun bir söz söyler; Allah onunla onu derecelerle yükseltir. Kul, hiç önemsemeden Allah’ın gazabına uygun bir söz söyler; onunla cehenneme düşer.” (Buhârî)",
    "İbn Mes‘ûd şöyle demiştir: “Kıyamet günü insanların en çok hatası olanı, bâtıla en çok dalanıdır.” Allah Teâlâ’nın cehennem ehlinin sözünü naklettiği âyet de buna işaret eder: “Biz de boş şeylere dalanlarla birlikte dalardık.” (Müddessir, 45) Selmân da şöyle demiştir: “Kıyamet günü insanların en günahkârı, Allah’a isyan hakkında en çok konuşanıdır.”"
  ], "aciklama": [
    "Bu bölüm dersin kalbi. Bilâl b. Hâris’in hadisi, tek bir kelimenin ağırlığını gösteriyor: İnsan söyler geçer, ama o kelime kıyamete kadar ya rıza ya gazap olarak yazılır.",
    "“Hiç önemsemeden” ifadesi çok dikkat çekici. Tehlikeli olan, düşünerek söylediğimiz büyük sözler değil; ağızdan çıkıverip unuttuğumuz küçük sözlerdir. Bir tebessüm için yapılan bir şaka, bir eğlence için anlatılan bir hikâye…",
    "Alkame büyük bir tâbiîn âlimiydi. Bu tek hadis onu nice sözden alıkoymuş. Bir hadisin hayatı nasıl değiştirdiğinin güzel bir örneği.",
    "Müddessir sûresindeki âyet, cehennem ehlinin kendi ağzından bir itiraftır: “Biz dalanlarla birlikte dalardık.” Yani tek başlarına değil; topluluğun akışına kapılarak. Bâtıl sohbetin tehlikesi de budur: “Herkes konuşuyor” diye biz de katılırız."
  ], "ornek": [
    "Bir öğretmen yıllar önce sınıfta bir öğrenciye “Sen bir şey olamazsın” demiş. Kendisi unutmuş. Öğrenci ise kırk yaşına gelmiş, o cümleyi hâlâ hatırlıyor. Bir başka öğretmen de “Senin elinden güzel bir yazı çıkar” demiş; o öğrenci yazar olmuş. İkisi de bir cümle söyledi. Bilâl b. Hâris’in hadisi işte böyle cümleleri anlatıyor.",
    "Sosyal medyada bir şaka yaparız, birinin fotoğrafının altına alaycı bir yorum yazarız. Biz geçeriz; ama o yorum orada kalır, belki binlerce kişi okur. “Hiç önemsemeden söylenen söz” bugün ekranda da yazılıyor."
  ]},
  {"baslik": "“Abdest alın!”", "sayfa": 115, "metin": [
    "İbn Sîrîn şöyle anlatır: Ensâr’dan bir adam, oturdukları bir meclisin yanından geçerken onlara şöyle derdi: “Abdest alın! Çünkü söylediklerinizin bazısı, abdesti bozan şeylerden daha kötüdür.”",
    "İşte bâtıla dalmak budur. Bu, ileride gelecek olan gıybet, koğuculuk, kötü söz ve diğerlerinin de ötesinde bir şeydir. Daha önce işlenmiş haramları dinî bir ihtiyaç olmadan anmak ya da onlara ulaşmanın yollarını konuşmaktır.",
    "Bid‘atlerin ve bozuk mezheplerin hikâyesine dalmak da buna girer. Sahabe arasında geçen savaşları, bazılarını kötüleyecek bir şekilde anlatmak da öyle. Bunların hepsi bâtıldır ve onlara dalmak bâtıla dalmaktır. Lütfu ve keremiyle Allah’tan güzel yardımını dileriz."
  ], "aciklama": [
    "Ensârî’nin sözü bu dersin en akılda kalan cümlesi olsa gerek: “Abdest alın!” Abdesti bozan şeyler bedenden çıkan pisliklerdir. O sahabî diyor ki: Ağzınızdan çıkan bazı sözler bunlardan daha pistir. Beden için abdest lazımsa, böyle bir sözden sonra kalbin de yıkanması lazım.",
    "Gazâlî sona bir uyarı daha ekliyor: Sahabenin arasında geçen olayları, onları kötüleyecek şekilde konuşmak. Bu, ehl-i sünnetin önemli bir edebidir. Sahabeyi Allah övmüştür; onların arasındaki ihtilafları tarih olarak bilmek başka, dil uzatmak başkadır.",
    "Bu üç âfetin ilacı aynıdır ve Gazâlî bunu tek cümleyle söylemişti: dinin ve dünyanın önemli işlerinden insanı ilgilendiren şeylerle yetinmek. Bir de geçen derste okuduğumuz ilaç: Ölümü hatırlamak ve her kelimenin hesabını bilmek."
  ], "ornek": [
    "Bir mecliste söz dönüp dolaşıp gıybete, günah hikâyelerine geliyor. Birisi tatlı bir dille “Arkadaşlar, bir salavat getirelim mi?” diyor. Herkes salavat getiriyor ve konu kendiliğinden değişiyor. Ensârî’nin “Abdest alın!” sözünün bugünkü hâli belki de budur.",
    "Evden çıkarken aynaya bakar, üstümüzü başımızı düzeltiriz. Bir sohbetten kalkarken de dilimize bir bakalım: “Bu mecliste söylediklerim, abdestli bir ağza yakışır mıydı?”"
  ]}
 ],
 "sorular": [
  "Atâ’nın beş ölçüsüne göre (Kur’an, sünnet, iyiliği emretmek, kötülükten sakındırmak, zaruri ihtiyaç) bugün söylediğin sözlerin ne kadarı bu kapılardan girdi?",
  "“Malın fazlasını tutup dilin fazlasını salıvermek” senin hayatında nerede görülüyor? Bunu tersine çevirmek için ne yapabilirsin?",
  "Bir meclisin bâtıla kaydığını fark ettiğinde konuyu güzellikle değiştirmek için hangi cümleyi kullanabilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Hadisler: Âmiroğulları heyeti, “Sözünüzü söyleyin, şeytan sizi sürüklemesin”: Ebû Dâvûd, Edeb. Bilâl b. Hâris hadisi: Tirmizî, Zühd (hasen sahih); İbn Mâce, Fiten. “Kul hiç önemsemeden bir söz söyler…”: Buhârî, Rikak.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf ya da mürsel olan rivayetler (“Dilinin fazlasını tutup malının fazlasını infak edene ne mutlu”; “Dilinin önünde kaç perde var?”; meclisi güldürmek için söylenen söz) hadis olarak metne alınmadı. “Kıyamet günü insanların en çok hatası olanı…” sözü, Irâkî’nin belirttiği gibi sahih senetle İbn Mes‘ûd’un sözü olarak verildi.'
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
d = D2
d['kilit']['kod'] = ozet(d['id'])
js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
