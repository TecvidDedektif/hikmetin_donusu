# Gazâlî – Dilin Âfetleri 3-5 (İhyâ 3/115-125)
# Kullanım: python3 yap_d3_5.py KOD   (kod dosyaya yazılmaz, sadece özeti)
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
D3 = {
 "id": "dilin-afetleri-3",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 3: Münakaşa, Tartışma ve Husûmet",
 "ozet": "Dördüncü ve beşinci âfet: Karşındakinin sözündeki hatayı yakalama merakı, onu susturma hırsı ve hakkını ararken ölçüyü kaçırmak. Nar tatlı mı ekşi mi, Dâvûd et-Tâî’nin en zor mücahedesi ve tatlı sözün cenneti.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "وَقُولُوا لِلنَّاسِ حُسْنًا": "Ve kûlû li’n-nâsi husnâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste boş sözü, fazla sözü ve bâtıla dalmayı okumuştuk. Bu derste Gazâlî bizi biraz daha tanıdık bir yere götürüyor: münakaşaya.",
    "Arapçada üç kelime var: mirâ, cidâl ve husûmet. Mirâ, karşındakinin sözünde kusur arayıp onu düzeltmeye kalkmaktır. Cidâl, bir fikir ya da mezhep tartışmasında karşındakini susturmaya çalışmaktır. Husûmet ise bir mal ya da hak için inatla çekişmektir.",
    "Gazâlî önce bunların kötülüğüne dair hadis ve büyüklerin sözlerini nakledecek, sonra tarifini yapacak, sonra da bu hastalığın kökünü ve ilacını gösterecek. En sonunda bir müjdeyle bitirecek: tatlı sözün fazileti."
  ]},
  {"baslik": "Haklıyken bile bırakmak", "sayfa": 115, "metin": [
    "Dördüncü âfet münakaşa ve tartışmadır. Bu yasaklanmıştır. Peygamber Efendimiz şöyle buyurmuştur: “Haklı olduğu hâlde münakaşayı bırakan kimseye cennetin kenarında bir köşk; şaka bile olsa yalanı bırakana cennetin ortasında bir köşk; ahlâkını güzelleştirene de cennetin en yüksek yerinde bir köşk verileceğine ben kefilim.” (Ebû Dâvûd)",
    "Yine şöyle buyurmuştur: “Hidayete erdikten sonra sapan hiçbir kavim yoktur ki, onlara tartışma verilmiş olmasın.” (Tirmizî)",
    "Zübeyr oğluna şöyle demiştir: “İnsanlarla Kur’ân üzerinden tartışma; çünkü onlarla baş edemezsin. Sen sünnete sarıl.” Ömer b. Abdülazîz şöyle demiştir: “Dinini tartışmaların hedefi yapan, çok sık yol değiştirir.” Müslim b. Yesâr da şöyle demiştir: “Münakaşadan sakının. O, âlimin cahilleştiği andır; şeytan onun ayağının kaymasını o anda bekler.”",
    "İmam Mâlik şöyle demiştir: “Bu tartışmanın dinle hiçbir ilgisi yoktur. Münakaşa kalpleri katılaştırır ve kin doğurur.” Lokman Hakîm oğluna şöyle demiştir: “Oğlum, âlimlerle tartışma; yoksa sana öfkelenirler.”"
  ], "aciklama": [
    "Hadisteki müjdeye dikkat edelim: Köşk, “haklı olduğu hâlde” münakaşayı bırakana veriliyor. Haksızken susmak zaten gereklidir. Asıl fazilet, haklıyken “Tamam, sen bilirsin” diyebilmektir.",
    "İkinci hadis çok düşündürücü: Kavimlerin sapmasının bir işareti, tartışmanın çoğalmasıdır. Ameller azalınca söz artar; herkes kendi fikrini savunmakla meşgul olur.",
    "Müslim b. Yesâr’ın sözü de çok ince: Münakaşa “âlimin cahilleştiği an”dır. İnsan bütün ilmini bir kenara bırakıp sadece kazanmaya odaklanır. O anda şeytan kolayca araya girer.",
    "Mâlik’in “Münakaşa kalpleri katılaştırır” sözü hepimizin tecrübesidir: Bir tartışmadan sonra namaza durunca aklımız hâlâ verdiğimiz cevaplarla meşguldür."
  ], "ornek": [
    "Bir akşam yemeğinde baba, “Bu yol on beş dakika sürer” diyor. Oğlu hemen telefonu çıkarıp “Hayır baba, yirmi iki dakika” diyor. Haklı; ama sofradaki keyif kaçtı. Yedi dakikanın bir önemi yoktu; babasının gönlünün önemi vardı.",
    "Sosyal medyada bir paylaşımın altında yüzlerce yorum: Herkes haklı olduğunu ispatlamaya çalışıyor, kimse kimseyi ikna etmiyor. Sonunda geriye sadece kırgınlık kalıyor. Hadisteki köşk, o yorumu yazmadan telefonu bırakanı bekliyor."
  ]},
  {"baslik": "Nar tatlı mı, ekşi mi?", "sayfa": 116, "metin": [
    "Bilâl b. Sa‘d şöyle demiştir: “Bir adamın inatçı, münakaşacı ve kendi görüşüne hayran olduğunu görürsen, onun hüsranı tamam olmuş demektir.”",
    "Süfyân es-Sevrî şöyle demiştir: “Kardeşime bir nar hakkında muhalefet etsem, o ‘tatlı’ dese, ben ‘ekşi’ desem, beni sultana şikâyet etmeye kalkardı.” Yine şöyle demiştir: “Dilediğinle dost ol; sonra onu münakaşayla öfkelendir. Sana hayatı zehir edecek bir belayla karşılık verir.”",
    "İbn Ebî Leylâ şöyle demiştir: “Arkadaşımla münakaşa etmem. Çünkü ya onu yalanlamış ya da öfkelendirmiş olurum.” Ebu’d-Derdâ da şöyle demiştir: “Sürekli münakaşa etmen, sana günah olarak yeter.”",
    "Hz. Ömer şöyle demiştir: “İlmi üç şey için öğrenme, üç şey için de bırakma. Münakaşa etmek için, övünmek için ve gösteriş için öğrenme. İstemekten utandığın için, ona ilgisiz olduğun için ve cehalete razı olduğun için de bırakma.”",
    "Meymûn b. Mihrân’a, “Ne oluyor ki hiçbir kardeşini kırgınlıkla bırakmıyorsun?” dediler. “Çünkü onunla ne yarışırım ne de münakaşa ederim” dedi."
  ], "aciklama": [
    "Süfyân’ın nar örneği çok güzel: Konu bir nar kadar küçük olabilir; ama münakaşa başlayınca mesele narın tadı olmaktan çıkar, kimin haklı olduğuna döner. En yakın dost bile bir anda hasım olur.",
    "İbn Ebî Leylâ’nın sözü münakaşanın iki çıkmazını gösteriyor: Karşındakine “Yanlış söylüyorsun” demek ya onu yalancı yerine koymaktır ya da cahil. İkisi de kırar.",
    "Hz. Ömer’in sözü ise özellikle din öğrenen herkes için bir ölçüdür: İlim, birini susturmak, üstün görünmek ya da beğenilmek için öğrenilmez. Bu üç niyet, ilmi bir silaha çevirir.",
    "Meymûn’un sırrı da basit: Dostlarıyla ne yarıştı ne münakaşa etti. Bu yüzden hiçbir dostunu kaybetmedi."
  ], "ornek": [
    "İki kardeş, rahmetli babalarının bir sözünü farklı hatırlıyor. Biri “Babam böyle dedi” diyor, öbürü “Hayır, şöyle dedi.” Tartışma büyüyor, eşler de karışıyor ve bayramda birbirlerinin evine gitmiyorlar. Babalarının sözü nar kadar küçüktü; ama kırgınlık bir dağ kadar büyüdü.",
    "Cami cemaatinden biri imamın okuyuşundaki küçük bir hatayı herkesin önünde düzeltiyor. Doğru söylüyor ama imam mahcup oluyor. Aynı uyarıyı namazdan sonra, baş başa ve yumuşak bir dille yapsaydı hem ilim hem gönül korunurdu."
  ]},
  {"baslik": "Münakaşanın tarifi", "sayfa": 116, "metin": [
    "Münakaşanın sınırı şudur: Başkasının sözüne, onda bir kusur göstererek itiraz etmek. Bu kusur ya sözün lafzında, ya manasında ya da söyleyenin niyetinde gösterilir. Münakaşayı bırakmak ise itirazı ve karşı çıkmayı bırakmaktır.",
    "Duyduğun her söz doğruysa onu tasdik et. Bâtıl ya da yalansa ve dinin işleriyle ilgili değilse, sus.",
    "Lafızdaki kusuru göstermek; dilbilgisi, kelime ya da cümle düzeni bakımından hata bulmaktır. Bunun bir yararı yoktur. Manadaki itiraz, “Söylediğin gibi değil, şu şu yönden hata ettin” demektir. Niyete itiraz ise “Bu söz doğru, ama senin niyetin doğru değil; sen bu işte bir menfaat peşindesin” demektir.",
    "Bu bir ilim meselesinde olursa ona “cidâl” denir; bu da kötülenmiştir. Gereken, ya susmak ya da inat ve inkâr yoluyla değil, faydalanmak için sormak; yahut yerin dibine batırarak değil, lütufla doğruyu bildirmektir.",
    "Cidâl ise karşındakini susturmak, aciz bırakmak ve sözünü kötüleyip onu eksiklik ve cehaletle suçlayarak küçültmek kastıdır. Bunun alameti şudur: Doğrunun başka biri tarafından söylenmesi tartışan kişinin hoşuna gitmez. Hatayı mutlaka kendisi göstermek ister ki kendi üstünlüğü, arkadaşının eksikliği ortaya çıksın."
  ], "aciklama": [
    "Gazâlî münakaşayı ameliyat masasına yatırıyor ve üç yerini gösteriyor: lafız, mana ve niyet. En tehlikelisi niyete itirazdır. “Sen bunu şu maksatla söylüyorsun” demek, kalbe hüküm vermektir ve kalbi sadece Allah bilir.",
    "“Dinle ilgili değilse sus” ölçüsü çok rahatlatıcı: Karşımızdakinin futbol, siyaset, hava durumu ya da yemek hakkındaki her hatasını düzeltmek zorunda değiliz.",
    "Dinle ilgili bir yanlışta bile yol, “kazanmak” değil, “öğretmek”tir: Soru sormak ya da yumuşak bir dille doğruyu göstermek.",
    "Cidâlin alameti de çok samimi bir ayna: Doğruyu başkası söyleyince seviniyor muyuz, yoksa “Onu ben söyleyecektim” diye içimiz mi daralıyor?"
  ], "ornek": [
    "Bir arkadaşımız bir hadisi yanlış hatırlayarak anlatıyor. İki yol var: Herkesin önünde “Hayır, o hadis öyle değil!” demek ya da sohbetten sonra “Abi, o hadisi ben de araştırmıştım; galiba şöyle geçiyordu, bir bakalım mı?” demek. Bilgi aynı, sonuç bambaşka.",
    "Bir toplantıda yeni bir fikir öneriyoruz. Başka bir arkadaş aynı fikri bizden önce söylüyor ve herkes beğeniyor. İçimizde bir burukluk hissediyorsak, Gazâlî’nin cidâl alameti dediği şey biraz da bizde vardır."
  ]},
  {"baslik": "İki köpeğin hırlaşması", "sayfa": 117, "metin": [
    "Buna sebep olan, ilmi ve üstünlüğü göstererek yükselmek ve başkasının eksikliğini göstererek ona saldırmaktır. Bunlar nefsin iki güçlü, gizli arzusudur.",
    "Üstünlüğü göstermek, nefsi temize çıkarmaktır; bu da kulda bulunan yücelik ve büyüklük iddiasının taşkınlığından gelir. Başkasını küçültmek ise yırtıcı hayvan tabiatının gereğidir: Başkasını parçalamak, kırmak, ona çarpıp eziyet etmek ister. Bu iki sıfat da kötülenmiş ve helâk edicidir. Münakaşa ve tartışma bu ikisinin gıdasıdır.",
    "Münakaşa hiçbir zaman eziyetten, öfkeyi kabartmaktan ve karşı tarafı sözünü haklı haksız her şeyle savunmaya zorlamaktan ayrı kalmaz. Böylece iki münakaşacı arasında, iki köpeğin hırlaşması gibi bir kavga başlar. Her biri karşısındakini en çok acıtacak, onu en çok susturacak şeyle ısırmak ister."
  ], "aciklama": [
    "Gazâlî münakaşanın kökünü iki kelimeyle gösteriyor: kibir ve saldırganlık. Biri “Ben bilirim” der, öbürü “Sen bilmezsin.” Münakaşa bu iki hastalığı besler ve büyütür.",
    "“İki köpeğin hırlaşması” benzetmesi sert ama çok gerçekçi. Tartışma kızışınca konu unutulur; artık amaç karşındakini en çok acıtacak sözü bulmaktır. Bazen evlilikler, kardeşlikler, ortaklıklar böyle bir gecede yıkılır.",
    "Gazâlî burada bir hüküm de veriyor: Münakaşa sadece mekruh değildir; birine eziyet verdiği anda günah olur."
  ], "ornek": [
    "Karı koca küçük bir meseleden tartışmaya başlıyor: Bulaşık kimin sırasıydı? On dakika sonra konu bulaşık olmaktan çıkıyor, “Sen zaten hep böylesin, annen de böyleydi” cümlelerine geliyor. İşte Gazâlî’nin “en çok acıtacak yeri ısırmak” dediği an.",
    "Trafikte iki sürücü birbirine kornaya basıyor, sonra camlar iniyor, sonra sözler sertleşiyor. Biri diğerinin arabasından, kılığından, memleketinden laf açıyor. Asıl mesele, birkaç saniyelik bir şerit değişikliğiydi."
  ]},
  {"baslik": "Dâvûd et-Tâî’nin mücahedesi", "sayfa": 117, "metin": [
    "Bunun ilacı, kendi üstünlüğünü göstermeye sevk eden kibri ve başkasını küçültmeye sevk eden yırtıcılığı kırmaktır. Her hastalığın ilacı, sebebini gidermektir. Münakaşaya devam etmek ise onu bir alışkanlık ve tabiat hâline getirir; nefse yerleşir ve ona sabretmek zorlaşır.",
    "Rivayet edilir ki Ebû Hanîfe, Dâvûd et-Tâî’ye “Neden insanlardan çekildin?” diye sordu. Dâvûd, “Nefsimle, tartışmayı bırakarak mücadele etmek için” dedi. Ebû Hanîfe, “Meclislere git, söylenenleri dinle ve konuşma” dedi. Dâvûd şöyle anlatır: “Öyle yaptım. Bundan daha zor bir mücahede görmedim.”",
    "Doğrusu da öyledir. Çünkü başkasından bir hata duyup onu düzeltmeye gücü yetenin sabretmesi çok zordur. Efendimiz’in, haklıyken münakaşayı bırakana cennette bir köşk müjdelemesi, işte bunun nefse bu kadar ağır gelmesindendir.",
    "İnsan, dilini kıble ehlinden, yani Müslümanlardan tutmalıdır. Bid‘at sahibi birini görürse, ona tartışma yoluyla değil, yalnız bir yerde yumuşaklıkla nasihat etmelidir. Çünkü tartışma, ona bunun bir oyun olduğunu, kendi tarafındakilerin de istese benzerini yapabileceğini düşündürür; bid‘at kalbinde daha da yerleşir. Nasihatin fayda vermediğini anlayınca da kendi nefsiyle meşgul olup onu bırakmalıdır."
  ], "aciklama": [
    "Dâvûd et-Tâî büyük bir âlimdi; tartışmayı da iyi bilirdi. Ebû Hanîfe ona çok ince bir reçete veriyor: İnsanlardan kaçma; meclise git, ama konuşma. Bu, yalnızlıkta susmaktan çok daha zordur.",
    "“Bundan daha zor bir mücahede görmedim” sözü, münakaşanın nefse ne kadar tatlı geldiğini gösteriyor. Hata duyup susmak, aç bir insanın önüne yemek konup “Yeme” denmesi gibidir.",
    "Gazâlî’nin son tavsiyesi bugün de çok değerli: Fikri yanlış birini kalabalıkta tartışarak değil, baş başa ve yumuşaklıkla uyarmak. Kalabalıkta yapılan tartışma, insanı fikrine daha sıkı sarılmaya iter; çünkü artık mesele gururdur."
  ], "ornek": [
    "Bir aile toplantısında amca, yanlış bildiğimiz bir konuda uzun uzun konuşuyor. Herkesin önünde düzeltirsek amca mahcup olur ve büyük ihtimalle inat eder. Dâvûd et-Tâî gibi o an susup, sonra çay doldururken “Amca, ben de bunu merak etmiştim, şöyle bir şey okumuştum” demek, hem gönlü hem doğruyu korur.",
    "Bir genç camide yaşlı bir amcanın abdestindeki küçük bir eksikliği görüyor. Herkesin önünde söylemek yerine, çıkışta “Amca, bana abdesti bir daha gösterir misin, ben de öğrenmek istiyorum” diyor. Amca gösterirken eksiğini kendisi fark ediyor."
  ]},
  {"baslik": "Beşinci âfet: Husûmet", "sayfa": 117, "metin": [
    "Beşinci âfet husûmettir. Bu da kötülenmiştir ve münakaşanın da ötesindedir. Husûmet, bir malı ya da bir hakkı almak için sözde inat etmektir.",
    "Hz. Âişe’den rivayet edildiğine göre Peygamber Efendimiz şöyle buyurmuştur: “Allah’ın en sevmediği kimse, inatçı ve kavgacı olandır.” (Buhârî, Müslim)",
    "İbn Ömer’den rivayet edildiğine göre de şöyle buyurmuştur: “Bâtıl olduğunu bildiği hâlde bir husûmete giren, ondan vazgeçinceye kadar Allah’ın gazabı içindedir.” (Ebû Dâvûd)",
    "İbn Kuteybe şöyle anlatır: Bişr b. Abdullah yanımdan geçti ve “Seni burada oturtan ne?” dedi. “Amcamın oğluyla aramda bir dava var” dedim. Şöyle dedi: “Babanın üzerimde bir iyiliği var; onu ödemek istiyorum. Vallahi ben husûmetten daha çok dini götüren, mürüvveti eksilten, lezzeti zayi eden ve kalbi meşgul eden bir şey görmedim.” Kalkıp gitmek üzereyken hasmım, “Ne oldu?” dedi. “Seninle davalaşmıyorum” dedim. “Hakkın bende olduğunu anladın mı?” dedi. “Hayır, ama kendimi bundan yüce tutuyorum” dedim. “Öyleyse ben de senin hakkın olan bir şeyi istemiyorum” dedi."
  ], "aciklama": [
    "Münakaşa bir fikir için, husûmet ise bir hak ya da mal için yapılır. Gazâlî’ye göre husûmet daha da ileridir; çünkü işin içine menfaat girer.",
    "İbn Kuteybe’nin hikâyesi çok güzel bir sonla bitiyor: Biri davadan vazgeçince, öbürü de vazgeçiyor. Çoğu zaman inat inadı doğurur; yumuşaklık da yumuşaklığı.",
    "Bişr’in sözündeki dört kayıp hepimizin tecrübesi: Husûmet dini götürür, insanın itibarını eksiltir, hayatın tadını kaçırır ve kalbi meşgul eder. Bir mahkeme süreci yaşayan herkes bilir: Gece yatarken de namazda da aklımız o davadadır."
  ], "ornek": [
    "Miras yüzünden kardeşler arasında dava açılıyor. Yıllar sürüyor; avukatlara harcanan para, paylaşılan evin değerini geçiyor. Davanın sonunda biri kazanıyor ama artık bir kardeşi yok.",
    "İki komşu arasında bir duvar meselesi: Biri “Duvar benim tarafıma iki karış taşmış” diyor. İki karış toprak için yıllarca selam vermiyorlar. Bişr’in dediği gibi, kalbi meşgul eden ve hayatın lezzetini götüren şey işte bu."
  ]},
  {"baslik": "Hakkını aramak ne zaman kötü olur?", "sayfa": 118, "metin": [
    "Şöyle diyebilirsin: “İnsanın bir hakkı varsa, onu istemek ya da bir zalime karşı korumak için mutlaka çekişmesi gerekir. O hâlde onun hükmü nedir, bu husûmet nasıl kötülenir?”",
    "Bil ki bu kötüleme şunları kapsar: Bâtıl üzere çekişeni; bilmeden çekişeni, yani hakkın hangi tarafta olduğunu öğrenmeden her taraf için davaya giren vekil gibi; hakkını isteyip de ihtiyaç kadarıyla yetinmeyen, karşısındakine üstün gelmek ya da eziyet etmek için inat edeni; delilini ortaya koymak için gerekmeyen, incitici sözleri husûmete karıştıranı; ve onu husûmete sadece hasmını kırmak, ona üstün gelmek için inadın sürüklediği kimseyi. İnsanlardan bazıları bunu açıkça söyler: “Benim maksadım ona inat etmek. Bu malı ondan alsam belki kuyuya atarım, umurumda değil.” Bu çok kötülenmiştir.",
    "Ama zulme uğrayan kimse, inat etmeden, aşırıya gitmeden, ihtiyaçtan fazla ısrar etmeden, eziyet kastı taşımadan, şeriatın yoluyla delilini savunursa, yaptığı haram değildir. Fakat imkân bulduğu sürece onu bırakması daha iyidir. Çünkü husûmette dili ölçü içinde tutmak çok zordur. Husûmet göğsü daraltır, öfkeyi kabartır. Öfke kabarınca da çekişilen şey unutulur, iki hasım arasında kin kalır; öyle ki her biri öbürünün kötülüğüne sevinir, sevincine üzülür ve dilini onun namusuna uzatır.",
    "Husûmetin en azından kaybettirdiği şey, güzel sözdür. Güzel sözün en alt derecesi, uyum göstermektir. Hâlbuki karşındakinin sözüne itiraz etmekten daha sert bir söz yoktur; çünkü bunun özü ya onu cahil yerine koymak ya da yalanlamaktır."
  ], "aciklama": [
    "Gazâlî burada çok adil bir denge kuruyor: Hakkını aramak haram değildir. Zulme uğrayan, mahkemeye gidebilir, hakkını isteyebilir. İslâm, insanı zalime boyun eğmeye zorlamaz.",
    "Ama husûmetin beş zehirli hâlini sayıyor: bâtıl için çekişmek, bilmeden çekişmek, ihtiyaçtan fazla ısrar etmek, incitici söz karıştırmak ve sırf inat için çekişmek. “Alsam kuyuya atarım” diyen adam, artık malın değil, gururun peşindedir.",
    "Ve bir tavsiye: Hakkını aramak caizdir ama bırakabiliyorsan bırakmak daha iyidir. Çünkü husûmet bir kez başladı mı dili ve kalbi ölçüde tutmak çok zordur.",
    "Bu, haklı bir davanın da usulle, yumuşaklıkla ve gereğinden fazla söz söylemeden yürütülmesi gerektiğini gösterir."
  ], "ornek": [
    "Bir işçi maaşını alamıyor ve hakkını yasal yoldan istiyor. Bu, Gazâlî’ye göre kötü değildir. Ama aynı işçi, patronu hakkında sosyal medyada hakaretler yazar, ailesine laf atarsa, hakkını ararken ölçüyü kaçırmış olur.",
    "Bir müşteri bozuk bir ürünü geri vermek istiyor. Kibarca anlatıp hakkını alabilir. Ya da kasada bağırıp çağırıp herkesin önünde çalışanı küçük düşürebilir. İkisi de aynı hakkı arıyor; ama biri Gazâlî’nin “güzel söz” dediği yoldan, öbürü husûmetin yolundan."
  ]},
  {"baslik": "Tatlı sözün cenneti", "sayfa": 119, "metin": [
    "Allah Teâlâ buyurur:",
    "وَقُولُوا لِلنَّاسِ حُسْنًا ((“İnsanlara güzel söz söyleyin.” Bakara, 83))",
    "İbn Abbâs şöyle demiştir: “Allah’ın yarattıklarından biri sana selâm verirse, Mecûsî bile olsa selâmını al. Çünkü Allah Teâlâ ‘Size bir selâm verildiğinde ondan daha güzeliyle ya da aynısıyla karşılık verin’ buyuruyor (Nisâ, 86).” Yine şöyle demiştir: “Firavun bile bana hayırlı bir söz söyleseydi, ona karşılık verirdim.”",
    "Peygamber Efendimiz şöyle buyurmuştur: “Cennette öyle köşkler vardır ki dışı içinden, içi dışından görünür. Allah onları yemek yediren, sözü yumuşak olan, orucu sürdüren ve insanlar uyurken geceleyin namaz kılan kimseler için hazırlamıştır.” (Tirmizî) Yine şöyle buyurmuştur: “Güzel söz sadakadır.” (Buhârî, Müslim) “Yarım hurmayla da olsa ateşten korunun; onu da bulamayan, güzel bir sözle korunsun.” (Buhârî, Müslim)",
    "Rivayet edilir ki Îsâ aleyhisselâmın önünden bir domuz geçti. “Selâmetle git” dedi. “Ey Rûhullah, bunu bir domuza mı söylüyorsun?” dediler. “Dilimi kötülüğe alıştırmaktan hoşlanmam” dedi.",
    "Hz. Ömer şöyle demiştir: “İyilik kolay bir şeydir: güler bir yüz ve yumuşak bir söz.” Hakîmlerden biri de şöyle demiştir: “Yumuşak söz, uzuvlarda gizlenmiş kinleri yıkar.” Bunların hepsi güzel sözün faziletidir. Husûmet, münakaşa, tartışma ve inat ise bunun zıddıdır: Hoşa gitmeyen, ürküten, kalbi inciten, hayatı zehir eden, öfkeyi kabartan ve göğsü daraltan sözdür. Lütfu ve keremiyle Allah’tan güzel muvaffakiyet dileriz."
  ], "aciklama": [
    "Gazâlî dersi bir müjdeyle bitiriyor: Münakaşanın zıddı güzel sözdür ve güzel söz cennetin kapısıdır. Hem de dışı içinden görünen, şeffaf köşklerin.",
    "“Güzel söz sadakadır” hadisi, fakirin de zenginin de verebileceği bir sadakayı gösteriyor. Cebimizde para olmayabilir; ama dilimizde her zaman güzel bir söz vardır.",
    "Îsâ aleyhisselâmın sözü çok derin: “Dilimi kötülüğe alıştırmaktan hoşlanmam.” Yani dil bir kas gibidir; neye alıştırırsak onu yapar. Bir domuza bile kötü söz söylemeyen, insanlara hiç söylemez.",
    "Hz. Ömer’in tarifi de ne kadar sade: İyilik zor değil; güler bir yüz ve yumuşak bir söz."
  ], "ornek": [
    "Market kasasında yorgun bir kasiyer. Herkes poşetini alıp sessizce gidiyor. Biri “Kolay gelsin, Allah yardımcın olsun” diyor. Kasiyerin yüzü bir anda aydınlanıyor. Bir kuruş harcanmadı, ama hadisin müjdelediği sadaka verildi.",
    "Bir babanın her sabah okula giden çocuğuna “Allah’a emanet ol, aslanım” demesi. Çocuk o cümleyi belki yıllar sonra, kendi çocuğuna söylerken hatırlayacak. Güzel söz, kinleri yıkar; güzel söz, nesiller boyu da yaşar."
  ]}
 ],
 "sorular": [
  "Son zamanlarda haklı olduğun hâlde münakaşayı bıraktığın bir an oldu mu? Bırakamadığın bir anı düşün: Bırakmış olsaydın ne kaybederdin, ne kazanırdın?",
  "Gazâlî’nin cidâl alameti: Doğruyu başkası söyleyince hoşuna gidiyor mu? Kendinde bunu fark ettiğin bir an hatırla.",
  "Bu hafta kime “güzel söz sadakası” verebilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Bakara, 83; Nisâ, 86.',
  'Hadisler: “Haklı olduğu hâlde münakaşayı bırakana cennetin kenarında bir köşk…”: Ebû Dâvûd, Edeb. “Hidayete erdikten sonra sapan hiçbir kavim yoktur ki…”: Tirmizî, Tefsîr; İbn Mâce, Mukaddime. “Allah’ın en sevmediği kimse inatçı ve kavgacı olandır”: Buhârî, Mezâlim; Müslim, İlim. “Bâtıl olduğunu bildiği hâlde bir husûmete giren…”: Ebû Dâvûd, Akdiye. Şeffaf köşkler: Tirmizî, Birr. “Güzel söz sadakadır”: Buhârî, Edeb; Müslim, Zekât. “Yarım hurmayla da olsa…”: Buhârî, Zekât; Müslim, Zekât.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Kardeşinle münakaşa etme, şakalaşma…”; “Münakaşayı bırakın, onun hikmeti anlaşılmaz”; Ümmü Seleme rivayeti; “Kul münakaşayı bırakmadıkça imanın hakikatine eremez”; altı haslet rivayeti; “Her kavganın keffâreti iki rekâttır”; “Dilini kıble ehlinden tutana Allah rahmet etsin”; “Cenneti güzel söz ve yemek yedirmek kazandırır”) metne alınmadı.'
 ]
}

