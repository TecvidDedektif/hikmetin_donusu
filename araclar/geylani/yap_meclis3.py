# Fethu'r-Rabbânî 3. meclis: ders dosyasını üretir
# Kullanım: python3 yap_d3.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys
KOD = sys.argv[1]
import os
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

D3 = {
 "id": "fethur-rabbani-3",
 "grup": GRUP,
 "kitap": KITAP,
 "baski": BASKI,
 "baslik": "Fethu’r-Rabbânî 3: Zenginliği Temenni Etmemek",
 "ozet": "Geylânî’nin üçüncü meclisi: “Ey fakir, zenginliği temenni etme; belki helâkin ondadır.” Kanaat, ihlâs, amelsiz ilim, gece oduncusu ve her kapının anahtarı olan takva.",
 "okunus": {
  "وَمَنْ يَتَّقِ اللّٰهَ يَجْعَلْ لَهُ مَخْرَجًا وَيَرْزُقْهُ مِنْ حَيْثُ لَا يَحْتَسِبُ": "Ve men yettekıllâhe yec‘al lehû mahracâ, ve yerzukhu min haysü lâ yahtesib."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geylânî’nin üçüncü meclisindeyiz. Bu sohbeti 545 yılı Şevvâl ayının sekizinci günü, bir Cuma sabahı medresesinde yapmış. Birinci mecliste takdire itiraz etmemeyi, ikincide fakrı ve sabrı dinlemiştik.",
    "Bu meclis şaşırtıcı bir cümleyle başlıyor: “Ey fakir, zenginliği temenni etme; ey hasta, sıhhati temenni etme. Belki helâkin ondadır.” Yani istediğimiz her şey bizim hayrımıza olmayabilir.",
    "Sonra Şeyh konuyu genişletiyor: Dilin Müslüman, kalbin de Müslüman mı? İlim amel istemez mi? Elinin emeğiyle yemek, kötü arkadaştan uzaklaşmak, şikâyeti sadece Allah’a etmek… Ve meşhur bir benzetme: “Dünyayı toplarken gece oduncusu gibi olma.”",
    "Her zamanki gibi metin, Arapça aslından yaptığımız sade bir çeviridir. Anlaşılması zor birkaç yeri kısalttık. Hadislerden sahih olanları kaynağıyla verdik; sahih kaynaklarda bulunmayanları almadık, yerlerine not düştük."
  ]},
  {"baslik": "Zenginliği temenni etme", "metin": [
    "Şeyh, Cuma sabahı medresede şöyle buyurdu:",
    "Ey fakir! Zenginliği temenni etme; belki helâkin ondadır. Ey hasta! Sen de sıhhati temenni etme; belki helâkin ondadır. Akıllı ol. Meyveni koru ki işin övülsün. Elindeki bu kadarına kanaat et, üstüne fazlasını isteme.",
    "Hak Teâlâ’nın senin ısrarlı isteğinle verdiği her şeyde bir bulanıklık ve bir sıkıntı olur; ben bunu denedim. Ancak kul, kalbinden istemeye yönlendirilirse durum başkadır. O zaman istediği şey bereketli olur, içindeki kirler giderilir.",
    "Duanın çoğu af ve âfiyet olsun; dinde, dünyada ve âhirette sürekli bir âfiyet. Sadece buna kanaat et.",
    "Allah’a karşı seçici davranma, büyüklenme; yoksa seni kırar. Gençliğinle, gücünle ve malınla Allah’a ve O’nun kullarına karşı büyüklenme; yoksa seni yakalar. O’nun yakalaması ise acı ve şiddetlidir."
  ], "aciklama": [
    "İlk cümle kulağa ters geliyor: Fakir zenginlik istemesin mi, hasta şifa dilemesin mi? Geylânî duayı yasaklamıyor. Biraz sonra kendisi “Af ve âfiyet isteyin” diyor. Söylediği şu: Bir şeyi “Bu olmazsa olmaz” diye inatla istemek. Çünkü neyin bizim için hayır olduğunu bilmiyoruz.",
    "Kur’an da bunu söyler: “Hoşlanmadığınız bir şey sizin için hayırlı olabilir; sevdiğiniz bir şey de sizin için kötü olabilir. Allah bilir, siz bilmezsiniz.” (Bakara, 216) Nice zenginlik insanı Allah’tan uzaklaştırdı; nice hastalık insanı O’na yaklaştırdı.",
    "Peki ne isteyelim? Geylânî’nin cevabı açık: af ve âfiyet. Bu, Peygamber Efendimizin tavsiyesidir. Amcası Abbas “Ya Resûlallah, bana Allah’tan isteyeceğim bir şey öğret” dediğinde “Allah’tan âfiyet iste” buyurdu. Abbas birkaç gün sonra tekrar sorunca yine aynı cevabı verdi: “Ey amca, Allah’tan dünyada ve âhirette âfiyet iste.” (Tirmizî)",
    "Âfiyet sadece sağlık demek değildir. Her türlü kötülükten, dertten, günahtan ve imtihanın bizi yıkacak hâlinden korunmaktır. Yani “Allah’ım, bana hayırlı olanı ver, beni zarardan koru” demenin en kısa yolu."
  ], "ornek": [
    "Küçük bir çocuk annesinden makas ister. Ağlar, ısrar eder. Annesi vermez; çocuk “Annem beni sevmiyor” diye küser. Oysa annesi onu sevdiği için vermemiştir. Biz de Allah’tan bazen makas istiyoruz; vermediğinde küsüyoruz.",
    "Piyangodan büyük ikramiye kazananların sonradan ne yaşadığını anlatan haberler okumuşuzdur: dağılan aileler, bozulan kardeşlikler, eski hayatına dönmek isteyenler. Herkes “Bir çıksa” diye dua eder; ama o para çoğu zaman bir imtihan olur."
  ]},
  {"baslik": "Dilin Müslüman, kalbin?", "metin": [
    "Yazık sana! Dilin Müslüman, ama kalbin değil. Sözün Müslüman, ama fiilin değil. Kalabalıkta Müslümansın, ama yalnızken değil.",
    "Bilmiyor musun? Namaz kılsan, oruç tutsan, bütün hayırları yapsan, bu amellerle Allah’ın rızasını istemiyorsan, Allah’tan uzak bir münafıksın. Şimdi bütün fiillerinden, sözlerinden ve aşağılık niyetlerinden Allah’a tövbe et.",
    "Allah’ın kullarının amellerinde dalkavukluk yoktur. Onlar kurtulanlardır; yakîn sahibi, Allah’ı birleyen, ihlâslı, belasına sabreden, nimetlerine şükreden kimselerdir. Allah’ı önce dilleriyle, sonra kalpleriyle, sonra sırlarıyla ((kalbin en derin yeri)) anarlar. İnsanlardan eziyet gelince yüzlerine tebessüm ederler."
  ], "aciklama": [
    "Geylânî burada üç çift sayıyor: dil ile kalp, söz ile fiil, kalabalık ile yalnızlık. Her çiftte birincisi dışımız, ikincisi içimizdir. Münafıklık, dışla için birbirini tutmamasıdır.",
    "Ama dikkat: Geylânî’nin buradaki sözü, birini kâfir ilan etmek değildir. Kendi kalbine bakmaya davettir. “Münafık” derken, amelini insanlar için yapan, içi dışına uymayan kişinin hâlini korkutucu bir dille anlatıyor ki kalp uyansın.",
    "Amelin ölçüsü niyettir. Peygamber Efendimiz şöyle buyurmuştur: “Ameller niyetlere göredir. Herkese niyet ettiği şey vardır.” (Buhârî, Müslim) Aynı namaz, biri için Allah’a yakınlıktır; öbürü için sadece görüntü.",
    "Allah dostlarının bir alameti de çok güzel: İnsanlardan eziyet görünce yüzlerine tebessüm ederler. Çünkü kalpleri insanlarla değil, Allah’la meşguldür."
  ], "ornek": [
    "Camide herkes bizi görürken uzun uzun dua ederiz. Evde yalnızken ise namazı alelacele bitiririz. Geylânî’nin “Kalabalıkta Müslümansın, yalnızken değil” sözü, işte bu iki namazın arasındaki farka bakmamızı istiyor.",
    "Trafikte biri bize sert bir laf atıyor. İçimizden cevap vermek geliyor. Geylânî’nin anlattığı insan ise gülümseyip geçiyor. Bu zayıflık değil; kalbin başka bir şeyle meşgul olduğunun işaretidir."
  ]},
  {"baslik": "Beni anın, ben de sizi anayım", "metin": [
    "Onlar önce dünya ve dünya ehliyle beraberdiler. Sonra âhiret ve âhiret ehliyle beraber oldular. Sonra dünyanın ve âhiretin Rabbiyle beraber oldular. Kalpleriyle O’nunla yürüdüler, ta ki O’na vardılar. Yoldan önce yol arkadaşını buldular.",
    "Allah onları andı, onlar da O’nu anmaya devam ettiler; ta ki zikir, onların günah yüklerini indirdi. Allah’ın şu sözünü işittiler: “Öyleyse beni anın ki ben de sizi anayım. Bana şükredin, nankörlük etmeyin.” (Bakara, 152)",
    "Allah’ın kendilerini anması arzusuyla O’nu anmaya sarıldılar. İnsanların boş meclislerini bıraktılar ve zikre kanaat ettiler."
  ], "aciklama": [
    "Geylânî Allah dostlarının yolculuğunu üç durakla anlatıyor: önce dünya, sonra âhiret, sonra dünyanın ve âhiretin Rabbi. Yani gaye sadece Cennet değil, Cennet’in sahibidir.",
    "“Yoldan önce yol arkadaşını buldular” sözü çok güzel bir Arap atasözüdür. Uzun bir yolculuğa çıkan, önce iyi bir arkadaş bulur. Allah dostları da yola çıkmadan önce Allah’ı arkadaş edindiler.",
    "Âyet, zikrin bir alışveriş olduğunu gösteriyor: Kul Allah’ı anar, Allah da kulu anar. Peygamber Efendimiz bir kudsî hadiste Allah’ın şöyle buyurduğunu haber verir: “Ben kulumun beni zannettiği gibiyim. O beni andığında onunla beraberim. Beni kendi içinde anarsa, ben de onu kendi katımda anarım. Beni bir topluluk içinde anarsa, ben de onu daha hayırlı bir topluluk içinde anarım.” (Buhârî, Müslim)",
    "Not: Geylânî bu bölümde “Ben beni ananın yanında otururum” sözünü de kudsî hadis olarak nakleder. Bu söz sahih hadis kaynaklarında bulunmadığı için metne almadık; aynı manayı taşıyan sahih kudsî hadisi yukarıda verdik."
  ], "ornek": [
    "Küçük bir çocuk, odasında oyuncaklarıyla oynarken arada bir mutfağa seslenir: “Anne!” Annesi “Efendim yavrum” der; çocuk da oyununa döner. O tek kelimelik cevap, çocuğa yalnız olmadığını hatırlatır. Zikir de böyledir: Biz “Allah” deriz, O da bizi anar.",
    "Yürüyüşe çıkınca kulağımıza kulaklık takarız. Aynı yürüyüşte dilimizde sessizce “Sübhânallah, Elhamdülillah” olsa… Yol aynı yol, ama yolculuk bambaşka olur."
  ]},
  {"baslik": "İlim seni çağırıyor", "metin": [
    "Ey kavmim! Hevese kapılmayın. Bu ilim size amelsiz fayda vermez. Bu beyaz üzerindeki siyahla, yani yazılı olan bu ilimle amel etmeye muhtaçsınız. O, Allah’ın hükmüdür. Onunla gün be gün, yıl be yıl amel edin ki meyvesi elinize geçsin.",
    "Ey oğul! İlmin sana sesleniyor: “Benimle amel etmezsen aleyhine delilim; amel edersen lehine delilim.” Denmiştir ki: “İlim amele seslenir; cevap verirse kalır, vermezse göçüp gider.”",
    "Göçen, ilmin bereketidir; geriye sadece sıkıntısı kalır. İlmin özü ameldir. Söylediklerine uymadıkça Peygamber Efendimize tâbi olman sahih olmaz.",
    "Kalbin olmadığı için ilmin sana seslendiği hâlde onu duymuyorsun. Onu kalbinin kulağıyla dinle, sözünü kabul et ki faydasını göresin.",
    "Bu ilimle amel edersen, sana ikinci bir ilmin pınarı açılır. O zaman bu ilmin zekâtı sana farz olur. İlmin zekâtı, onu yaymak ve insanları Hakk’a davet etmektir."
  ], "aciklama": [
    "Geylânî ilmi canlı bir şey gibi anlatıyor: İlim konuşur, çağırır, bekler ve cevap alamazsa göçüp gider. Kitap rafta durur; ama bereketi gider. Bildiğimiz hâlde yapmadığımız her şey, kıyamette aleyhimize şahit olur.",
    "“İlim amele seslenir” sözünü Geylânî hadis olarak nakleder. Bu söz hadis olarak sahih değildir; büyüklerden, özellikle Hz. Ali’den nakledilen bir sözdür. Biz de onu “denmiştir” diye verdik. Manası ise çok doğrudur.",
    "Güzel bir müjde de var: Bildiğiyle amel edene ikinci bir ilim açılır. Yani amel, yeni ilmin anahtarıdır. Bunu tecrübe edenler bilir: Bir sünneti hayatına geçiren, onun yeni inceliklerini fark etmeye başlar.",
    "Son olarak ilmin de zekâtı var: Onu başkalarına öğretmek. Malın zekâtı malı eksiltmez; ilmin zekâtı da ilmi eksiltmez, bilakis artırır."
  ], "ornek": [
    "Spor salonuna yıllık üyelik alıp hiç gitmeyen birini düşünün. Kartı cebinde, salonun bütün aletlerini biliyor, ama tek bir kilo vermedi. Bilmek yetmiyor; gitmek lazım. İlim de böyle.",
    "Bir anneye “Çocuğa sabırlı ol” diye bir kitap okusun, bir seminer dinlesin. Asıl ilim, akşam çocuk süt dökünce bağırmak yerine derin bir nefes aldığı an başlar. İşte o anda ilim “Benimle amel etti” diye sevinir."
  ]},
  {"baslik": "Elinin emeğiyle ye", "metin": [
    "Ey oğul! Sabreden muktedir olur. Allah Teâlâ buyurur: “Sabredenlere ecirleri ancak hesapsız olarak ödenir.” (Zümer, 10)",
    "Kendi kazancınla ye; dininle yeme. Çalış, kazan, ye ve kazancından başkasına da pay ver. Mü’minlerin kazancı, sıddîklerin sofrasıdır. Onların zanaatlarından kendilerine düşen pay, fakirlere ve yoksullara verdikleridir. Halka rahmet ulaştırmayı arzu ederler; bununla Hakk’ın rızasını ve sevgisini isterler."
  ], "aciklama": [
    "“Dininle yeme” sözü çok önemli bir uyarıdır. Yani dini bir geçim kapısı, bir menfaat aracı yapma. Geylânî bunu boş yere söylemiyor: Kendisi de elinin emeğiyle geçinirdi.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Hiç kimse elinin emeğinden daha hayırlı bir yemek yememiştir. Allah’ın peygamberi Dâvûd aleyhisselâm da elinin emeğinden yerdi.” (Buhârî)",
    "Geylânî’ye göre kazancın asıl değeri, ondan başkasına verilen paydır. “Mü’minlerin kazancı sıddîklerin sofrasıdır” sözü, helal kazancın etrafındaki fakirleri doyurduğunu anlatır.",
    "Not: Geylânî bu bölümde “İnsanlar Allah’ın ailesidir; Allah’ın en sevdiği, O’nun ailesine en faydalı olandır” sözünü hadis olarak nakleder. Bu rivayetin senedi zayıf olduğu için metne almadık."
  ], "ornek": [
    "Mahallemizde bir fırıncı amca vardır. Sabahın dördünde kalkar, hamur yoğurur. Akşam kalan ekmekleri poşetler, kapıya asar: “İhtiyacı olan alsın.” O amca belki hiç kitap yazmadı; ama Geylânî’nin “sıddîklerin sofrası” dediği şey işte o poşetteki ekmektir.",
    "Bir genç babası öldükten sonra dükkânı devralıyor. Babası her ay bir yetimin okul masrafını öderdi. Genç de bunu sürdürüyor. Kazancın bereketi, kazancın kendisinden çok, ondan verilen payda saklıdır."
  ]},
  {"baslik": "Kötü arkadaştan uzaklaş", "metin": [
    "Ey zavallı! Sana fayda vermeyen sözü bırak. Mezhep taassubunu bırak; dünyada ve âhirette sana fayda verecek bir şeyle meşgul ol.",
    "Kalbini dünyanın dertlerinden boşalt; çünkü yakında oradan alınacaksın. Dünyada hoş bir hayat arama; eline geçmez. Peygamber Efendimiz buyurdu: “Asıl hayat, âhiret hayatıdır.” (Buhârî, Müslim)",
    "Emelini kısalt; o zaman dünyaya karşı zühd sana gelmiş olur. Çünkü zühdün hepsi, emeli kısaltmaktır.",
    "Kötü arkadaşları terk et; seninle onlar arasındaki sevgiyi kes, onu salihlerle aranda kur. Kötü arkadaşlardan ise sana yakın olanı bile terk et; iyi arkadaşlardan ise sana uzak olanla bile bağ kur. Sevgi bağı kurduğun herkesle aranda bir yakınlık olur; öyleyse kimi sevdiğine bak.",
    "Birine “Yakınlık nedir?” diye sordular. “Sevgidir” dedi."
  ], "aciklama": [
    "Bu bölümde Geylânî birkaç kısa ama ağır cümle söylüyor. Birincisi: mezhep taassubunu bırak. Yani “Benim yolum doğru, öbürleri yanlış” diye boş tartışmalarla vakit kaybetme. Kendi kalbini düzeltmekle meşgul ol.",
    "“Zühdün hepsi emeli kısaltmaktır” sözü de çok derin. Zühd, dünyayı elinden atmak değil; kalbinde uzun uzun dünya planları kurmamaktır. Yarın sabaha çıkacağından emin olmayan biri, dünyaya nasıl hırsla sarılır?",
    "Arkadaş meselesi ise hepimizin günlük meselesi. Peygamber Efendimiz buyurur: “Kişi dostunun dini üzeredir. Öyleyse her biriniz kiminle dost olduğuna baksın.” (Ebû Dâvûd, Tirmizî)",
    "“Yakınlık sevgidir” cevabı çok güzel. Akrabalık sadece kan bağı değildir. Sevdiğin, vaktini verdiğin insanla aranda bir akrabalık oluşur. Onun huyu sana, senin huyun ona geçer."
  ], "ornek": [
    "Bir parfüm dükkânına girip çıkan insan, bir şey almasa da güzel kokar. Bir demirci dükkânının önünde duran ise kıvılcımdan kurtulsa da isten kurtulamaz. Peygamber Efendimiz de iyi ve kötü arkadaşı böyle anlatmıştır. (Buhârî, Müslim)",
    "Gençlerin telefonuna bakın: Kimi takip ediyorsa, bir süre sonra onun gibi konuşmaya, onun gibi giyinmeye başlar. Takip ettiğimiz hesaplar da bugünün arkadaşlarıdır. Geylânî’nin “Kimi sevdiğine bak” sözü telefon ekranına da bakıyor."
  ]},
  {"baslik": "Şikâyeti Allah’a et", "metin": [
    "Ey oğul! Yaratandan yaratılana şikâyet etme; O’na şikâyet et. Gücü yeten O’dur; O’ndan başkasının gücü yetmez.",
    "İyiliğin hazinelerinden biri de sırrı, musibetleri, hastalıkları ve sadakayı gizlemektir. Sadakanı sağ elinle ver ve sol elinin bilmemesine çalış.",
    "Dünya denizinden sakın. Ondan çok kişi boğuldu; ondan halkın ancak tek tük kişisi kurtulur. O, herkesi boğan derin bir denizdir. Ancak Allah kullarından dilediğini ondan kurtarır.",
    "Hayrın hepsi O’nun elindedir. Vermek de vermemek de, zenginlik de fakirlik de, izzet de zillet de O’nun elindedir. O’nunla beraber kimsenin hiçbir şeyi yoktur. Akıllı, O’nun kapısından ayrılmayan ve başkasının kapısından yüz çevirendir."
  ], "aciklama": [
    "“Yaratandan yaratılana şikâyet etme” cümlesi çok ince bir edeptir. Başımıza bir şey gelince herkese anlatırız; ama asıl dinleyene, asıl çare olana anlatmayı unuturuz. Ya‘kûb aleyhisselâm ne güzel söylemiş: “Ben derdimi ve hüznümü yalnız Allah’a arz ediyorum.” (Yûsuf, 86)",
    "Bu, derdimizi bir dosta açmayı yasaklamak değildir. Doktora hastalığı anlatmak, bir büyükten akıl istemek şikâyet değildir. Şikâyet, “Bak Allah bana ne yaptı” diye insanlara sızlanmaktır.",
    "Sağ elle verilen sadakayı sol elin bilmemesi, Peygamber Efendimizin müjdelediği yedi kişiden biridir. Kıyamet günü Allah’ın gölgesinde gölgelenecek olanlardan biri de “sağ elinin verdiğini sol eli bilmeyecek kadar gizli sadaka veren” kimsedir. (Buhârî, Müslim)",
    "Dünya denizi benzetmesi de çok canlı: Deniz güzeldir, insanı çeker; ama yüzme bilmeyeni yutar. Dünyanın kendisi kötü değildir; içinde boğulmak kötüdür."
  ], "ornek": [
    "Bir baba işini kaybediyor. Akşam akşam herkese telefon açıp anlatıyor: “Bak başıma ne geldi!” Bir başka baba aynı akşam abdest alıp iki rekât namaz kılıyor, secdede Rabbine açıyor derdini. İkisi de aynı dertte; ama biri derdini insanlara, öbürü dertleri bilene götürüyor.",
    "Bir hayırsever caminin bağış kutusuna her ay bir zarf bırakıyor. İmam bile kim olduğunu bilmiyor. Yıllar sonra cenazesinde zarflar kesilince anlıyorlar. İşte gizli sadakanın güzelliği: Allah bilir, o yeter."
  ]},
  {"baslik": "Gece oduncusu olma", "metin": [
    "Ey oğul! Dünyayı alırken gece oduncusu gibi olma; eline ne geçtiğini bilmez. Ben seni işlerinde, ayın olmadığı, yanında ışığın da bulunmadığı karanlık bir gecede odun toplayan biri gibi görüyorum. Hem de dikenli çalılarla ve öldürücü haşerelerle dolu kumluk bir yerde. Bunlardan biri onu öldürebilir.",
    "Odununu gündüz topla; çünkü güneşin ışığı, sana zarar verecek şeyi almana engel olur. İşlerinde tevhid, şeriat ve takva güneşiyle beraber ol. Bu güneş seni hevânın, nefsin, şeytanın ve halka bağlanmanın tuzağına düşmekten korur, yolda acele etmekten de alıkoyar.",
    "Yazık sana! Acele etme. Acele eden ya yanılır ya yanılmaya yaklaşır. Ağır davranan ya isabet eder ya isabete yaklaşır. Seni aceleye sürükleyen şeyin çoğu, dünyayı toplama hırsıdır.",
    "Kanaat et. Sana ayrılmamış, eline hiç geçmeyecek bir şeyi nasıl istersin? Nefsini engelle, sana verilene razı ol."
  ], "aciklama": [
    "Bu meclisin en akılda kalan benzetmesi bu: gece oduncusu. Karanlıkta eline geleni torbaya atıyor; odun mu, diken mi, akrep mi, bilmiyor. Helal mi haram mı, faydalı mı zararlı mı diye bakmadan toplanan dünya da böyledir.",
    "Peki çözüm ne? Odunu gündüz toplamak. Geylânî’nin güneşi üçlüdür: tevhid, şeriat ve takva. Bu ışıkta toplayan, eline aldığının ne olduğunu görür.",
    "Aceleye karşı uyarısı da yerinde. Peygamber Efendimiz Abdülkays kabilesinin reisi Eşecc’e şöyle buyurmuştur: “Sende Allah’ın sevdiği iki haslet var: yumuşaklık ve ağırbaşlılık (acele etmemek).” (Müslim)",
    "Kanaat konusunda da sahih bir müjde var: “Müslüman olan, ihtiyacı kadar rızıklanan ve Allah’ın kendisine verdiğine kanaat ettirdiği kimse kurtuluşa ermiştir.” (Müslim) Bir başka hadiste de: “Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.” (Buhârî, Müslim)"
  ], "ornek": [
    "Gece karanlığında buzdolabını açıp eline geleni yiyen birini düşünün. Sabah bakar ki bozulmuş yoğurdu yemiş. Işığı açsaydı görürdü. Hayatımızdaki birçok kararı da böyle, ışığı açmadan veriyoruz.",
    "İnternetten “Son 2 ürün kaldı! Fırsat bitiyor!” yazısını görüp hemen satın alırız; sonra kutusu açılmadan bir köşede durur. Acele ettiren o yazıdır; Geylânî’nin dediği gibi, çoğu zaman bizi aceleye iten hırstır."
  ]},
  {"baslik": "Her kapının anahtarı", "metin": [
    "Ey oğul! Önünde kapalı hiçbir kapı kalmasın istiyorsan Allah’tan kork. Çünkü takva her kapının anahtarıdır. Allah Teâlâ buyurur:",
    "وَمَنْ يَتَّقِ اللّٰهَ يَجْعَلْ لَهُ مَخْرَجًا وَيَرْزُقْهُ مِنْ حَيْثُ لَا يَحْتَسِبُ ((“Kim Allah’tan korkarsa, Allah ona bir çıkış yolu açar ve onu hiç ummadığı yerden rızıklandırır.” Talâk, 2-3))",
    "Ne kendin hakkında, ne ailen, ne malın, ne de zamanının insanları hakkında Hak Teâlâ’ya itiraz et. O’na “Değiştir, başka türlü yap” diye emretmekten utanmıyor musun? Sen mi O’ndan daha hikmetli, daha bilgili, daha merhametlisin? Sen de bütün insanlar da O’nun kullarısınız; seni de onları da O idare ediyor.",
    "Allah’ım! Bize dünyada ve âhirette sana kavuşmayı nasip et. Sana yakınlığın lezzetini tattır. Bizi senden başka her şeye karşı seninle razı olanlardan eyle.",
    "“Rabbimiz! Bize dünyada da iyilik ver, âhirette de iyilik ver ve bizi ateş azabından koru.” (Bakara, 201)"
  ], "aciklama": [
    "Meclis, başladığı yere dönüyor: Takdire itiraz etmemek. Ama bu sefer bir müjdeyle: Takva her kapının anahtarıdır. Kapalı kapıların önünde bekleyen insan, anahtarı başka yerde arar. Geylânî anahtarın adını veriyor: takva.",
    "Talâk sûresindeki âyet, bunun Kur’an’daki delilidir. Âyet iki şey vaat ediyor: bir çıkış yolu ve ummadığı yerden rızık. Yani takva hem dertten çıkarır, hem rızkın kapısını açar.",
    "Dikkat edin, meclis “Zenginliği temenni etme” diye başlamıştı, “Ummadığın yerden rızıklandırır” diye bitiyor. Yani Geylânî rızkı istemeyi değil, rızkın kapısını yanlış yerde aramayı yasaklıyor. Rızkın anahtarı hırs değil, takvadır.",
    "Kapanıştaki dua, Kur’an’ın en kapsamlı dualarından biridir. Peygamber Efendimiz en çok bu duayı okurdu. (Buhârî, Müslim)"
  ], "ornek": [
    "Bir kapıcı düşünün: Belinde koca bir anahtarlık, onlarca anahtar. Her kapıda tek tek deniyor, hangisi açacak diye. Bir de genel anahtar, yani maymuncuk olan birini düşünün: Bütün kapıları tek anahtarla açıyor. Geylânî’ye göre takva, işte o genel anahtardır.",
    "Bir esnaf, “Bu malın ayıbını söylersem satamam” diye düşünüyor. Sonra Allah’tan korkup müşteriye söylüyor. Müşteri o dürüstlük yüzünden bir daha hep ondan alıyor, arkadaşlarını da getiriyor. Ummadığı yerden rızık budur."
  ]}
 ],
 "sorular": [
  "Hayatında çok istediğin ama olmayan bir şey oldu mu? Bugün geriye baktığında, olmaması bir hayır olabilir mi?",
  "Geylânî’nin “gece oduncusu” benzetmesi senin hangi kararlarına uyuyor? O işi “gündüz”, yani tevhid ve takva ışığında nasıl yapabilirsin?",
  "Bildiğin hâlde henüz hayatına geçirmediğin bir ilim hangisi? Bu hafta onunla nasıl amel edeceksin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Hadisler: Âfiyet istemek (Abbas’a tavsiye): Tirmizî, Daavât. “Ameller niyetlere göredir”: Buhârî, Bed’ü’l-vahy; Müslim, İmâre. “Ben kulumun beni zannettiği gibiyim…”: Buhârî, Tevhîd; Müslim, Zikir. “Kimse elinin emeğinden daha hayırlı yemek yememiştir”: Buhârî, Büyû‘. “Asıl hayat âhiret hayatıdır”: Buhârî, Rikak; Müslim, Cihâd. “Kişi dostunun dini üzeredir”: Ebû Dâvûd, Edeb; Tirmizî, Zühd. Parfümcü ve demirci benzetmesi: Buhârî, Büyû‘; Müslim, Birr. Gölgelenecek yedi kişi: Buhârî, Ezân; Müslim, Zekât. Eşecc hadisi: Müslim, Îmân. Kanaat hadisi: Müslim, Zekât. “Zenginlik gönül zenginliğidir”: Buhârî, Rikak; Müslim, Zekât. “Rabbenâ âtinâ…” duası: Buhârî, Daavât; Müslim, Zikir.',
  'Geylânî’nin bu mecliste naklettiği, sahih kaynaklarda bulunmayan ya da senedi zayıf sayılan rivayetler (“Ben beni ananın yanında otururum”; “İnsanlar Allah’ın ailesidir”; “Kulun kendisine ayrılmamış şeyi istemesi bir cezadır”) metne alınmadı. “İlim amele seslenir” sözü hadis olarak değil, büyüklerin sözü olarak verildi. Halife Mu‘tasım’ın İmam Ahmed b. Hanbel hakkındaki pişmanlık hikâyesi ve bazı tasavvufî incelikler kısaltıldı.'
 ],
 "kilit": {"kod": "", "not": KILIT_NOT}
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
d = D3
d['kilit']['kod'] = ozet(d['id'])
js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
say = sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, []))
print(d['id'], 'toplam', say)
