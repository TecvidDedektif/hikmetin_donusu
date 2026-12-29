# Asâ-yı Mûsâ dersleri (normal Risale dersi kalıbı): metin konu konu, her konunun sonunda açıklama ve günlük hayattan örnek.
# Kullanım: python3 araclar/asa/yap_asa.py KOD   (kod dosyaya yazılmaz, sadece özeti)
# Risale metni eRisale'den alınıp kaynak/ klasörüne kondu; buradaki lügatler (( )) bizim.
# Metin hiçbir yerde elle yazılmaz: kaynak satırına L() ile sadece lügat eklenir, eklenen kelime bulunamazsa durur.
import json, subprocess, sys, os
KOD = sys.argv[1]
BURA = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(BURA, '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

K = {}
for ad in ('mukaddemat', 'meyve-giris', 'mesele-1', 'mesele-2'):
    K[ad] = open(f'{BURA}/kaynak/{ad}.txt', encoding='utf8').read().splitlines()

BESMELE = 'بِسْمِ اللّٰهِ الرَّحْمٰنِ الرَّحِيمِ'

def L(ad, i, *lugat):
    """Kaynak satırına lügat ekle: L('mesele-1', 2, ('sermâye‑i hayatı', 'hayat sermayesini'))"""
    s = K[ad][i]
    if s == '﷽':
        s = BESMELE
    bas = 0
    for kelime, anlam in lugat:
        j = s.find(kelime, bas)
        assert j >= 0, (ad, i, kelime)
        son = j + len(kelime)
        ek = ' ((' + anlam + '))'
        s = s[:son] + ek + s[son:]
        bas = son + len(ek)
    return s

KILIT_NOT = 'Mecit kardeşin Asâ-yı Mûsâ hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
UST = '''/* ============================================================
   DERS: {baslik}

   Asâ-yı Mûsâ dizisi (normal Risale dersi). Metin eRisale’den, sayfalar eRisale’ye göre.
   Açıklama ve örnek her satırda değil, her konunun sonunda.
   Lügatler, açıklamalar ve örnekler kendi cümlelerimizle.
   Üretim: python3 araclar/asa/yap_asa.py KOD
   ============================================================ */

'''

DERSLER = []

# =====================================================================
# 1. ders: Mukaddemât ve Meyve Risalesi'nin girişi (s. 18-21)
# =====================================================================
DERSLER.append({
 "id": "asa-yi-musa-1",
 "kitap": "Asâ-yı Mûsâ",
 "baski": "sayfalar eRisale’ye göre",
 "baslik": "Mukaddemât ve Meyve’ye Giriş: Karanlığı Yaran Asa",
 "ozet": "Kitaba giriş: Bu kitap kimin için yazıldı, Risale-i Nur hangi felsefeye tokat vurur, “Asâ-yı Mûsâ” ismi nereden geliyor ve bir hapishane nasıl okula döner?",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "tamMetin": {"ad": "Asâ-yı Mûsâ’nın tam metni (eRisale)", "url": "https://www.erisale.com/tr/asa-yi-musa/mukaddemat"},
 "okunus": {
  "بِاسْمِهِ سُبْحَانَهُ": "Bismihî sübhânehû.",
  "وَاِنْ مِنْ شَيْءٍ اِلَّا يُسَبِّحُ بِحَمْدِهِ": "Ve in min şey’in illâ yüsebbihu bi-hamdih.",
  "اَلسَّلَامُ عَلَيْكُمْ وَرَحْمَةُ اللّٰهِ وَبَرَكَاتُهُ اَبَدًا دَائِمًا": "Esselâmü aleyküm ve rahmetullâhi ve berakâtühû ebeden dâimâ.",
  "وَاسْمُ عَصَا مُوسٰى بِهِ الظُّلْمَةُ انْجَلَتْ": "Vesmu asâ Mûsâ bihi’z-zulmetü’n-celet.",
  BESMELE: "Bismillâhirrahmânirrahîm.",
  "فَلَبِثَ فِي السِّجْنِ بِضْعَ سِن۪ينَ": "Fe-lebise fi’s-sicni bid‘a sinîn."
 },
 "plan": {
  "baslik": "Sohbet planı",
  "acilis": "Hz. Mûsâ asasını taşa vurunca on iki pınar fışkırdı. Bugün senin hayatında hangi taşın yarılmasına ihtiyaç var?",
  "noktalar": [
   {"mesaj": "Her derdin kendi ilacı var: ehl-i imana Risale-i Nur, okullulara Asâ-yı Mûsâ, hocalara Zülfikâr.", "hikaye": "Doktorun çantasındaki farklı aletler.", "bolum": 1},
   {"mesaj": "Risale-i Nur bilime değil, insanı Allah’tan koparan felsefeye karşıdır.", "hikaye": "Bıçak: ekmek de keser, el de keser.", "bolum": 2},
   {"mesaj": "Asa karanlığı dağıttı; bu kitap da hapisteki karanlığı dağıttı.", "hikaye": "Hz. Mûsâ’nın asası ve on iki pınar.", "bolum": 3},
   {"mesaj": "Hapishane bir okul olabilir: Medrese-i Yûsufiyye.", "hikaye": "Zindanda bile insanlara Allah’ı anlatan Hz. Yûsuf.", "bolum": 4}
  ],
  "kapanis": "Hz. Yûsuf zindanı okula çevirdi, Üstad hapishaneyi medreseye. Bu hafta hayatımızdaki dar bir köşeyi, bir bekleme salonunu, bir hastane koridorunu, bir zikir köşesine çevirelim."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Bugün Risale-i Nur’un en son toplanan kitaplarından birine başlıyoruz: Asâ-yı Mûsâ, yani Hz. Mûsâ’nın asası.",
    "Kitap iki kısımdır. Birinci kısım Meyve Risalesi: Üstad onu 1944’te haksız yere konduğu Denizli Hapishanesi’nde, oradaki mahpuslar için yazdı. İkinci kısım Hüccetullâhi’l-Bâliğa: imana dair kesin deliller.",
    "Bu ilk derste kitabın başındaki üç kısa yazıyı ve Meyve Risalesi’nin girişini okuyacağız: Kitap kimin için, hangi felsefeye karşı, ismi nereden geliyor ve bir hapishane nasıl okula döner."
  ]},
  {"baslik": "Herkesin ihtiyacı başka", "sayfa": 18, "metin": [
    L('mukaddemat', 1),
    L('mukaddemat', 2, ('acîb', 'şaşılacak'), ('ehl-i fen', 'bilim insanları'), ('mekteb muallimleri', 'okul öğretmenleri'), ('Zülfikàr', 'Risale-i Nur’un Kur’ân mucizeleri ve Peygamberlik üzerine olan kitabı')),
    L('mukaddemat', 3, ("i'câz‑ı Kur'âniye", 'Kur’ân’ın benzerini getirilemeyen mucize oluşu'), ('medâr-ı şübhe', 'şüpheye sebep'), ("lem'aları", 'parıltıları'), ('nükteleri', 'ince manaları')),
    L('mukaddemat', 4), L('mukaddemat', 5)
  ], "aciklama": [
    "Üstad diyor ki: Bu şaşılacak asırda her kesimin ayrı bir ihtiyacı var. Ehl-i iman Risale-i Nur’a, bilim ehli ve öğretmenler Asâ-yı Mûsâ’ya, hafızlar ve hocalar da Zülfikâr’a çok muhtaç.",
    "Neden hocalar Zülfikâr’a? Çünkü Kur’ân’a itiraz edenler en çok belli âyetleri hedef aldı. Zülfikâr, tam o itiraz edilen yerlerde Kur’ân’ın mucizeliğini ve güzel nüktelerini gösteriyor. Yani itirazın geldiği yerden cevap veriyor."
  ], "ornek": [
    "Bir doktorun çantasını düşün. İçinde stetoskop, tansiyon aleti, ateş ölçer, sargı bezi var. Hepsi aynı çantada, ama her biri başka bir derde bakıyor. Risale-i Nur da böyle bir çanta: Bu asrın hastalıkları çok çeşitli, her birine ayrı bir ilaç hazırlanmış.",
    "Hollanda’da okuyan bir öğrenci biyoloji dersinde evrimi, fizik dersinde Büyük Patlama’yı dinliyor ve kafasında sorular oluşuyor. Ona sadece “İnan, yeter” demek bazen yetmiyor. Asâ-yı Mûsâ, tam böyle bir öğrencinin ve onun öğretmeninin sorularına aklın diliyle cevap veriyor."
  ]},
  {"baslik": "Hangi felsefeye tokat?", "sayfa": 19, "metin": [
    L('mukaddemat', 7), L('mukaddemat', 8), L('mukaddemat', 9),
    L('mukaddemat', 10),
    L('mukaddemat', 11, ('taammüm etmeye', 'yayılmaya'), ('hikmet-i cedîdeyi', 'modern bilim ve düşünceyi')),
    L('mukaddemat', 12, ('muzır', 'zararlı'), ('hayat-ı ictimâiye-i beşeriyeye', 'insanların toplum hayatına'), ('kemâlât-ı insaniyeye', 'insanın olgunlaşmasına'), ('terakkiyâtına', 'ilerlemesine'), ('hàdimdir', 'hizmetçidir'), ('muâraza edemez', 'karşı çıkamaz')),
    L('mukaddemat', 13, ('ilhâda', 'dinsizliğe'), ('sefâhet', 'zevk ve eğlenceye dalmak'), ('lehviyât', 'oyun ve eğlenceler'), ('ekser eczâlarında', 'risalelerinin çoğunda'), ('mîzanlarla', 'ölçülerle'), ('bürhânlı muvâzenelerle', 'delilli karşılaştırmalarla'), ('müstakîm', 'doğru yolda olan')),
    L('mukaddemat', 14, ('isti\'mâl ettikleri', 'kullandıkları'), ('enâniyet-i ilmiyelerini', 'ilim gururlarını'), ('tahrîk edip', 'kışkırtıp')),
    L('mukaddemat', 15)
  ], "aciklama": [
    "Risale-i Nur matbaada basılıp yayılmaya başlayınca okullular ve öğretmenler ona çok ilgi gösterdi. Üstad bir yanlış anlamayı baştan düzeltmek istiyor: Risale-i Nur bütün felsefeye karşı değil.",
    "Felsefe ve bilimin iki kısmı var. Birinci kısım toplum hayatına, ahlâka, insanın olgunlaşmasına ve sanatın, tekniğin ilerlemesine hizmet eder. Bu kısım Kur’ân ile barışıktır, hatta Kur’ân’ın hikmetine hizmet eder. Risale-i Nur ona dokunmaz.",
    "İkinci kısım insanı dalâlete, dinsizliğe ve “her şeyi tabiat yaptı” bataklığına düşürür, sefahat ve gaflet doğurur. Risale-i Nur ölçülerle ve delilli karşılaştırmalarla sadece bu kısma tokat vurur. Onun için okullular çekinmeden Risale-i Nur’a girmeli.",
    "Son paragrafta bir uyarı var: Gizli münafıklar bazı hocaları Risale-i Nur aleyhine kullandıkları gibi, bazı felsefecilerin ilim gururunu da kışkırtabilirler. Bu yüzden Üstad bu gerçeğin kitabın başına yazılmasını istiyor."
  ], "ornek": [
    "Bir bıçak düşün. Mutfakta ekmek keser, ameliyathanede hayat kurtarır. Ama aynı bıçak bir kavgada canı da yakabilir. Sorun bıçakta değil, nasıl kullanıldığında. Bilim de böyle: Aşı yapan, köprü kuran, telefonu icat eden bilim Kur’ân’ın dostudur. “Bunların hepsi tesadüf, yaratıcı yok” diyen düşünce ise başka bir şey.",
    "Bir genç tıp fakültesini kazanıyor ve annesi endişeleniyor: “Oğlum oraya gidip dinden çıkmasın.” Ama oğlu her gün insan bedenindeki sanatı gördükçe imanı güçleniyor. Kalbin her gün yüz bin kez durmadan atması, gözün kameradan daha mükemmel çalışması ona “Bunu yapan biri var” dedirtiyor. Bilim, doğru bakan için bir iman dersi."
  ]},
  {"baslik": "Celcelûtiye’deki müjde", "sayfa": 20, "metin": [
    L('mukaddemat', 17),
    L('mukaddemat', 18, ('sarâhate yakın', 'açıkça söylemeye yakın'), ('fıkrasıyla', 'cümlesiyle')),
    L('mukaddemat', 19, ("te'lifçe", 'yazılış bakımından'), ('cümle-i Aleviyenin', 'Hz. Ali’nin cümlesinin'), ('ibtal edecek', 'bozacak'), ('müdafaa', 'savunma'), ('izâle edip', 'gidererek'), ('ehl-i vukûfunu', 'bilirkişilerini'), ('emâreler', 'işaretler'), ('mukâbil ve müşâbih', 'karşılık ve benzer olarak'), ('hüccet-i kàtıası', 'kesin delili'), ('tahsinkârâne', 'beğenerek, över şekilde')),
    L('mukaddemat', 20)
  ], "aciklama": [
    "Hz. Ali (r.a.) Celcelûtiye kasidesinde, Risale-i Nur’dan ve önemli risalelerinden işaretle haber vermiş. Üstad bunu Yirmi Sekizinci Lem’a ve Sekizinci Şuâ’da göstermiş. Şimdi de Hz. Ali’nin bir cümlesi dikkatini çekiyor: “Asâ-yı Mûsâ’nın ismi; karanlık onunla dağıldı.”",
    "Üstad önce Âyetü’l-Kübrâ’yı son risale sanmış. Ama 1948’de Risale-i Nur’un yazılışı tamamlanınca bu son mecmuanın bu isme ne kadar uyduğunu görmüş: Meyve kısmı mahkemede savunma olup başlarına çöken zulüm karanlığını dağıttı; Hüccetler kısmı da felsefe karanlığını dağıtıp Ankara’daki bilirkişileri takdire mecbur etti.",
    "Bir benzerlik daha var: Hz. Mûsâ’nın asası taştan on iki pınar akıttı ve on bir mucizeye vesile oldu. Bu kitapta da Meyve’nin on bir meselesi, Hüccetullâhi’l-Bâliğa’nın da on bir kesin delili var."
  ], "ornek": [
    "Kur’ân anlatır: İsrailoğulları çölde susuz kalınca Hz. Mûsâ dua etti. Allah “Asanla taşa vur” buyurdu; taştan on iki pınar fışkırdı ve her kabile kendi pınarını bildi (Bakara, 60). Kuru bir taştan su çıkması imkânsız görünür. Bu kitap da susuz kalmış kalplere, imkânsız görünen bir yerden, bir hapishaneden su akıttı.",
    "Karanlık bir odaya girdiğini düşün. Eşyalara çarpıyorsun, nerede olduğunu bilmiyorsun, korkuyorsun. Biri ışığı yakınca oda değişmiyor, eşyalar aynı; ama artık her şeyi görüyorsun ve korkun gidiyor. İman delilleri de dünyayı değiştirmez; dünyaya bakışımızı aydınlatır."
  ]},
  {"baslik": "Denizli hapsinin meyvesi", "sayfa": 21, "metin": [
    L('meyve-giris', 1), L('meyve-giris', 2),
    L('meyve-giris', 3, ('Zındıka', 'dinsizlik akımına'), ('küfr‑ü mutlaka', 'her şeyi inkâr eden küfre'), ('müdafaanâmesidir', 'savunmasıdır')),
    L('meyve-giris', 4, ('mahsulüdür', 'ürünüdür')),
    L('meyve-giris', 5),
    L('meyve-giris', 6),
    L('meyve-giris', 7, ('فَلَبِثَ فِي السِّجْنِ بِضْعَ سِن۪ينَ', '“Yûsuf birkaç yıl daha zindanda kaldı.” Yûsuf, 42'), ('ihbarı', 'haber vermesi'), ('pîridir', 'piri, önderidir'), ('hülâsalarını', 'özetlerini'))
  ], "aciklama": [
    "Üstad bu risaleyi, imanı inkâr eden akımlara karşı Risale-i Nur’un bir savunması olarak görüyor. Hatta diyor ki: Bu hapisteki asıl savunmamız budur, çünkü biz sadece buna çalışıyoruz. Risale, Denizli Hapishanesi’nin bir meyvesi, bir hatırası ve iki cuma gününün ürünüdür.",
    "Sonra Yûsuf sûresinden bir âyet geliyor: Hz. Yûsuf birkaç yıl zindanda kaldı. Bu âyetin işaretiyle Hz. Yûsuf mahpusların piridir ve hapishane bir çeşit “Medrese-i Yûsufiyye”, yani Yûsuf’un okuludur.",
    "Risale-i Nur talebeleri ikinci defa topluca bu medreseye girdiler. O hâlde hapisle ilgili meselelerin kısa özetlerini bu dershanede okuyup okutmak lazım. Meyve Risalesi işte bu özetlerdir. Ve bu söz boşa çıkmadı: Üstad’ın kendi anlatımına göre, bu risale hapishaneye girdikten sonra birkaç ay içinde iki yüzden fazla mahpus dindar ve uslu insanlara dönüştü."
  ], "ornek": [
    "Hz. Yûsuf’un hayatı bir dizi haksızlıktır: Kardeşleri onu kuyuya attı, köle olarak satıldı, sonra hiç işlemediği bir suç yüzünden zindana kondu. Ama o zindanda bile yanındaki iki mahpusa önce Allah’ı anlattı, sonra rüyalarını yorumladı (Yûsuf, 37-41). Zindan onun için bir okul, bir tebliğ kürsüsü oldu.",
    "Bir hastanede uzun süre yatan bir amca düşün. İlk günler çok sıkılıyor, sürekli şikâyet ediyor. Sonra yanındaki hastalarla sohbet etmeye, onlara dua etmeye başlıyor; namazını yatağında kılıyor. Taburcu olduğu gün hemşireler bile “Sizi özleyeceğiz” diyor. Dar bir yer, doğru bakınca bir medrese olabiliyor."
  ]}
 ],
 "sorular": [
  "Bugünün gençleri ve öğretmenleri en çok hangi sorularla imandan uzaklaşıyor? Bu sorulara nasıl cevap verilmeli?",
  "Bilim ve iman sence birbirine düşman mı? Faydalı bilim ile insanı Allah’tan koparan düşünce arasındaki farkı nasıl anlatırsın?",
  "Hayatında “hapis” gibi gelen bir dönemi bir okula çevirdiğin oldu mu?"
 ],
 "kaynaklar": [
  "Bediüzzaman Said Nursî, Asâ-yı Mûsâ, Mukaddemât ve Birinci Kısım (Meyve Risalesi) girişi. Risale metni eRisale’den (s. 18-21), lügatler bizim.",
  "Âyetler: Yûsuf, 37-42; Bakara, 60; İsrâ, 44.",
  "Denizli Hapishanesi’ndeki değişim: Üstad’ın kendi anlatımı (Şuâlar ve Tarihçe-i Hayat).",
  "Açıklamalar ve örnekler kendi cümlelerimizle."
 ]
})