# ------------------------------------------------------------------
D4 = {
 "id": "dilin-afetleri-4",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 4: Yapmacık Konuşma ve Kötü Söz",
 "ozet": "Altıncı ve yedinci âfet: Konuşmayı süslemek için zorlamak, ağız doldurarak kafiyeli konuşmak; sonra çirkin söz, sövmek ve hayâsız dil. Edepli konuşmanın inceliği ve “Sana ayıbını söyleyene, onun ayıbını söyleme.”",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "سِبَابُ الْمُسْلِمِ فُسُوقٌ وَقِتَالُهُ كُفْرٌ": "Sibâbü’l-müslimi fusûkun ve kitâluhû küfr."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste münakaşa ve husûmeti okuduk. Bu derste iki âfet daha var ve ikisi de sözün nasıl söylendiğiyle ilgili.",
    "Altıncı âfet, konuşmada yapmacıklıktır: Sözü süslemek için zorlamak, ağız doldurarak, kafiyeli cümlelerle, kendini beğendirmek için konuşmak. Yedinci âfet ise kötü sözdür: çirkin kelimeler, sövmek ve hayâsız bir dil.",
    "Gazâlî bize bir edep de öğretecek: Utanılacak şeyleri nasıl ince bir dille söyleriz? Ve bir ölçü: Biri sana sövdüğünde ne yapmalısın?"
  ]},
  {"baslik": "Ağız doldurarak konuşmak", "sayfa": 119, "metin": [
    "Altıncı âfet, konuşmada derinlik taslamaktır: ağzı yaya yaya konuşmak, zorlama kafiyeler ve süslü sözler peşinde koşmak, kendini hatip sanan, fasih görünmeye çalışan kimselerin âdeti olan girizgâhlar ve uzun uzun önsözlerle sözü yapmacık hâle getirmek. Bunların hepsi kötülenmiş yapmacıklıktan ve Allah’ın sevmediği zorlamadan sayılır.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Bana en sevimsiz olanınız ve kıyamet günü meclis bakımından bana en uzak olanınız; geveze olanlar, ağzını yaya yaya konuşanlar ve kendini beğenip sözü uzatanlardır.” (Tirmizî)",
    "Yine üç kere şöyle buyurmuştur: “Aşırı gidenler helâk oldu.” (Müslim)",
    "Bir başka hadiste de şöyle buyurmuştur: “Allah, sığırın otu diliyle dolaması gibi diliyle sözü dolayan belagatçi adamdan hoşlanmaz.” (Ebû Dâvûd, Tirmizî)"
  ], "aciklama": [
    "Gazâlî’nin anlattığı insanı hepimiz tanırız: Basit bir şeyi anlatırken bile süslü, ağır, ağız dolduran kelimeler kullanır. Maksadı anlatmak değil, beğenilmektir.",
    "Hadisteki üç kelime bunun çeşitlerini sayar: “Sersâr”, durmadan konuşan geveze; “müteşeddık”, ağzını yaya yaya, kendini beğenerek konuşan; “mütefeyhik” ise sözü ağzında evirip çeviren, sanki ağzı sözle dolu kimse.",
    "“Aşırı gidenler helâk oldu” hadisi bu âfetin özüdür: Her işte, sözde de amelde de, ölçüyü aşmak insanı helâke götürür.",
    "Sığır benzetmesi çok canlı: Sığır otu diliyle dolar, yalar, yuvarlar. Bazı insanlar da sözü öyle dolar; söylenecek şey bir kelimeyken onu dilinde evirip çevirir."
  ], "ornek": [
    "Bir düğün davetiyesine yazılmış uzun, ağdalı bir şiir: “Mukadderatın sevk ettiği bu mutena saadet günümüzde…” Oysa söylenecek şey basitti: “Oğlumuzun düğününe bekleriz.”",
    "Bir arkadaşımız bize bir arızayı anlatıyor ama her cümlesinde yabancı, ağır kelimeler kullanıyor. Biz de “Abi, kısaca ne oldu?” diye soruyoruz. Gazâlî’nin dediği gibi, sözün maksadı anlatmaktır; gerisi süstür."
  ]},
  {"baslik": "Hutbede süs, sohbette sadelik", "sayfa": 120, "metin": [
    "Her zorlama kafiye de buna girer. Âdetin sınırını aşan fasihlik gösterisi de öyledir. Günlük konuşmalarda kafiyeye zorlanmak da böyledir.",
    "Resûlullah, bir cenin için diyet hükmü verdiğinde, suçlunun kabilesinden biri kafiyeli bir şekilde itiraz etti: “Ne yemiş ne içmiş, ne bağırmış ne ses çıkarmış; böyle birinin diyeti nasıl ödenir? Bunun kanı heder olur.” Bunun üzerine Efendimiz, “Bedevilerin kafiye yapması gibi mi kafiye yapıyorsun?” buyurdu. (Müslim) Bunu kınadı; çünkü sözde zorlamanın ve yapmacıklığın izi açıktı.",
    "Bilakis insan her şeyde maksadıyla yetinmelidir. Sözün maksadı, anlatmak istediğini anlatmaktır; bunun ötesi kötülenmiş yapmacıklıktır.",
    "Ama hutbelerin ve öğütlerin sözlerini, aşırıya kaçmadan ve garip kelimelere girmeden güzelleştirmek buna dahil değildir. Çünkü onların maksadı kalpleri harekete geçirmek, ona şevk vermek, onu sıkıp açmaktır. Sözün inceliğinin bunda bir tesiri vardır; bu yüzden ona yakışır. Ama ihtiyaçları görmek için yapılan günlük konuşmalara kafiye ve ağız doldurma yakışmaz. Ona yönelten de sadece gösteriş, fasih görünme ve üstünlüğünü göstermek isteğidir."
  ], "aciklama": [
    "Cenin hadisi çok öğretici: Adam haksız bir şeyi savunmak için kafiyeli, etkileyici bir söz bulmuş. Efendimiz onun söz oyununu değil, maksadını gördü. Güzel söz, bâtılı süslemek için kullanılınca çirkinleşir.",
    "Ama Gazâlî bir ayrım da yapıyor: Vaaz ve hutbede sözü güzelleştirmek kötü değildir. Çünkü orada maksat kalbi harekete geçirmektir ve güzel söz kalbe daha çabuk ulaşır. Peygamber Efendimiz de “Sözün bir kısmı büyü gibidir” buyurmuştur. (Buhârî)",
    "Ölçü şudur: Söz bir araçtır. Kalbe ulaşmak için süslenirse güzeldir; kendini göstermek için süslenirse yapmacıktır.",
    "Bu, sohbet veren herkes için önemli bir ölçüdür: Sohbette güzel söz kullanırız; ama arkasından çay içerken herkesle sade, samimi konuşuruz."
  ], "ornek": [
    "Bir hoca vaazda Hz. Hamza’nın şehadetini anlatırken kelimelerini özenle seçer, sesini yükseltip alçaltır; cemaat ağlar. Bu güzeldir. Aynı hoca vaazdan sonra kapıda bir amcaya “Nasılsın?” diye soracakken yine aynı ağır kelimelerle konuşsa tuhaf olur.",
    "Bir genç sosyal medyada her paylaşımına ağır, şiirsel cümleler yazıyor. Ama annesine telefonda iki kelime “Nasılsın anne?” demeyi unutuyor. Sözün süsü değil, sahibine ulaşması önemlidir."
  ]},
  {"baslik": "Yedinci âfet: Kötü söz", "sayfa": 120, "metin": [
    "Yedinci âfet çirkin söz, sövmek ve hayâsız dildir. Bu kötülenmiş ve yasaklanmıştır; kaynağı ise kalbin kötülüğü ve alçaklıktır.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Mü’min, ta‘neden (kusur bulup sataşan), lanet eden, çirkin söz söyleyen ve hayâsız konuşan biri değildir.” (Tirmizî)",
    "Bir gün Yahudilerden bir grup Efendimiz’in yanına gelip selâm yerine “Ölüm senin üzerine olsun” dediler. Hz. Âişe öfkelenip onlara sert sözlerle karşılık verdi. Efendimiz şöyle buyurdu: “Yavaş ol ey Âişe! Allah, çirkin sözü ve çirkin söz söylemeyi sevmez.” (Buhârî, Müslim)",
    "Câbir b. Semüre şöyle anlatır: Efendimiz’in yanında oturuyordum, babam da önümdeydi. Şöyle buyurdu: “Çirkin söz ve çirkin söz söylemeye çalışmak İslâm’dan hiçbir şey değildir. İnsanların İslâm bakımından en güzeli, ahlâkı en güzel olanıdır.” (Ahmed b. Hanbel)",
    "Ahnef b. Kays şöyle demiştir: “Size hastalıkların en kötüsünü haber vereyim mi? Kaba dil ve alçak ahlâk.”"
  ], "aciklama": [
    "Gazâlî çirkin sözün kaynağını iki kelimeyle söylüyor: hubs ve lüm, yani kalbin kirliliği ve alçaklık. Ağızdan çıkan çirkin söz, kalpteki kirin dışa taşmasıdır.",
    "Hz. Âişe hadisi çok önemli bir ders veriyor: Karşı taraf çirkin bir söz söylese bile, Efendimiz çirkinliğe çirkinlikle cevap verilmesini istemedi. Haklı olmak, kaba olmayı haklı çıkarmaz.",
    "Câbir hadisindeki ölçü de çok güzel: Kimin İslâm’ı daha güzel? Ahlâkı daha güzel olanın. Yani İslâm’ın güzelliği önce dilde görünür.",
    "Peygamber Efendimiz bir başka hadiste de şöyle buyurmuştur: “Hayâ imandandır, iman cennettedir. Kaba söz ise katılıktandır, katılık da ateştedir.” (Tirmizî)"
  ], "ornek": [
    "Futbol maçında tribünlerden yükselen küfürler… Bir baba oğlunu maça götürüyor ve çocuk ilk kez o kelimeleri orada duyuyor. Eve dönünce, oyun oynarken o kelimeleri tekrarlıyor. Çirkin söz bulaşıcıdır.",
    "Bir arkadaşımız sinirlenince ağzından çıkanı bilmiyor; sonra hemen “Kusura bakma, ağzımdan kaçtı” diyor. Ama Gazâlî’nin dediği gibi, ağızdan kaçan şey, kalbin içinde olan şeydir. Kalbi temizlemeden dil temizlenmez."
  ]},
  {"baslik": "Edepli konuşmanın inceliği", "sayfa": 121, "metin": [
    "Çirkin sözün tarifi ve hakikati şudur: Çirkin görülen şeyleri açık kelimelerle ifade etmek. Bunun çoğu, karı koca münasebeti ve onunla ilgili konularda olur. Fesat ehlinin bunun için kullandığı açık, çirkin ifadeler vardır. Salih insanlar ise bunlardan sakınır; onları kinayeyle anlatır, onlara yakın ve onlarla ilgili şeylerle işaret ederler.",
    "İbn Abbâs şöyle demiştir: “Allah hayâ sahibidir, kerîmdir; affeder ve kinayeyle konuşur. Karı koca birleşmesini ‘dokunmak’ kelimesiyle anlatmıştır.”",
    "Bu sadece bu konuya mahsus değildir. Tuvalet ihtiyacını da açık kelimeler yerine “ihtiyacını gidermek” gibi bir ifadeyle anlatmak daha iyidir. Gizlenen ve utanılan her şeyin açık adını anmamak gerekir; bu da çirkin sözdendir.",
    "Hanımlardan bahsederken de kinaye âdet olarak güzel görülür. “Hanımın şöyle dedi” denmez; “evden şöyle denildi”, “perde arkasından söylendi” ya da “çocukların annesi şöyle dedi” denir. Utanılacak bir hastalığı olan kişinin hastalığı da açık adıyla değil, “şikâyet ettiği rahatsızlık” gibi bir ifadeyle anılır.",
    "Alâ b. Hârûn şöyle anlatır: Ömer b. Abdülazîz sözüne çok dikkat ederdi. Koltuğunun altında bir çıban çıkmıştı. Ne diyeceğini görmek için yanına gidip “Nereden çıktı?” diye sorduk. “Elin iç tarafından” dedi."
  ], "aciklama": [
    "Bu bölüm bize bir dil terbiyesi öğretiyor: Her şeyin bir söyleniş şekli vardır. Kur’ân bile mahrem konuları “dokunmak”, “yaklaşmak”, “perde” gibi kinayelerle anlatır. Bu, Kur’ân’ın edebidir ve biz de bu edebi öğrenmeliyiz.",
    "Gazâlî’nin hanımlarla ilgili örneği kendi kültürünün inceliğini gösteriyor. Bizim kültürümüzde de “Hanım nasıl?” yerine “Evdekiler nasıl?”, “Çocukların annesi nasıl?” demek böyle bir edebin devamıdır.",
    "Ömer b. Abdülazîz’in cevabı ise tam bir zarafet: “Koltuk altı” demek bile ona kaba gelmiş; “elin iç tarafı” demiş. Bir halifenin, bir çıban için bile kelime seçmesi…",
    "Çirkin sözün iki sebebi var: Ya birine eziyet etmek istemek ya da fâsıklarla, kötü dilli insanlarla düşüp kalkmaktan gelen bir alışkanlık. İkincisi bize çevremizi seçmenin önemini hatırlatıyor."
  ], "ornek": [
    "Bir doktor hastasına zor bir teşhisi anlatırken kelimelerini seçer. Aynı bilgiyi kaba bir şekilde de söyleyebilir; ama iyi doktor, hastanın utanacağı bir şeyi en ince dille söyler.",
    "Çocuklarımız okulda duydukları bir kelimeyi eve getirir. Kızmak yerine “Oğlum, biz bunu böyle söylemeyiz; bunun güzel bir adı var” demek, Gazâlî’nin anlattığı edebi çocuğa öğretmenin ilk adımıdır."
  ]},
  {"baslik": "Sana sövene ne yapmalı?", "sayfa": 121, "metin": [
    "Bir bedevi Resûlullah’a “Bana öğüt ver” dedi. Efendimiz şöyle buyurdu: “Hiç kimseye sövme. Biri sende bildiği bir şeyle seni ayıplarsa, sen de onda bildiğin bir şeyle onu ayıplama. Onun vebali ona, sevabı sana olur.” Adam şöyle der: “Ondan sonra hiçbir şeye sövmedim.” (Ebû Dâvûd)",
    "İyâz b. Himâr şöyle anlatır: “Ya Resûlallah, kavmimden benden aşağı olan biri bana sövüyor; ondan intikam almamda bir sakınca var mı?” dedim. Şöyle buyurdu: “Birbirine söven iki kişi, birbirine karşı yalan söyleyip atışan iki şeytandır.” (Ahmed b. Hanbel)",
    "Peygamber Efendimiz şöyle buyurmuştur:",
    "سِبَابُ الْمُسْلِمِ فُسُوقٌ وَقِتَالُهُ كُفْرٌ ((“Müslümana sövmek fâsıklık, onunla savaşmak küfürdür.” Buhârî, Müslim))",
    "Yine şöyle buyurmuştur: “Birbirine sövenlerin söylediklerinin günahı, mazlum haddi aşmadıkça, önce başlayanadır.” (Müslim)",
    "Efendimiz büyük günahları sayarken şöyle buyurdu: “Büyük günahların en büyüklerinden biri, kişinin anne babasına sövmesidir.” “Ya Resûlallah, insan anne babasına nasıl söver?” dediler. “Birinin babasına söver; o da onun babasına söver. Onun annesine söver; o da onun annesine söver” buyurdu. (Buhârî, Müslim)"
  ], "aciklama": [
    "Bedeviye verilen öğüt çok derin: Biri senin gerçek bir ayıbını yüzüne vursa bile, sen de onun ayıbını söyleme. Neden? Çünkü onun söylediği günah ona kalır, senin sabrının sevabı sana kalır. Bir an susmak, iki hesabı birden değiştiriyor.",
    "İyâz’ın sorusu çok insanî: “Benden aşağı biri bana sövüyor, ben de karşılık versem?” Efendimiz’in cevabı sarsıcı: “Sövüşen iki kişi, iki şeytandır.” Yani karşılık verdiğin anda o seviyeye inmiş olursun.",
    "“Günahı önce başlayanadır” hadisi bir adalet ölçüsü de getiriyor: Mazlum karşılık verebilir; ama haddi aşmadıkça. Söylenenin misliyle, yalana ve hakarete kaçmadan. Ama bedeviye verilen öğüt, bunun da ötesini gösteriyor: hiç karşılık vermemek.",
    "Anne baba hadisi bugün sokakta, sahada, ekranda en çok işlenen büyük günahlardan birini anlatıyor: Birinin annesine, babasına sövmek. Hadis, bunun aslında kendi anne babana sövmek olduğunu söylüyor."
  ], "ornek": [
    "Bir halı sahada iki genç tartışıyor; biri öbürünün annesine bir laf ediyor. Saniyeler içinde öbürü de aynısını yapıyor. İkisi de farkında değil; hadise göre ikisi de kendi annesine sövdürmüş oldu.",
    "İş yerinde bir arkadaşımız bize herkesin önünde bir hatamızı yüzümüze vuruyor. Bizim de onun bir hatasını biliyoruz. Söylemek çok kolay. Ama bedeviye verilen öğüdü hatırlarsak: Susarız, vebal ona kalır, sabrın sevabı bize. Akşam eve dönerken içimiz rahattır."
  ]}
 ],
 "sorular": [
  "Gündelik konuşmanda, sadece beğenilmek için kullandığın süslü sözler var mı? Bu hafta onları sadeleştirmeyi dene.",
  "Utanılacak bir konuyu çocuğuna ya da bir yakınına edepli bir dille nasıl anlatırsın? Bir örnek düşün.",
  "Biri sana haksız bir söz söylediğinde ilk tepkin ne oluyor? Bedeviye verilen öğüdü hayatında nasıl uygulayabilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Hadisler: “Bana en sevimsiz olanınız… geveze olanlar…”: Tirmizî, Birr. “Aşırı gidenler helâk oldu”: Müslim, İlim. “Allah, sığırın otu dolaması gibi…”: Ebû Dâvûd, Edeb; Tirmizî, Edeb. Cenin hadisi, “Bedevilerin kafiye yapması gibi mi…”: Müslim, Kasâme. “Sözün bir kısmı büyü gibidir”: Buhârî, Nikâh. “Mü’min ta‘neden, lanet eden… değildir”: Tirmizî, Birr. “Yavaş ol ey Âişe…”: Buhârî, Edeb; Müslim, Selâm. “Çirkin söz İslâm’dan değildir…”: Ahmed b. Hanbel, Müsned. “Hayâ imandandır…”: Tirmizî, Birr. Bedeviye öğüt: Ebû Dâvûd, Libâs. “Birbirine söven iki kişi iki şeytandır”: Ahmed b. Hanbel, Müsned. “Müslümana sövmek fâsıklıktır”: Buhârî, Îmân; Müslim, Îmân. “Günahı önce başlayanadır”: Müslim, Birr. Anne babaya sövmek: Buhârî, Edeb; Müslim, Îmân.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Ben ve ümmetimin takvalıları zorlamadan uzağız”; Hz. Fâtıma rivayeti; “Cennet her çirkin söz söyleyene haramdır”; çirkin sözün kişileştirilmesi; Bedir maktulleri hakkındaki rivayet) metne alınmadı.'
 ]
}