# =====================================================================
# 2. ders: Birinci Mes'ele (s. 22-23)
# =====================================================================
DERSLER.append({
 "id": "asa-yi-musa-2",
 "kitap": "Asâ-yı Mûsâ",
 "baski": "sayfalar eRisale’ye göre",
 "baslik": "Birinci Mesele: Yirmi Dört Saatin Bir Saati",
 "ozet": "Birinci Mesele: Allah bize her gün yirmi dört saat sermaye veriyor. Yirmi üçünü bu kısa hayata verip bir saati beş vakit namaza vermezsek ne kaybederiz? Piyango temsili ve bin dindar ile on namazsız.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "tamMetin": {"ad": "Birinci Mes'ele’nin tam metni (eRisale)", "url": "https://www.erisale.com/tr/asa-yi-musa/birinci-kisim-meyve-risalesi-birinci-mesele"},
 "okunus": {},
 "plan": {
  "baslik": "Sohbet planı",
  "acilis": "Biri sana her sabah 24 euro verse ve “Bunun bir eurosunu bana yatır, sonsuza kadar sana kazandırayım” dese, verir misin?",
  "noktalar": [
   {"mesaj": "Günde 24 saat sermaye: 23’ü dünya için, 1’i ebedî hayat için.", "hikaye": "Her sabah cebine konan 24 euro.", "bolum": 1},
   {"mesaj": "Namaz, sıkıntılı saatleri bile ibadete çevirir.", "hikaye": "Rötar yapan uçak, bekleme salonunda kılınan namaz.", "bolum": 2},
   {"mesaj": "Binde bir ihtimale koşup binde dokuz yüz doksan dokuza sırt çevirmek.", "hikaye": "Herkesin bilet aldığı büyük çekiliş ve garantili hazine.", "bolum": 3},
   {"mesaj": "Namaz kılan insan, idare edenler için de bir rahmettir.", "hikaye": "Bir okulda disiplinli bir sınıf.", "bolum": 4}
  ],
  "kapanis": "Bu hafta her gün beş vakti saatine yaz. Sonra akşam bak: Yirmi dört saatin bir saati gerçekten ebedî hayatına gitti mi?"
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Meyve Risalesi’nin ilk meselesi çok kısa ama çok net: namaz. Üstad bunu hapishanedeki arkadaşlarına yazıyor, ama aslında hepimize konuşuyor.",
    "Allah bize her gün yirmi dört saat veriyor. Bunun sadece bir saatini beş vakit namaza versek hem dünyamız hem ahiretimiz kazanır. Vermezsek ne kaybederiz? Üstad bunu bir hesap ve bir temsille anlatıyor."
  ]},
  {"baslik": "Yirmi dört saatlik sermaye", "sayfa": 22, "metin": [
    L('mesele-1', 1),
    L('mesele-1', 2, ('sermâye‑i hayatı', 'hayat sermayesini'), ('Hàlık’ımız', 'Yaratıcımız'), ('ihsân ediyor', 'bağışlıyor'), ('iki hayatımıza', 'dünya ve ahiret hayatımıza')),
    L('mesele-1', 3, ('hayat‑ı dünyeviyeye', 'dünya hayatına'), ('hayat-ı uhreviyemize', 'ahiret hayatımıza'), ('hilâf-ı akıl', 'akla aykırı'), ("me'yûsâne", 'ümitsizce'), ('hasâret ederiz', 'zarar ederiz'))
  ], "aciklama": [
    "Dördüncü Söz’de anlatılan hesap: Allah bize her gün yirmi dört saatlik bir hayat sermayesi veriyor ki iki hayatımıza, yani dünya ve ahirete lazım olanları onunla alalım.",
    "Biz yirmi üç saati bu kısacık dünya hayatına veriyoruz. Beş vakit namaza yetecek bir saati de sonsuz uzunluktaki ahiret hayatına vermezsek, bu akla aykırı büyük bir hatadır. Cezası da hemen burada başlar: kalp ve ruh sıkıntısı, ahlâkın bozulması, ümitsiz bir hayat."
  ], "ornek": [
    "Biri sana her sabah 24 euro veriyor. Diyor ki: “Bunun 23’ünü yemene, içmene, kirana harca. Bir eurosunu da bana yatır; ben onu sana sonsuza kadar faiziyle geri vereceğim.” Akıllı biri hiç düşünmeden o bir euroyu yatırır. Ama biz çoğu zaman 24’ünü de harcayıp akşam cebimizde hiçbir şey kalmadan yatıyoruz.",
    "Beş vakit namazın toplam süresini hesaplayalım: Abdestiyle birlikte her vakit belki on, on iki dakika. Bu, günde bir saati bile bulmuyor. Aynı gün telefonda, sohbette, yolda kaç saat geçiyor? Mesele vakit yokluğu değil, vaktin nereye gittiği."
  ]},
  {"baslik": "Hapisteki bir saat bir gün olur", "metin": [
    L('mesele-1', 4, ('fânî', 'geçici'), ('bâkî', 'kalıcı'), ('zevâl bulması', 'yok olması'), ('keffâreten', 'günahı örtmek için'), ('tesellîdârâne', 'teselli veren'))
  ], "aciklama": [
    "Üstad mahpuslara diyor ki: O bir saati namaza verirseniz, hapisteki her saatiniz bazen bir gün ibadet sevabı kazanır. Geçici bir saat, kalıcı saatler hükmüne geçer.",
    "Kazançlar sayılmakla bitmiyor: Kalpteki ümitsizlik ve sıkıntı kısmen gider, hapse düşüren hatalar affedilir, hapsin asıl hikmeti olan terbiye alınır. Hapis hem bir sınav, hem bir ders, hem de musibet arkadaşlarıyla teselli veren güzel bir sohbet olur."
  ], "ornek": [
    "Havalimanında uçağın üç saat rötar yaptı. Herkes söyleniyor, telefonlara gömülmüş. Sen bir köşede abdest alıp namazını kılıyorsun, sonra biraz Kur’ân okuyorsun. Aynı üç saat, başkaları için kayıp, senin için bir kazanç oldu. Üstad’ın hapisteki saat hesabı, bizim bütün bekleme salonlarımız için de geçerli.",
    "Bir genç iş bulamadığı için aylarca evde kalıyor ve kendini işe yaramaz hissediyor. Bir gün beş vakit namaza başlıyor. Günü artık namaz vakitleriyle bölünüyor, sabah erken kalkıyor, kafası toparlanıyor. Birkaç ay sonra iş bulduğunda şöyle diyor: “O boş aylar, hayatımın en düzenli aylarıydı.”"
  ]},
  {"baslik": "İki piyango", "metin": [
    L('mesele-1', 5, ('ikramiye', 'büyük ödül'), ('iştirâk etmiş', 'katılmış'), ('ebedî bir mücevherât hazinesinin', 'sonsuz bir mücevher hazinesinin'), ('hissedar', 'ortak')),
    L('mesele-1', 6, ('uhrevî mukadderât‑ı beşer piyangosunda', 'insanların ahiretteki akıbet çekilişinde'), ('hüsn-ü hâtimeye mazhar', 'imanla ölmeye nail olan'), ('Enbiyânın', 'peygamberlerin'), ('keşf ile', 'manevî gözle görerek'), ('asfiyâdan', 'kalbi temiz seçkinlerden'), ('sâdık muhbirler', 'doğru haber verenler'), ('maslahata muhâlif', 'menfaate aykırı'))
  ], "aciklama": [
    "Üstad yine Dördüncü Söz’deki bir temsili hatırlatıyor: Bin kişinin katıldığı bir çekilişte bin liralık ödül var. Kazanma ihtimali binde bir. Bir adam yirmi dört lirasının beş on lirasını bu çekilişe veriyor, ama yirmi dört liradan birini bile sonsuz bir hazinenin biletine vermiyor.",
    "Ahiret çekilişinde ise iş tersine: İmanla ölen bir mümin için kazanma ihtimali binde dokuz yüz doksan dokuz. Bunu yüz yirmi dört bin peygamber haber vermiş, sayısız evliya ve temiz kalpli insan manevî olarak görüp tasdik etmiş. Binde bire koşup binde dokuz yüz doksan dokuzdan kaçmak ne kadar akılsızlık!",
    "Not: Üstad burada kumarı övmüyor; kumar haramdır. Sadece insanların dünyada nasıl küçük ihtimallere büyük paralar verdiğini, ahiretteki garantili kazanca ise sırt çevirdiğini göstermek için bu temsili kullanıyor."
  ], "ornek": [
    "Yılbaşı yaklaşınca birçok insan büyük çekilişler için bilet alır. Milyonlarca bilet satılır, kazanma ihtimali çok çok küçüktür. Yine de insanlar kuyruğa girer, hayaller kurar. Aynı insana “Günde bir saat namaz kıl, cennet garantili bir bilet al” desen, “Vaktim yok” der. Üstad’ın şaşırdığı şey tam bu.",
    "Bir şirket sana iki iş teklif ediyor. Birinde maaş yok, sadece “Belki bir gün çok zengin olursun” diyorlar ve binde bir ihtimal. Öbüründe her ay maaşın garanti ve emekli olunca da ömür boyu bakılacaksın. Hangisini seçersin? Herkes ikinciyi seçer. Ama ahirete gelince çoğumuz birinciyi seçiyoruz."
  ]},
  {"baslik": "Müdürler de memnun olmalı", "sayfa": 23, "metin": [
    L('mesele-1', 8, ('ser‑gardiyanları', 'baş gardiyanları'), ('idare müdebbirleri', 'yöneticileri'), ('âsâyiş muhâfızları', 'güvenliği koruyanlar'), ('mütedeyyin', 'dindar'), ('tahattur eden', 'hatırlayan'), ('inzibatı', 'disiplini'), ("i'tikàdsız", 'inançsız'))
  ], "aciklama": [
    "Üstad mahpusların yanında yöneticilere de sesleniyor: Bu dersten hapishane müdürleri, gardiyanlar, hatta memleketi yönetenler ve güvenlik görevlileri de memnun olmalı.",
    "Çünkü tecrübe göstermiş ki, cehennem hapsini her an hatırlayan bin dindar insanı idare etmek, sadece dünya hapsini düşünen, haram helal bilmeyen on namazsız ve inançsız insanı idare etmekten daha kolay. Namaz sadece kılana değil, etrafındaki herkese huzur verir."
  ], "ornek": [
    "Bir öğretmen iki sınıfa ders veriyor. Birinde öğrenciler öğretmen yokken de kopya çekmiyor, çünkü “Allah görüyor” diyorlar. Öbüründe öğretmen arkasını döndüğü an kargaşa başlıyor. Öğretmen hangi sınıfta daha rahat? Kalpteki bekçi, kapıdaki bekçiden daha güçlüdür.",
    "Bir mahallede gençler camiye gelmeye başlayınca, oradaki market sahibi bir gün imama şöyle diyor: “Hocam, eskiden her hafta bir şey çalınırdı, son aylarda hiç olmadı.” Namaz, hiçbir polisin giremediği yere, insanın kalbine girer."
  ]}
 ],
 "sorular": [
  "Yirmi dört saatini bir hafta boyunca not alsan, ebedî hayatına giden kısım kaç dakika çıkardı?",
  "Hayatında “boşa gidiyor” dediğin bir bekleme vaktini namazla ya da zikirle kazanca çevirdiğin oldu mu?",
  "İnsanlar neden küçük dünyevî ihtimallere çok emek verip ahiretteki garantili kazanca az emek veriyor?"
 ],
 "kaynaklar": [
  "Bediüzzaman Said Nursî, Asâ-yı Mûsâ, Birinci Kısım (Meyve Risalesi), Birinci Mes'ele. Risale metni eRisale’den (s. 22-23), lügatler bizim.",
  "İlgili: Sözler, Dördüncü Söz (yirmi dört lira temsili).",
  "Açıklamalar ve örnekler kendi cümlelerimizle."
 ]
})

# =====================================================================
# 3. ders: İkinci Mes'elenin Hülâsası (s. 24-27)
# =====================================================================
DERSLER.append({
 "id": "asa-yi-musa-3",
 "kitap": "Asâ-yı Mûsâ",
 "baski": "sayfalar eRisale’ye göre",
 "baslik": "İkinci Mesele: Darağacı mı, Terhis Tezkeresi mi?",
 "ozet": "İkinci Mesele: Ölüm kesin ve dünya bir gecelik bir han. Ölüm ya ebedî idamdır ya terhis tezkeresi; kabir ya dipsiz kuyu ya bir bahçeye açılan kapı. Hapishanedeki darağaçları, zehirli tatlılar ve musibetten intikam almak.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "tamMetin": {"ad": "İkinci Mes'ele’nin tam metni (eRisale)", "url": "https://www.erisale.com/tr/asa-yi-musa/birinci-kisim-meyve-risalesi-ikinci-meselenin-hulasasi"},
 "okunus": {},
 "plan": {
  "baslik": "Sohbet planı",
  "acilis": "Askerlikten terhis olan birinin yüzündeki sevinci gördün mü? Ölüm bazıları için böyle bir terhis olabilir mi?",
  "noktalar": [
   {"mesaj": "Ölüm bu gecenin gelişi kadar kesin; dünya bir gecelik han.", "hikaye": "Otobüs terminali, gelen ve giden kafileler.", "bolum": 1},
   {"mesaj": "Ölüm ve kabir iki yüzlü: idam ya terhis, kuyu ya kapı.", "hikaye": "Askerde terhis tezkeresini alan genç.", "bolum": 2},
   {"mesaj": "Temsil: Darağaçları, piyango dairesi ve iki heyet.", "hikaye": "Ödül kazandın diye gelen sahte mesaj.", "bolum": 3},
   {"mesaj": "Yüzde bir tehlikeden kaçarız, yüzde doksan dokuzu görmezden geliriz.", "hikaye": "Navigasyon “ileride kaza var” deyince yol değiştirmek.", "bolum": 5},
   {"mesaj": "Musibetten intikam: Bir saatlik hatayı bir ömürlük kazanca çevirmek.", "hikaye": "Yedek kulübesinde çalışıp kadroya giren oyuncu.", "bolum": 6}
  ],
  "kapanis": "Ölüm bir son değil, bir kapı. Kapının ardında neyin olduğunu da bugünkü seçimlerimiz belirliyor. Bu hafta her gün bir “zehirli tatlı”yı geri çevirelim ve yerine “ikinci heyetin” bir hediyesini alalım: bir namaz, bir dua, bir helal lokma."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "İkinci Mesele ölümü anlatıyor; ama korkutmak için değil, ölümün iki yüzünü göstermek için. Üstad bunu hapishanedeki arkadaşlarına, tam onların hayatından bir temsille anlatıyor: darağaçları, bir çekiliş dairesi ve hapishaneye giren iki ayrı heyet.",
    "Dersin sonunda Üstad mahpuslara çok güzel bir tavsiye veriyor: “Bu musibetten intikamınızı alın.” Nasıl? Onu da birlikte göreceğiz."
  ]},
  {"baslik": "Bu dünya bir gecelik han", "sayfa": 24, "metin": [
    L('mesele-2', 1),
    L('mesele-2', 2, ("kat'î ve zâhirdir", 'kesin ve açıktır'), ('mütemâdiyen', 'durmadan'), ('muvakkat', 'geçici'), ('mezaristana', 'mezarlığa'), ('muammâsını', 'bilmecesini'), ('hall ve keşfetmiş', 'çözmüş ve açmış')),
    L('mesele-2', 3, ('ecel cellâdının', 'ölüm cellâdının'), ('haps‑i münferidinden', 'tek kişilik hücresinden'), ('fevkınde', 'üstünde'))
  ], "aciklama": [
    "Üstad önce kesin bir gerçeği hatırlatıyor: Bu gecenin gelmesi, bu sonbaharın ardından kışın gelmesi ne kadar kesinse, ölüm de o kadar kesin. Bu hapishane, sürekli girenlerin ve çıkanların kaldığı geçici bir misafirhane. Yeryüzü de hızla yürüyen kafilelerin bir gece konup göçtüğü bir han.",
    "Her şehri yüz defa mezarlığa boşaltan ölümün, hayattan daha büyük bir maksadı olmalı. Ölüm öldürülmüyor, kabir kapısı kapanmıyor. O hâlde ölüm cellâdından ve kabrin tek kişilik hücresinden kurtulmanın bir çaresi varsa, bu insanın her şeyden büyük meselesidir. Ve Üstad diyor ki: Çaresi var, Risale-i Nur Kur’ân’ın sırrıyla bunu “iki kere iki dört” gibi kesin ispat etmiş."
  ], "ornek": [
    "Bir otobüs terminalinde bir saat otur ve izle. Biri valiziyle iniyor, biri koşarak biniyor. Kimse orada ev kurmaya kalkmıyor; bekleme salonundaki koltuğu süslemeye, duvara resim asmaya çalışmıyor. Dünya da böyle bir terminal. Sorun şu ki çoğumuz terminalde ev kurmaya uğraşıyoruz.",
    "Bir şehrin eski mezarlığına git. Taşlarda yüz yıl önceki tarihler var: tüccarlar, öğretmenler, çocuklar. O şehrin sokaklarında bir zamanlar onlar yürüyordu, şimdi biz yürüyoruz. Yüz yıl sonra başkaları yürüyecek. Ölüm bir şehri sessizce, defalarca boşaltıyor."
  ]},
  {"baslik": "Ölümün iki yüzü", "metin": [
    L('mesele-2', 4, ("i'dâm‑ı ebedîdir", 'sonsuza kadar yok edilmektir'), ('akàribini', 'akrabalarını'), ('bâkî', 'kalıcı'), ('vesikasıyla', 'belgesiyle'), ('terhis tezkeresidir', 'askerlikten izin belgesidir')),
    L('mesele-2', 5, ('ziyâfetgâh', 'ziyafet yeri'), ('bağistana', 'bağ bahçeye'), ('temsîl', 'misal, benzetme'))
  ], "aciklama": [
    "Ölüm iki şeyden biridir: Ya insanı, sevdiklerinin hepsiyle beraber sonsuza kadar yok eden bir darağacı; ya da başka, kalıcı bir âleme gidip iman belgesiyle saadet sarayına girmek için verilen bir terhis tezkeresi.",
    "Kabir de iki şeyden biridir: Ya karanlık bir hücre, dipsiz bir kuyu; ya da bu dünya zindanından kalıcı ve nurlu bir ziyafet yerine, bir bahçeye açılan kapı. Hangisi olacağını belirleyen şey imandır."
  ], "ornek": [
    "Askerlik yapan bir genç düşün. Aylarca ailesinden uzak, sabah erkenden kalkıyor, emir alıyor, yoruluyor. Bir gün komutan onu çağırıyor ve eline terhis belgesini veriyor. O kâğıt onun için bir son değil, eve dönüşün müjdesi. Mümin için ölüm de böyle: Görev bitti, şimdi asıl yurda dönüş.",
    "Aynı kapı iki farklı odaya açılabilir. Bir otelde kapıyı açarsın, karşında deniz manzaralı bir süit vardır. Bir başka kapıyı açarsın, karşında karanlık bir depo. Kapı aynı kapı; ama elindeki anahtar hangi odaya girdiğini belirler. Kabir kapısının anahtarı da imandır."
  ]},
  {"baslik": "Temsil: Darağaçları ve büyük çekiliş", "metin": [
    L('mesele-2', 6, ('müstesnâsı', 'istisnası'), ('ilânatlar', 'duyurular'), ('müşâhede ediyoruz', 'görüyoruz'), ("kat'î", 'kesin'), ('hey\'et', 'heyet, topluluk'))
  ], "aciklama": [
    "Üstad mahpusların gözü önündeki bir manzarayı çiziyor: Hapishanenin bahçesine darağaçları kurulmuş. Darağaçlarının dayandığı duvarın arkasında da bütün dünyanın katıldığı büyük bir çekiliş dairesi var.",
    "Hapisteki beş yüz kişi, istisnasız, teker teker o meydana çağrılacak. Kimine “Gel, idam kararını al, darağacına çık!” deniliyor, kimine “Daimî hücre kâğıdını al!”, kimine de “Müjde! Sana milyonlarca altınlık bilet çıktı!” Gözümüzle görüyoruz: Bir kısmı asılıyor; bir kısmı darağacını basamak yapıp duvarın arkasındaki çekiliş dairesine giriyor. Tam bu sırada hapishaneye iki heyet giriyor."
  ]},
  {"baslik": "İki heyet: zehirli tatlılar ve helal hediyeler", "sayfa": 25, "metin": [
    L('mesele-2', 8, ('zâhirde', 'görünüşte'), ('İnsî şeytanlar', 'insan kılığındaki şeytanlar')),
    L('mesele-2', 9, ('terbiyenâmeler', 'insanı terbiye eden kitaplar'), ("bil'ittifak", 'hep birlikte'), ('Hâkiminin fermânıyla', 'hükümdarının emriyle'), ('evrâdları', 'virdleri, günlük duaları'), ('ihsân‑ı şâhâne', 'padişahın lütfu'), ('müttefikan', 'hep birlikte'))
  ], "aciklama": [
    "Birinci heyetin elinde çalgılar, şaraplar, görünüşte çok tatlı helvalar ve baklavalar var. Mahpuslara yedirmeye çalışıyorlar. Ama o tatlılar zehirli; insan kılığındaki şeytanlar içine zehir koymuş.",
    "İkinci heyetin elinde insanı terbiye eden kitaplar, helal yemekler ve mübarek şerbetler var. Hep birlikte, çok ciddi söylüyorlar: “Birinci heyetin hediyelerini yerseniz, gördüğünüz darağaçlarında siz de asılacaksınız. Hükümdarın emriyle getirdiğimiz hediyeleri alır, dualarını okursanız kurtulacaksınız ve o çekilişte her biriniz milyon altınlık bileti alacaksınız. Zehirli tatlıları yerseniz, asılacağınız güne kadar da o zehrin sancısını çekeceksiniz.”",
    "Birinci heyet haram zevkler ve onları süsleyip sunanlar; ikinci heyet peygamberler, evliya ve âlimler. Hediyeleri de iman, ibadet ve helal hayat."
  ], "ornek": [
    "Telefonuna bir mesaj geliyor: “Tebrikler! Bir iPhone kazandınız, hemen bu bağlantıya tıklayın.” Çok tatlı görünüyor. Ama tıklayan, banka hesabını boşaltan bir dolandırıcıya kapı açıyor. Bankan da sana defalarca “Böyle mesajlara inanmayın” diye uyarı göndermişti. Zehirli tatlı ile uyaran heyet, bugün de cebimizde.",
    "Bir gence arkadaşları ilk defa bir sigara ya da bir hap uzatıyor: “Bir şey olmaz, sadece bir kere, çok güzel bir his.” Annesi, babası, hocası ise yıllardır “Bu yol seni yakar” diyor. O an hangi heyetin hediyesini aldığı, hayatının bundan sonrasını belirliyor. Zehrin sancısı da ölümü beklemiyor; bağımlılık, borç, kırılan kalpler burada başlıyor."
  ]},
  {"baslik": "Yüzde doksan dokuz tehlikeyi görmemek", "metin": [
    L('mesele-2', 10, ('mukadderât‑ı nev\'-i beşer', 'insanlığın akıbeti'), ('hüsn-ü hâtime', 'imanla ölmek'), ('sefâhet', 'zevke dalmak'), ('fıskta', 'günahta'), ('bekà-i rûh’a', 'ruhun ölümsüzlüğüne'), ('şekàvet-i ebediye', 'sonsuz bedbahtlık'), ("i'lâmını", 'mahkeme kararını'), ('nişane-i tasdik', 'doğruluk işareti'), ('muhakkìkler', 'hakikati araştıran âlimler'), ('müçtehidler', 'dinin hükümlerini çıkaran büyük âlimler'), ('sıddıkînler', 'çok sadık olanlar'), ("bil'icmâ", 'ittifakla'), ('mütevâtiren', 'yalanda birleşmeleri imkânsız bir kalabalıkla'), ('kudsî', 'mukaddes')),
    L('mesele-2', 12, ('dağdağalı', 'sıkıntılı, karmaşık'), ('ihtiyar ettiği', 'seçtiği'), ('bedbaht', 'talihsiz'), ('dîvâneler', 'deliler'), ('musallat olan', 'saldırmaya hazır'))
  ], "aciklama": [
    "Temsilin hakikati şu: Ölüm darağacının arkasında, imanlı ve ibadetli olanlara, imanla ölmek şartıyla, sonsuz bir hazinenin bileti çıkacak. Günaha, harama ve inançsızlığa devam edenler ise tövbe etmezlerse ya ebedî idam ya karanlık bir hücre kararı alacaklar.",
    "Bunu kim söylüyor? Üç büyük topluluk: Ellerinde sayısız mucize bulunan yüz yirmi dört bin peygamber; onların haberlerini kalp gözüyle görüp tasdik eden milyonlarca evliya; ve bu haberleri akıl ve mantıkla kesin delillerle ispat eden sayısız âlim. İnsanlığın güneşleri, ayları ve yıldızları.",
    "Ve Üstad bir çelişkiyi gösteriyor: İnsan dünyada tek bir kişi “Bu yolda tehlike var” dese, yalan olabileceğini bile bile o kısa yolu bırakıp uzun yoldan gider. Ama ahiret yolunda sayısız doğru haberci yüzde doksan dokuz tehlike var dediği hâlde, kısa ve kolay olan doğru yolu bırakıp tehlikeli yolu seçer. Bu, uzaktaki ejderhaları görmeyip sineklerle uğraşan sarhoş bir deliye benzer."
  ], "ornek": [
    "Arabayla bir yere gidiyorsun. Navigasyon diyor ki: “İleride kaza var, 20 dakika gecikme.” Hiç düşünmeden yolu değiştiriyorsun. Belki navigasyon yanılıyor, belki kaza kaldırılmış; olsun, risk almıyorsun. Aynı insan, bütün peygamberlerin “Bu yolun sonunda uçurum var” dediği bir yolda gaza basmaya devam ediyor.",
    "Hava durumu “Yarın turuncu alarm, fırtına var” deyince herkes bisikletini içeri alıyor, bahçedeki sandalyeleri topluyor, okullar uyarı gönderiyor. Bir meteoroloji kurumunun sözü bizi hemen harekete geçiriyor. Yüz yirmi dört bin peygamberin sözü neden bizi aynı ciddiyetle harekete geçirmiyor?"
  ]},
  {"baslik": "Musibetten intikam almak", "sayfa": 27, "metin": [
    L('mesele-2', 14, ('sefâhet', 'zevke dalmanın'), ('rağmına ve inâdına', 'karşısında, ona inat'), ('mukâbil', 'karşılık'), ('terbiyehâne', 'terbiye yeri'), ('müdebbirleri', 'yöneticileri'), ('cânî', 'suçlu'), ('eşkıyâ', 'haydut'), ('muzır', 'zararlı'), ('müftehirâne', 'iftihar ederek'))
  ], "aciklama": [
    "Üstad mahpuslara çok güzel bir tavsiye veriyor: Bu musibetten intikamınızı alın. Bir dakikalık intikam zevki ya da bir iki saatlik bir sefahat sizi yıllarca bu hapse soktu, dünyanızı zindana çevirdi.",
    "Şimdi siz de bu musibete inat, hapisteki bir iki saati bir iki günlük ibadete, birkaç yıllık cezayı yirmi otuz yıllık kalıcı bir ömre çevirin. Dünyada ağladınız; ahiret hayatınızı güldürün. Hapishaneyi bir terbiye yeri yapın ve vatana, millete terbiyeli, güvenilir, faydalı insanlar olarak dönün.",
    "Yöneticiler de, suçlu ve zararlı sandıkları bu insanları mübarek bir dershanede çalışan talebeler olarak görsünler ve Allah’a şükretsinler. Musibetin intikamı, ondan daha büyük bir hayır çıkarmaktır."
  ], "ornek": [
    "Bir futbolcu sezon başında yedek kulübesine düşüyor. Biri bu durumda küser, antrenmanlara gönülsüz gelir. Öbürü “Madem oynamıyorum, o zaman herkesten fazla çalışacağım” der. Sezonun sonunda kadroya giren ikincisi oluyor. Kulübenin intikamını, kulübeyi bir antrenman sahasına çevirerek alıyor.",
    "Bir genç bir hata yüzünden ehliyetine el konuyor ve aylarca otobüsle işe gitmek zorunda kalıyor. Önce çok sinirleniyor. Sonra otobüsteki kırk dakikayı Kur’ân dinlemeye, sure ezberlemeye ayırıyor. Ehliyetini geri aldığında üç sure ezberlemiş oluyor. Ceza, onun için bir kazanca dönüşüyor."
  ]}
 ],
 "sorular": [
  "Ölümü bir darağacı gibi mi, yoksa bir terhis tezkeresi gibi mi görüyoruz? Bunu ne değiştirir?",
  "Bugün bize “zehirli tatlı” uzatan birinci heyet kimler ya da neler? İkinci heyetin sesini nereden duyuyoruz?",
  "Dünyada küçük bir tehlikeden hemen kaçtığımız hâlde, ahiret tehlikesini neden bu kadar hafife alıyoruz?",
  "Başına gelen bir musibetten Üstad’ın dediği gibi “intikam aldığın” oldu mu?"
 ],
 "kaynaklar": [
  "Bediüzzaman Said Nursî, Asâ-yı Mûsâ, Birinci Kısım (Meyve Risalesi), İkinci Mes'elenin Hülâsası. Risale metni eRisale’den (s. 24-27), lügatler bizim.",
  "İlgili: Sözler, Gençlik Rehberi (aynı temsil).",
  "Açıklamalar ve örnekler kendi cümlelerimizle."
 ]
})