# ------------------------------------------------------------------
D5 = {
 "id": "dilin-afetleri-5",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Dilin Âfetleri 5: Lanet Etmek",
 "ozet": "Sekizinci âfet: Bir hayvana, bir eşyaya ya da bir insana lanet etmek. Lanetlenen deve, “Ona lanet etmeyin, o Allah’ı ve Resûlünü seviyor”, Vahşî’nin tövbesi ve İbn Avn’ın amel defteri.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "لَا يَنْبَغِي لِصِدِّيقٍ أَنْ يَكُونَ لَعَّانًا": "Lâ yenbağî li-sıddîkın en yekûne la‘‘ânâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste kötü sözü ve sövmeyi okuduk. Bu derste onun daha ağır bir şeklini okuyacağız: lanet etmek.",
    "Lanet, Allah’ın rahmetinden kovulmasını istemektir. Bunu bir hayvana, bir eşyaya ya da bir insana söylemek dilimize çok kolay gelir. “Allah kahretsin”, “Allah’ın belası” gibi sözler günlük hayatta sık duyulur.",
    "Gazâlî önce lanetin kötülüğünü anlatacak, sonra hangi lanetin caiz olduğunu, hangisinin tehlikeli olduğunu tek tek ayıracak. Sonra da bize ölülere dil uzatmamayı ve beddua etmenin inceliğini öğretecek."
  ]},
  {"baslik": "Lanetlenen deve", "sayfa": 122, "metin": [
    "Sekizinci âfet lanet etmektir. Bu bir hayvana, bir cansız varlığa ya da bir insana olur ve hepsi kötülenmiştir.",
    "Peygamber Efendimiz şöyle buyurmuştur: “Mü’min çok lanet eden biri olmaz.” (Tirmizî) “Birbirinize Allah’ın lanetiyle, O’nun gazabıyla ve cehennemle beddua etmeyin.” (Ebû Dâvûd, Tirmizî)",
    "İmrân b. Husayn şöyle anlatır: Resûlullah bir yolculuktaydı. Ensâr’dan bir kadın devesinin üzerindeydi. Devesi onu bıktırınca ona lanet etti. Efendimiz bunu duydu ve “Üzerindekileri alın ve onu bırakın; çünkü o lanetlenmiştir” buyurdu. İmrân şöyle der: “O deveyi hâlâ insanların arasında yürürken görür gibiyim; kimse ona ilişmiyordu.” (Müslim)",
    "Ebû Hureyre’nin rivayet ettiğine göre Efendimiz şöyle buyurmuştur:",
    "لَا يَنْبَغِي لِصِدِّيقٍ أَنْ يَكُونَ لَعَّانًا ((“Bir sıddîkın çok lanet eden biri olması yakışmaz.” Müslim))",
    "Ebu’d-Derdâ’nın rivayetine göre de şöyle buyurmuştur: “Çok lanet edenler kıyamet günü ne şefaatçi olurlar ne de şahit.” (Müslim)"
  ], "aciklama": [
    "Deve hadisi çok sarsıcı. Kadın bir anlık öfkeyle devesine lanet ediyor. Efendimiz onu cezalandırmak için değil, lanetin ne kadar ağır bir söz olduğunu öğretmek için o deveyi kafileden çıkartıyor. Lanet edilen şey, artık onlarla birlikte yürümüyor.",
    "Bu hadisten sonra o kadın ve bütün sahabe, bir daha bir hayvana lanet etmenin ne demek olduğunu unutmamışlardır. Bazen bir ders, bir uygulamayla ömür boyu hatırlanır.",
    "“Bir sıddîkın çok lanet eden biri olması yakışmaz” hadisi de ölçüyü veriyor: Doğruluk ve sadakat yolunda olan, dilini lanete alıştırmaz.",
    "Son hadis ise korkutucu bir haber veriyor: Çok lanet eden, kıyamet günü ne başkasına şefaat edebilir ne de şahitlik yapabilir. Dilini lanete harcayan, o günün en kıymetli makamlarından mahrum kalır."
  ], "ornek": [
    "Arabası çalışmayınca “Allah kahretsin bu arabayı!” diyen biri… Telefonu donunca “Allah’ın belası!” diyen bir başkası… Bu sözler dilimizde o kadar sıradan hâle geldi ki çoğu zaman ne söylediğimizi bile düşünmüyoruz. Deve hadisi, bu sıradan sözün aslında ne kadar ağır olduğunu hatırlatıyor.",
    "Bir anne, çocuğu yaramazlık yapınca sinirle “Allah seni…” diye başlayan bir cümle kuruyor. Sonra hemen pişman oluyor. Annelerin bedduası tutar derler; o yüzden annelerin dili, en çok duanın dili olmalı."
  ]},
  {"baslik": "Kime lanet edilebilir?", "sayfa": 122, "metin": [
    "Lanet, Allah’tan uzaklaştırmak ve kovmak demektir. Bu, ancak insanı Allah’tan uzaklaştıran bir sıfatla nitelenmiş kimse için caizdir; bu sıfat da küfür ve zulümdür. Mesela “Allah’ın laneti zalimlerin ve kâfirlerin üzerine olsun” demek gibi. Bu konuda şeriatın lafzına uymak gerekir. Çünkü lanette büyük bir tehlike vardır: Lanet eden, Allah’ın o kişiyi uzaklaştırdığına dair bir hüküm vermiş olur. Bu ise bir gayptır; onu Allah’tan başkası bilemez.",
    "Lanetin üç derecesi vardır. Birincisi genel bir vasıfla lanettir: “Allah’ın laneti kâfirlere, fâsıklara olsun” demek gibi. İkincisi daha özel vasıflarla lanettir: “Allah’ın laneti zinâ edenlere, zalimlere, faiz yiyenlere olsun” demek gibi. Bunların hepsi caizdir.",
    "Üçüncüsü belirli bir kişiye lanettir ve bunda büyük tehlike vardır. Şeriatla laneti sabit olan kimseye lanet etmek caizdir; “Firavun’a Allah lanet etsin”, “Ebû Cehil’e Allah lanet etsin” demek gibi. Çünkü bunların küfür üzere öldüğü şeriatla bilinmektedir. Ama zamanımızdaki belirli bir kişiye, mesela bir gayrimüslime “Allah ona lanet etsin” demekte tehlike vardır. Çünkü belki Müslüman olur ve Allah katında yakınlardan biri olarak ölür. O hâlde onun lanetlenmiş olduğuna nasıl hüküm verilir?",
    "Lanet etmemekte ise hiçbir tehlike yoktur."
  ], "aciklama": [
    "Gazâlî burada çok ince bir ilim yapıyor. Lanetin özü şu: “Allah’ım, onu rahmetinden kov.” Bunu belirli bir kişi için söylemek, onun sonunu bildiğimizi iddia etmek demektir. Hâlbuki kimin nasıl öleceğini Allah’tan başkası bilmez.",
    "Bu yüzden genel lanet caizdir: “Zalimlere lanet olsun.” Çünkü bu bir sıfatı lanetler. Ama “Falan kişiye lanet olsun” demek, o kişinin ömrünün sonuna dair bir hüküm vermek olur.",
    "En önemli cümle ise sondaki: “Lanet etmemekte hiçbir tehlike yoktur.” Yani lanet etmezsek hiçbir şey kaybetmeyiz; ama yanlış yere lanet edersek büyük bir şey kaybedebiliriz. Akıllı insan, tehlikesiz yolu seçer.",
    "Bu, bir kötülüğe kötü dememek demek değildir. Zulmü zulüm olarak, haramı haram olarak söyleriz. Ama belirli bir insanın ebedî akıbetine hüküm vermeyiz."
  ], "ornek": [
    "Haberlerde bir zalimin yaptıklarını izliyoruz ve içimiz yanıyor. “Allah zalimlerin belasını versin” demek bir duadır ve caizdir. Ama bir ismi anıp onun ebedî akıbetine hüküm vermek, bizim bilmediğimiz bir şeye girmektir.",
    "Bir zamanlar içki içen, kumar oynayan bir komşumuz vardı; hepimiz ondan şikâyet ederdik. Yıllar sonra onu sabah namazında ilk safta gördük. O gün, onun hakkında söylediğimiz her sert sözü hatırlayıp utandık."
  ]},
  {"baslik": "“Ona lanet etmeyin”", "sayfa": 123, "metin": [
    "Peygamber Efendimiz’e Allah, kimlerin küfür üzere öleceğini bildirebilirdi. Bu yüzden bazı kimseleri adıyla lanetledi. Kureyş’e beddua ederken “Allah’ım, Ebû Cehil b. Hişâm’ı, Utbe b. Rebîa’yı sana havale ediyorum” derdi. (Buhârî, Müslim) Bunlar küfür üzere öldürüldüler.",
    "Akıbetini bilmediği kimselere ise lanet etmesi yasaklandı. Bir ay boyunca kunut duasında bazı kabilelere beddua ettiğinde şu âyet indi: “O işte senin yapacağın bir şey yok. Allah ya onların tövbesini kabul eder ya da onlara azap eder; çünkü onlar zalimdirler.” (Âl-i İmrân, 128) (Buhârî) Yani belki Müslüman olurlar; onların lanetlenmiş olduğunu nereden bilebilirsin?",
    "Hz. Ömer şöyle anlatır: Efendimiz’in zamanında adı Abdullah olan, lakabı “Himâr” olan bir adam vardı. Efendimiz’i güldürürdü. İçki içtiği için Efendimiz ona birkaç kez had vurdurmuştu. Bir gün yine getirildi ve yine sopa vuruldu. Oradakilerden biri, “Allah’ım ona lanet et! Ne kadar çok getiriliyor!” dedi. Efendimiz şöyle buyurdu: “Ona lanet etmeyin. Vallahi ben onun ancak Allah’ı ve Resûlünü sevdiğini biliyorum.” (Buhârî)",
    "Bir başka rivayette de şöyle buyurmuştur: “Kardeşinizin aleyhine şeytana yardımcı olmayın.” (Buhârî)",
    "Bu da belirli bir fâsıka lanet etmenin caiz olmadığını gösterir. Kısacası belirli kişilere lanet etmekte tehlike vardır, ondan sakınmak gerekir. İblîs’e lanet etmeyi bile terk etmekte bir tehlike yoktur; başkası hiç değil."
  ], "aciklama": [
    "Abdullah “Himâr”ın hikâyesi bu dersin kalbi. Bir sahabî, defalarca içki içip ceza alıyor. Bir başkası ona lanet ediyor. Efendimiz ise onu savunuyor: “O Allah’ı ve Resûlünü seviyor.” Günah işleyen bir mü’min, günahı yüzünden imandan ve sevgiden çıkmış olmaz.",
    "“Kardeşinizin aleyhine şeytana yardımcı olmayın” sözü çok derin: Günah işleyen kardeşine lanet eden, onu Allah’ın rahmetinden ümitsiz bırakmaya çalışan şeytana yardım etmiş olur. Hâlbuki ona dua etmek, tövbe kapısını açmasına yardım eder.",
    "Âl-i İmrân âyeti de çok öğretici: Peygamber Efendimiz bile, akıbetlerini bilmediği insanlar için lanetten men edildi. Nitekim beddua ettiği kabilelerden bazıları sonradan Müslüman oldu.",
    "Gazâlî’nin son cümlesi de çok çarpıcı: “İblîs’e lanet etmeyi bile terk etmekte bir tehlike yoktur.” Yani kıyamet günü kimse bize “Neden falana lanet etmedin?” diye sormayacak. Ama “Neden falana lanet ettin?” diye sorulabilir."
  ], "ornek": [
    "Mahallede sigara ve içkiyle tanınan bir genç var. Cami cemaatinden biri her gördüğünde onu kötülüyor. Bir başkası ise ona selâm veriyor, bayramda elini öpmeye gidiyor. Birkaç yıl sonra o gencin cemaate katıldığını görüyoruz; ilk selâmlaştığı da o selâm veren amca oluyor.",
    "Bir annenin oğlu cezaevinde. Komşular arkasından konuşuyor. Anne ise her gece secdede ağlayıp dua ediyor. Efendimiz’in “Kardeşinizin aleyhine şeytana yardımcı olmayın” sözü, o annenin duasının ne kadar kıymetli olduğunu gösteriyor."
  ]},
  {"baslik": "Kesin bilmeden hüküm verme", "sayfa": 124, "metin": [
    "Kesin bilgi olmadan bir Müslümana fısk ya da küfür isnat edilemez. Peygamber Efendimiz şöyle buyurmuştur: “Bir adam başka birini fâsıklıkla ya da küfürle itham ederse, o kişi öyle değilse bu söz kendisine döner.” (Buhârî)",
    "Yine şöyle buyurmuştur: “Kim kardeşine ‘Ey kâfir!’ derse, bu söz ikisinden birine döner.” (Buhârî, Müslim) Bunun manası, onun Müslüman olduğunu bilerek onu kâfir saymaktır. Eğer bir bid‘at ya da başka bir sebeple kâfir olduğunu zannederse, hata etmiş olur ama kâfir olmaz.",
    "Bir günahı işleyen kişiye de, tövbe etmeden ölmüşse diye kayıt koymadan lanet etmek tehlikelidir. Çünkü o kişi tövbe ederek ölmüş olabilir. Nitekim Hz. Hamza’yı, Efendimiz’in amcasını şehit eden Vahşî, onu kâfirken öldürmüş; sonra hem küfürden hem bu öldürmeden tövbe edip Müslüman olmuştu. (Buhârî)",
    "Bunları, insanların lanette gevşek davrandıkları ve dillerini ona salıverdikleri için anlattık. Mü’min çok lanet eden biri olmaz. O hâlde dilini lanete ancak küfür üzere ölen kimseye ya da belli vasıflarla bilinen topluluklara açmalı, belirli kişilere değil. Allah’ı anmakla meşgul olmak daha iyidir; o da olmazsa susmakta selamet vardır."
  ], "aciklama": [
    "Bu bölüm bugünün dünyası için çok önemli: “Bu kâfir”, “Bu dinden çıktı”, “Bu münafık” gibi hükümleri ne kadar kolay veriyoruz. Hadis açık: Haksız yere söylenen bu söz söyleyene döner.",
    "Gazâlî burada bir incelik de veriyor: Yanlış bir yorumla birini hatalı bilen kişi hata etmiş olur ama kâfir olmaz. Ama birinin Müslüman olduğunu bile bile ona “kâfir” demek, çok büyük bir günahtır.",
    "Vahşî’nin hikâyesi çok etkileyici: Efendimiz’in en sevdiği amcasını şehit eden bu adam, sonra Müslüman oldu. O gün Uhud’da ona lanet eden biri, Allah’ın tövbesini kabul ettiği bir kula lanet etmiş olacaktı. Kimin kalbinin nereye döneceğini bilemeyiz.",
    "Son cümle bu dersin özü: Önce Allah’ı anmak. O olmazsa susmak. Lanete ise hiç gerek yok."
  ], "ornek": [
    "Sosyal medyada bir paylaşım yüzünden binlerce kişi birine “dinsiz”, “kâfir” diye yorum yazıyor. Belki o kişi bir cümlesinde hata etti; ama kalbini, imanını, son nefesini kimse bilmiyor. Hadise göre o sözlerin her biri sahibine dönebilir.",
    "Babasıyla yıllardır küs olan bir genç, babasının arkasından ağır sözler söylerdi. Babası vefat ettiğinde, son günlerinde Kur’ân dinlediğini, “Oğlum hakkını helal etsin” dediğini öğrendi. O gün bir insanın son hâlini bilmeden hüküm vermenin ne demek olduğunu anladı."
  ]},
  {"baslik": "Ölülere dil uzatmamak", "sayfa": 124, "metin": [
    "Mesrûk şöyle anlatır: Hz. Âişe’nin yanına girdim. “Falan ne yaptı, Allah ona lanet etsin” dedi. “Vefat etti” dedim. “Allah ona rahmet etsin” dedi. “Bu nasıl oluyor?” dedim. Şöyle dedi: Resûlullah buyurdu ki: “Ölülere sövmeyin. Çünkü onlar, önden gönderdiklerine kavuştular.” (Buhârî)",
    "Peygamber Efendimiz şöyle de buyurmuştur: “Ölülere sövüp de dirileri incitmeyin.” (Tirmizî)",
    "Mekkî b. İbrâhim şöyle anlatır: İbn Avn’ın yanındaydık. Bilâl b. Ebî Bürde’yi anıp ona lanet etmeye, onu kötülemeye başladılar. İbn Avn ise susuyordu. “Ey İbn Avn! Biz onu, sana yaptıkları yüzünden anıyoruz” dediler. Şöyle dedi: “Kıyamet günü amel defterimden iki kelime çıkacak: ‘Lâ ilâhe illallah’ ve ‘Allah falana lanet etsin.’ Defterimden ‘Lâ ilâhe illallah’ çıkması bana, ‘Allah falana lanet etsin’ çıkmasından daha sevimlidir.”",
    "Peygamber Efendimiz şöyle buyurmuştur: “Bir mü’mine lanet etmek, onu öldürmek gibidir.” (Buhârî, Müslim)"
  ], "aciklama": [
    "Hz. Âişe’nin tavrı ne kadar güzel: Bir anlık öfkeyle “Allah lanet etsin” diyor, ama o kişinin öldüğünü duyunca hemen “Allah rahmet etsin” diyor ve hadisi hatırlıyor. Ölen, artık hesabını verdiği yere gitmiştir; bize düşen, onun hakkında hayırla konuşmaktır.",
    "“Dirileri incitmeyin” hadisi de çok insanî: Bir ölünün arkasından kötü konuşmak, onun çocuklarını, eşini, annesini incitir. O ölü belki kötü biriydi; ama onun arkasında hâlâ sevenleri vardır.",
    "İbn Avn’ın sözü bu dersin en güzel cümlelerinden biri: Hakkını yiyen, ona zulmeden birinin arkasından bile lanet etmiyor. Çünkü kıyamet günü defterini düşünüyor: O defterden ne çıksın istiyorsun? “Lâ ilâhe illallah” mı, “Allah falana lanet etsin” mi?",
    "Son hadis ise lanetin ağırlığını özetliyor: Bir mü’mine lanet etmek, onu öldürmek gibidir. Çünkü lanet, onu Allah’ın rahmetinden koparmayı istemektir; bu da manevî bir öldürmedir."
  ], "ornek": [
    "Bir cenaze evinde, ölen kişinin hayattayken yaptığı bir hatayı konuşmaya başlayan biri. Hemen yanında oturan oğlu başını eğiyor. Hadis tam bu anı anlatıyor: “Ölülere sövüp dirileri incitmeyin.”",
    "Bize haksızlık eden eski bir patron, ortak ya da akraba… Yıllar sonra adı geçince içimizden bir şeyler kabarıyor. İbn Avn gibi düşünelim: Kıyamet günü defterimizde onun adının yanında bir lanet mi olsun, yoksa bir “Lâ ilâhe illallah” mı?"
  ]},
  {"baslik": "Beddua da lanete yakındır", "sayfa": 125, "metin": [
    "Lanete yakın olan bir şey de bir insana kötülükle beddua etmektir; hatta zalime beddua etmek bile. Mesela birinin “Allah ona sağlık vermesin”, “Allah onu selamete erdirmesin” demesi gibi. Bu da kötülenmiştir.",
    "Allah’ı anmakla meşgul olmak daha iyidir; o da olmazsa susmakta selamet vardır."
  ], "aciklama": [
    "Gazâlî’nin bu son uyarısı çok ince. Zulme uğrayan bir insanın beddua etmesi anlaşılır bir şeydir; Peygamber Efendimiz “Mazlumun bedduasından sakın; çünkü onunla Allah arasında perde yoktur” buyurmuştur. (Buhârî, Müslim) Ama bedduada ölçüyü kaçırmak, mazlumu da haksız duruma düşürebilir. Gazâlî bu konuda, mazlumun bedduasında haddi aşınca kıyamette kendisinin borçlu kalacağına dair bir rivayet de nakleder; senedi zayıf olduğu için onu metne almadık.",
    "Zalim birinin cezasını Allah’a bırakmak, en büyük güvencedir. Çünkü Allah hiç kimseye haksızlık etmez; zalimin hakkından da mazlumun hakkından da en adil şekilde gelir.",
    "Bunun yerine duanın en güzeli şudur: “Allah’ım, ona hidayet ver; beni de onun şerrinden koru.” Bu dua hem zalimin değişmesine kapı açar hem de mazlumun kalbini kinden temizler.",
    "Dilin âfetlerinde ilerledikçe Gazâlî’nin hep aynı yere döndüğünü görüyoruz: Allah’ı anmak, o olmazsa susmak. Bu dersin de son cümlesi bu."
  ], "ornek": [
    "Bir kadın, kendisini aldatan eşinden ayrılmış. Yıllarca her gece ona beddua etmiş. Bir gün bir hoca ona şöyle demiş: “Kızım, bedduan onu değiştirmedi ama seni yaktı. Onu Allah’a bırak, kendi kalbini kurtar.” O günden sonra bedduayı bırakıp kendi hayatına dua etmeye başlamış; yüzü bile değişmiş.",
    "Trafikte biri önümüze kırıyor. Ağzımızdan hemen “Allah belanı versin!” çıkıyor. Oysa “Allah hidayet versin, acelesi vardır belki” demek hem kalbimizi rahatlatır hem de dilimizi bir lanetten kurtarır."
  ]}
 ],
 "sorular": [
  "Günlük hayatta bir eşyaya, bir hayvana ya da bir duruma “Allah kahretsin”, “Allah’ın belası” gibi sözler söylediğin oluyor mu? Bu hafta yerine ne söyleyebilirsin?",
  "Abdullah “Himâr”ın hikâyesi: Günah işleyen birine karşı ilk tepkin lanet mi, dua mı? Kimin için bu hafta dua edebilirsin?",
  "İbn Avn’ın sorusunu kendine sor: Amel defterinden en çok hangi cümlenin çıkmasını isterdin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyet: Âl-i İmrân, 128.',
  'Hadisler: “Mü’min çok lanet eden biri olmaz”: Tirmizî, Birr. “Birbirinize Allah’ın lanetiyle… beddua etmeyin”: Ebû Dâvûd, Edeb; Tirmizî, Birr. Lanetlenen deve (İmrân b. Husayn): Müslim, Birr. “Bir sıddîkın çok lanet eden biri olması yakışmaz”: Müslim, Birr. “Çok lanet edenler şefaatçi ve şahit olmazlar”: Müslim, Birr. “Allah’ım, Ebû Cehil’i… sana havale ediyorum”: Buhârî, Vudû; Müslim, Cihâd. Kunut ve Âl-i İmrân 128: Buhârî, Megâzî. Abdullah “Himâr”: Buhârî, Hudûd. “Kardeşinizin aleyhine şeytana yardımcı olmayın”: Buhârî, Hudûd. Fâsıklık ve küfür ithamı: Buhârî, Edeb. “Kim kardeşine ‘Ey kâfir’ derse…”: Buhârî, Edeb; Müslim, Îmân. Vahşî’nin Müslüman olması: Buhârî, Megâzî. “Ölülere sövmeyin”: Buhârî, Cenâiz. “Ölülere sövüp de dirileri incitmeyin”: Tirmizî, Birr. “Bir mü’mine lanet etmek onu öldürmek gibidir”: Buhârî, Edeb; Müslim, Îmân. “Mazlumun bedduasından sakın”: Buhârî, Zekât; Müslim, Îmân.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (Hz. Ebû Bekir’in “lanet edenler ve sıddîklar” rivayeti; Saîd b. Âs’ın kabri hakkındaki rivayet; Muâz rivayeti; “Beni ashabım hakkında koruyun” rivayeti; “Sana lanet etmemeni tavsiye ederim” rivayeti) metne alınmadı. Yezîd ve Hz. Hüseyin hakkındaki fıkhî tartışma kısaltıldı; Gazâlî’nin oradaki esası (kesin bilgi olmadan kimseye büyük günah isnat edilemez) metne alındı.'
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
for d in (D3, D4, D5):
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