# =====================================================================
# 5. ders: Dördüncü Mes'ele (s. 32-33). (4. ders, Üçüncü Mes'ele, sırada.)
# Metin ve lügatler gençler dersiyle aynı: araclar/gencler/yap_asa4.py içindeki P1-P9 (eRisale ile birebir doğrulandı).
# Açıklamalarda iki sohbet kaydından faydalanıldı: isim verilmedi, kaynağı belirsiz rivayetler alınmadı.
# =====================================================================
_G = {}
for _s in open(os.path.join(BURA, '..', 'gencler', 'yap_asa4.py'), encoding='utf8'):
    if _s.startswith('P') and ' = "' in _s:
        exec(_s, _G)
DERSLER.append({
 "id": "asa-yi-musa-5",
 "kitap": "Asâ-yı Mûsâ",
 "baski": "sayfalar eRisale’ye göre",
 "baslik": "Dördüncü Mesele: Dünya Savaşından Büyük Dava",
 "ozet": "Dördüncü Mesele: İkinci Dünya Savaşı sürerken herkes radyo başında, Üstad ise hiç sormuyor. İç içe daireler, büyük dairenin cazibesi, zulme taraftar olmak, dünya kadar ebedî bir mülkün davası ve o davayı kazandıran avukat.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "tamMetin": {"ad": "Dördüncü Mes'ele’nin tam metni (eRisale)", "url": "https://www.erisale.com/tr/asa-yi-musa/birinci-kisim-meyve-risalesi-dorduncu-mesele"},
 "okunus": {},
 "plan": {
  "baslik": "Sohbet planı",
  "acilis": "Bir maç ya da bir son dakika haberi için bütün işini bıraktığın oldu mu? Peki o bilgi bugün sana ne kazandırdı?",
  "noktalar": [
   {"mesaj": "Dünya altüst, insanlar namazı bırakıp radyoya koşuyor; Üstad yedi yıl boyunca bir kez bile sormuyor.", "hikaye": "Cebimizdeki canlı yayın: Haber artık bize koşuyor.", "bolum": 1},
   {"mesaj": "İç içe daireler: En küçük dairede en büyük vazife. Herkesin dairesi farklıdır.", "hikaye": "Köy kahvesinde hükümet kurup yıkmak.", "bolum": 2},
   {"mesaj": "Büyük dairenin cazibesi ömrü öldürür ve insanı zulme ortak eder.", "hikaye": "Almancılar ve İngilizciler: savaşı derbi gibi izlemek.", "bolum": 3},
   {"mesaj": "Savaştan büyük dava: Dünya kadar ebedî bir mülkü kazanmak ya da kaybetmek.", "hikaye": "Bir dönüm, yüz dönüm, bir milyon dönüm: kaç avukat tutarsın?", "bolum": 4},
   {"mesaj": "Davayı kazandıran avukat: tahkikî iman. Merakı doğru yere çevirmek.", "hikaye": "Telefondaki ekran süresi ve amel defteri.", "bolum": 5},
   {"mesaj": "Hapisten umut: Çelik kale ve ıslahhâne.", "hikaye": "Denizli’de değişen mahpuslar.", "bolum": 6}
  ],
  "kapanis": "Merak bir nimettir; mesele onu nereye harcadığımız. Bu hafta merakımızı bir kere de olsa “Benim akıbetim ne olacak, imanım sağlam mı?” sorusuna çevirelim ve o soruya bir sayfa Risale ile cevap arayalım."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Bu mesele Meyve Risalesi’nin en çok okunan bölümlerinden biri, çünkü konusu her asırda yeniden yaşanıyor: Dünyada büyük olaylar olurken insan neyle meşgul olmalı?",
    "Önce kısa bir tarih: Üstad 1936’dan 1943’e kadar Kastamonu’da sürgündeydi. İkinci Dünya Savaşı 1939’da orada iken başladı. Talebelerinin sorusu savaşın ellinci gününde, Kastamonu’da soruldu. 1943 sonbaharında Denizli Hapishanesi’ne götürüldü, 15 Haziran 1944’te beraat etti. Bu cevap da Denizli’de yazılan Meyve Risalesi’ne girdi.",
    "Derste iki soru ve iki cevap var: Bununla uğraşmanın zararı ne? Ve bundan daha büyük bir olay var mı?"
  ]},
  {"baslik": "Dünya yanarken radyo başı", "sayfa": 32, "metin": [_G['P1']], "aciklama": [
    "İkinci Dünya Savaşı 1 Eylül 1939’da Almanya’nın Polonya’ya saldırmasıyla başladı ve 2 Eylül 1945’e kadar, tam altı yıl sürdü. Bir yanda Almanya, İtalya ve Japonya; öbür yanda İngiltere, Fransa, Sovyetler, Amerika ve Çin. On milyonlarca insan öldü; şehirler bombalarla harabeye döndü, sonunda iki atom bombası atıldı. İnsanlık tarihinin en kanlı savaşıydı.",
    "Türkiye savaşa girmedi, ama herkes tedirgindi: Savaş bize de sıçrar mı? O zaman haberin tek hızlı yolu radyoydu; radyo da kahvehanelerde ve bazı evlerde vardı. Haber saatleri bazen namaz vaktine denk geliyordu ve bir kısım dindar, hatta âlim insanlar cemaati ve camiyi bırakıp radyo başına koşuyordu.",
    "Üstad ise ilk elli gün bir kez bile sormamış. Parantez içindeki not bunun bir anlık tavır olmadığını gösteriyor: Yedi yıl geçmiş, hâl aynı. Talebeler soruyor: Bundan daha büyük bir olay mı var? Yoksa bununla uğraşmanın bir zararı mı var?"
  ], "ornek": [
    "1940’larda haber, günün belli saatlerinde radyodan gelirdi; ertesi gün de gazeteden okunurdu. Bugün haber saniyesinde, görüntülü olarak cebimizde. Bir ülkede bir patlama olsa iki dakika sonra telefonumuz titriyor. O zaman insanlar radyoya koşuyordu; bugün haber bize koşuyor. Üstad’ın cevabı bu yüzden bugün daha da önemli.",
    "Bir dünya kupası maçı düşün. O akşam herkes ekran başında; maç uzatmaya gidiyor, yatsı vakti geçiyor, kimse fark etmiyor. Ertesi sabah skoru herkes biliyor. Ama bir hafta sonra o maçın kimseye bir kazancı kalmamış oluyor. Talebelerin sorusu tam bu: Bu kadar emek neye?"
  ]},
  {"baslik": "İç içe daireler", "metin": [_G['P2']], "aciklama": [
    "Üstad’ın ilk cümlesi bütün dersin özeti: Ömür sermayesi çok az, lüzumlu işler çok fazla. Ahiret ebedî; dünya ömrü elli, altmış, bilemedin yüz yıl.",
    "Sonra iç içe halkalar: En içte kalp ve mide, yani insanın kendi iç dünyası ve bedeni. Sonra evi ve ailesi, mahallesi ve şehri, vatanı, bütün insanlık ve bütün canlılar. Her dairede bir vazife olabilir; ama en küçük dairede en büyük ve kalıcı vazife var, en büyük dairede ise küçük ve arada bir yapılan vazife. Ters orantı.",
    "En küçük daire kalptir. Kalbi haramdan, kinden, şüpheden korumak; ona iman ve zikirle bakmak; bu bir dünya kadar büyük bir vazifedir. Büyük dairede de vazifemiz var ama arada bir: olaylardan ibret almak, mazlumlara dua etmek, elimizden gelen yardımı yapmak.",
    "Bir incelik: Herkesin dairesi aynı değildir. Bir devlet adamının, bir diplomatın, bir gazetecinin vazifesi zaten büyük dairededir; orası onun kendi işidir ve onu bırakması doğru olmaz. Bu, farz-ı kifaye gibidir: Birileri mutlaka yapmalı. Ama o dairede hiçbir etkisi olmayan birinin sabah akşam onunla uğraşıp kendi dairesindeki farz vazifeleri ihmal etmesi, Üstad’ın uyardığı şeydir."
  ], "ornek": [
    "Durgun bir suya bir taş at. Taşın düştüğü yerde küçük bir halka oluşur, sonra büyükleri yayılır. Taşa en yakın halka en güçlüsüdür; dışa doğru gittikçe zayıflar. Bizim etkimiz de böyle: En çok kendi kalbimizi, sonra evimizi değiştirebiliriz.",
    "Bir köy kahvesinde akşam olunca masalarda hükümetler kurulur, yıkılır; savaşlar kazanılır, kaybedilir. Saatler geçer. Oysa o masadakilerin hiçbirinin sözü Ankara’ya da, Washington’a da ulaşmaz. Aynı saatlerde evde bir çocuk babasıyla konuşmayı bekliyor, bir komşu bir hatır sorulmasını bekliyor. Asıl söz geçen yer orası."
  ]},
  {"baslik": "Büyük dairenin cazibesi ve zulme ortaklık", "metin": [_G['P3']], "aciklama": [
    "Büyük daire çekicidir. Bu çekicilik insanı küçük dairesindeki lüzumlu hizmetten koparır, faydasız işlerle meşgul eder. Hayat sermayesi boşa gider; Üstad’ın ifadesiyle kıymetli ömür kıymetsiz şeylerde “öldürülür”.",
    "İkinci zarar daha tehlikeli: Savaşı merakla takip eden, kalbiyle bir tarafı tutar; sonra onun zulmünü hoş görür ve böylece zulmüne ortak olur. O yıllarda Türkiye’de “Almancılar” ve “İngilizciler” diye iki taraf oluşmuştu; insanlar savaşı bir derbi gibi takip ediyordu. Oysa her iki taraf da şehirleri bombalıyor, çoluk çocuk demeden insan öldürüyordu. Birinin zaferini alkışlayan, o bombalardaki zulme gönlüyle ortak oluyordu.",
    "Kur’ân bu konuda açık: “Zulmedenlere meyletmeyin; sonra size ateş dokunur.” (Hûd, 113) Âlimlerin meşhur kaidesi de şudur: Zulme rıza zulümdür.",
    "Bir ölçü daha: Caiz olan eğlenceler ve meşguliyetler bile, aile geçimini, namazı, okulu, işi aksatmayacak kadar olmalı. Farzı terk ettiren bir meşguliyet, ne kadar masum görünse de caiz olmaktan çıkar. Efendimiz şöyle buyurmuş: “Kişinin kendisini ilgilendirmeyen şeyi bırakması, Müslümanlığının güzelliğindendir.” (Tirmizî)"
  ], "ornek": [
    "Bir derbi akşamı iki taraftar birbirine giriyor. Kendi takımının oyuncusu rakibe faul yapınca “Helal olsun!” diyor, karşı takımınki yapınca “Kırmızı kart!” diye bağırıyor. Aynı hareket, hangi formayla yapıldığına göre iyi ya da kötü oluyor. Savaşları da böyle izlersek, bir gün kendi tarafımızın masumlara yaptığına “helal olsun” der hâle geliriz.",
    "Bir genç bir akşam internette bir siyasi kavgayı izlemeye başlıyor. Önce sadece okuyor, sonra bir tarafın videolarını beğeniyor, sonra o tarafın hakaret dolu yorumlarına gülüyor. Bir saat sonra o gece okuması gereken dersi de, yatsı namazını da unutmuş. Üstad’ın iki zararı aynı akşam yaşanmış: Ömür gitti, kalp kirlendi."
  ]},
  {"baslik": "Savaştan büyük dava", "sayfa": 32, "metin": [_G['P4'], _G['P5']], "aciklama": [
    "Şimdi birinci soruya cevap: Evet, bu savaştan, hatta bütün dünyaya hâkim olma kavgasından daha büyük bir dava var. O kadar büyük ki, Almanya ve İngiltere kadar gücü ve serveti olan biri, aklı da varsa hepsini bu davayı kazanmak için hiç düşünmeden harcardı.",
    "Bu dava şu: Herkes, iman karşılığında yeryüzü kadar büyük, bağlarla, köşklerle süslü, hiç bitmeyecek bir mülkü kazanacak ya da kaybedecek. Bunu peygamberler, evliya ve hakikati araştıran âlimler, Allah’ın binlerce vaadine dayanarak hep birlikte haber vermiş; bir kısmı da kalp gözüyle görmüş.",
    "Bu davanın belgesi imandır. Bu asırda maddecilik, yani “sadece madde var” düşüncesi, bir salgın hastalık gibi yayıldı ve birçok insana bu davayı kaybettirdi. Efendimiz ahir zamanın fitnelerini anlatırken buyurmuş ki: Öyle fitneler gelecek ki kişi mümin olarak sabahlayıp kâfir olarak akşamlayacak (Müslim). İman, korunması gereken bir hazinedir.",
    "Üstad’ın son sorusu çok sarsıcı: Bu davayı kaybeden birine bütün dünya saltanatı verilse, kaybının yerini doldurabilir mi? Bir hesap yapalım: Bir insana bin yıl ömür ve bir padişahın bütün nimetleri verilse, bu sonsuzun yanında yine de sıfırdır. Çünkü en büyük sayı bile sonsuza bölününce sıfır çıkar."
  ], "ornek": [
    "Bir dönümlük bir arsan mahkemelik olsa, iyi bir avukat tutarsın. Yüz dönüm olsa bir avukatla yetinmez, üç dört avukat tutarsın. Bir milyon dönüm olsa, elli avukat bile az gelir. Peki dava, yeryüzü kadar büyük ve hiç bitmeyecek bir mülk üzerine olsa? O zaman her davasını kazanan en iyi avukatı bulmak, insanın en büyük derdi olmalı.",
    "Bir çocuk ilkokul, ortaokul, lise, üniversite derken hayatının ilk yirmi beş yılını okumakla geçiriyor. Neden? Kalan otuz kırk yılı iyi geçsin diye. Bu fani hayat için bu kadar hazırlık yapıyorsak, sonsuz bir hayat için ne kadar hazırlık yapmamız gerekir? Bu hesabı bir kere de olsa yapmak lazım."
  ]},
  {"baslik": "Davayı kazandıran avukat", "sayfa": 33, "metin": [_G['P6'], _G['P7']], "aciklama": [
    "Böyle bir davayı kazandıracak hizmetleri bırakıp, sanki dünyada sonsuza kadar kalacakmış gibi dışarıdaki boş işlerle uğraşmak, Üstad’a göre tam bir akılsızlık. Yüz kat daha fazla aklımız olsa, onu da bu vazifeye harcamamız lazım.",
    "Sonra hapishanedeki yeni arkadaşlarına sesleniyor: Bu davayı yüzde doksan kazandıran avukat Risale-i Nur’dur. Yirmi yılda yirmi bin kişinin eline davanın belgesini, yani “îmân-ı tahkîkî”yi vermiş. Tahkikî iman, “neden” sorusuna cevabı olan, delille sağlamlaşmış imandır. Risale-i Nur da bunu kendinden değil, Kur’ân’ın manevî mucizesinden alır.",
    "Kur’ân bu davayı bir ticaret olarak anlatır: “Ey iman edenler! Sizi elem dolu bir azaptan kurtaracak bir ticaret göstereyim mi? Allah’a ve Peygamberine iman eder, mallarınızla ve canlarınızla Allah yolunda gayret edersiniz. Bilirseniz bu sizin için daha hayırlıdır.” (Saff, 10-11)",
    "Merak kötü bir şey değil; Allah’ın verdiği bir duygu. Mesele onu nereye harcadığımız. Savaşın sonunu merak ettiğimiz kadar, kendi akıbetimizi de merak etsek: Kabrim nasıl olacak, imanım sağlam mı? İşte o zaman merak, bizi davayı kazandıracak yere götürür."
  ], "ornek": [
    "Telefonlarda bir ekran süresi bölümü var: Hangi uygulamada kaç saat geçirdiğimizi gün gün gösteriyor. Kur’ân bize çok daha hassas bir kayıttan haber veriyor: “Üzerinizde bekçiler, değerli yazıcılar var; yaptıklarınızı bilirler.” (İnfitâr, 10-12) Bir gün o istatistik önümüze konacak. Telefondaki rapora bakıp şaşırıyorsak, o rapora bakınca ne diyeceğiz?",
    "Kur’ân’da Allah “kendini kınayan nefse” yemin eder (Kıyâme, 2). Pişmanlık, burada fayda veren bir nimettir: Bir gece boşa gitti diye üzülen, ertesi gün düzeltebilir. Ama kabre girdikten sonra “Şunu yapacaktım, bunu okuyacaktım” demenin bir faydası yok. Pişmanlığı ahirete bırakmamak için bugün hesap yapmak lazım."
  ]},
  {"baslik": "Çelik kale ve ıslahhâne", "metin": [_G['P8'], _G['P9']], "aciklama": [
    "On sekiz yıldır düşmanlar ve maddeciler hilelerle devletin bazı ileri gelenlerini kandırmış, Üstad’ı ve talebelerini defalarca hapse attırmış. Ama Risale-i Nur bir çelik kale gibi: Yüz otuz risalesinden ancak iki üçüne, örneğin tesettür gibi Kur’ân hükümlerini anlatan birkaç kısma dokunabilmişler. Demek avukat tutmak isteyene bu avukat yeter.",
    "Sonra bir teselli ve bir müjde: Korkmayın, Risale-i Nur yasaklanmaz; milletvekillerinin ve devlet büyüklerinin elinde bile serbestçe dolaşıyor. İnşallah bir gün mutlu müdürler ve memurlar, hapishaneleri gerçek birer ıslahhâneye çevirmek için bu nurları mahpuslara ekmek ve ilaç gibi dağıtacaklar.",
    "Hapishane, adı üstünde, insanı ıslah etmek için var. Ama insan oradan yeni suç yolları öğrenerek çıkarsa, maksat tersine dönmüş olur. Üstad’ın ilacı iman dersidir. Bu umut Denizli’de hemen gerçekleşti: Üstad’ın anlatımına göre Meyve Risalesi hapishaneye girdikten sonra birkaç ay içinde iki yüzden fazla mahpus dindar ve uslu insanlara dönüştü."
  ], "ornek": [
    "Bir genç bir hata yüzünden birkaç yıl hapse giriyor. İlk aylarında koğuşta kumar oynayanlarla, yeni dolandırıcılık yolları anlatanlarla oturuyor. Sonra bir mahpus arkadaşı ona bir kitap uzatıyor. Okudukça namaza başlıyor, koğuştaki gençlere de okumaya başlıyor. Çıktığında annesi onu tanıyamıyor: Giren biriydi, çıkan bambaşka biri. Üstad’ın “ıslahhâne” dediği budur.",
    "Ekmek ve ilaç benzetmesi boşuna değil. Ekmek her gün lazım; bir gün yemezsen acıkırsın. İlaç da hastalık varken lazım; bırakırsan hastalık geri döner. İman dersleri de kalbin hem ekmeği hem ilacıdır: Her gün biraz, ve hastalık geçene kadar bırakmadan."
  ]}
 ],
 "sorular": [
  "Hayatında büyük dairenin cazibesine kapılıp küçük dairendeki bir vazifeyi ihmal ettiğin oldu mu?",
  "Senin işin ya da konumun gereği büyük dairede bir vazifen var mı? Yoksa sadece seyirci misin?",
  "Bir haber ya da bir kavga izlerken farkında olmadan bir tarafın zulmünü hoş gördüğün oldu mu?",
  "Merakını kendi akıbetine çevirsen, bu hafta hangi soruya cevap arardın?"
 ],
 "kaynaklar": [
  "Bediüzzaman Said Nursî, Asâ-yı Mûsâ, Birinci Kısım (Meyve Risalesi), Dördüncü Mes'ele. Risale metni eRisale’den (s. 32-33), lügatler bizim.",
  "Âyetler (meal): Hûd, 113; Saff, 10-11; İnfitâr, 10-12; Kıyâme, 2.",
  "Hadisler: “Kişinin kendisini ilgilendirmeyen şeyi bırakması, Müslümanlığının güzelliğindendir”: Tirmizî, Zühd 11; İbn Mâce, Fiten 12. Fitne zamanında “mümin olarak sabahlayıp kâfir olarak akşamlamak”: Müslim, Îmân 186.",
  "Tarih: İkinci Dünya Savaşı 1 Eylül 1939 – 2 Eylül 1945. Üstad Kastamonu’da 1936-1943, Denizli Hapishanesi’nde 1943 sonbaharı – 15 Haziran 1944 (beraat).",
  "Denizli Hapishanesi’ndeki değişim: Üstad’ın kendi anlatımı (Şuâlar ve Tarihçe-i Hayat).",
  "Açıklamalarda iki sohbet kaydından faydalanıldı; kaynağı belirsiz rivayetler alınmadı. Örnekler kendi cümlelerimizle."
 ]
})

for D in DERSLER:
    D['kilit']['kod'] = ozet(D['id'])
    js = UST.format(baslik=D['baslik']) + 'RISALE.dersEkle(' + json.dumps(D, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{D['id']}.js", 'w').write(js)
    say = sum(len(x) for b in D['bolumler'] for k in ('metin', 'aciklama', 'ornek') for x in b.get(k, []))
    print(D['id'], 'toplam', say)
