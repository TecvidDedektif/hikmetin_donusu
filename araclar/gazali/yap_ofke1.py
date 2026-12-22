# Gazâlî – Öfke, Kin ve Haset 1 (İhyâ 3/163-168)
# Kullanım: python3 yap_ofke1.py KOD   (kod dosyaya yazılmaz, sadece özeti)
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Gazâlî – Öfke, Kin ve Haset'
KITAP = 'İhyâü Ulûmi’d-Dîn'
BASKI = 'sayfalar Dâru’l-Ma’rife baskısına göre (3. cilt)'
KILIT_NOT = 'Mecit kardeşin Gazâlî hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'
KAYNAK_ORTAK = [
    'Gazâlî, İhyâü Ulûmi’d-Dîn, Kitâbu Zemmi’l-Gadab ve’l-Hıkd ve’l-Hased (Dâru’l-Ma’rife, Beyrut, 3. cilt). Metin, Arapça aslından bizim yaptığımız sade bir çeviridir; bazı yerler kısaltılmıştır. Arapça dijital metin: OpenITI külliyatı (Shamela 9472).',
    'Hadislerin değerlendirmesi: Hâfız Irâkî, el-Muğnî an hamli’l-esfâr (İhyâ’daki hadislerin tahrici). Senedi zayıf olan rivayetler metne alınmadı.',
]

D1 = {
 "id": "ofke-kin-haset-1",
 "grup": GRUP, "kitap": KITAP, "baski": BASKI,
 "baslik": "Öfke, Kin ve Haset 1: Öfke Nedir?",
 "ozet": "Gazâlî’nin yeni kitabına başlıyoruz: Öfke, kin ve haset. “Öfke, kalpte küllerin altında saklanan bir kordur.” “Öfkelenme” tavsiyesi, asıl pehlivan kimdir, öfkenin hakikati, üç derecesi ve insanın yüzünde, dilinde, elinde ve kalbinde bıraktığı izler.",
 "kilit": {"kod": None, "not": KILIT_NOT},
 "okunus": {
  "وَالْكَاظِمِينَ الْغَيْظَ وَالْعَافِينَ عَنِ النَّاسِ وَاللّٰهُ يُحِبُّ الْمُحْسِنِينَ": "Ve’l-kâzımîne’l-gayza ve’l-âfîne ani’n-nâs, vallâhu yuhibbu’l-muhsinîn."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Dilin Âfetleri kitabını bitirdik. Gazâlî’nin İhyâ’sında hemen ardından gelen kitap, kalbin üç hastalığını anlatır: öfke, kin ve haset. Bu, İhyâ’nın “helâk edici şeyler” bölümünün beşinci kitabıdır.",
    "Neden bu sıra? Çünkü dilin âfetlerinin çoğu kalpten gelir. Gıybetin, lanetin, kötü sözün arkasında çoğu zaman bir öfke, bir kin ya da bir kıskançlık vardır. Dili tedavi ettikten sonra kaynağa iniyoruz.",
    "Gazâlî kitabın planını şöyle çiziyor: Önce öfkenin kötülüğü ve hakikati; sonra öfkenin kökten sökülüp sökülemeyeceği, onu tetikleyen sebepler, öfke geldiğinde ilacı, öfkeyi yutmanın ve hilmin fazileti. Sonra kin ve affın fazileti. En sonda da haset: tarifi, sebepleri ve ilacı.",
    "Bu ilk derste öfkenin ne olduğunu, neden kötülendiğini ve insanda nasıl üç farklı derecede bulunduğunu okuyacağız. Her zamanki gibi metin Arapça aslından bizim sade çevirimizdir; hadislerde sadece sahih olanları aldık."
  ]},
  {"baslik": "Küllerin altındaki kor", "sayfa": 163, "metin": [
    "Bil ki öfke, Allah’ın tutuşturulmuş ateşinden alınmış bir alevdir; kalplerin üzerine çıkan o ateşten. Kalbin kıvrımlarında, küllerin altındaki kor gibi gizlenir. Her inatçı zorbanın kalbinde gömülü kibir onu, çakmak taşının demirden ateş çıkarması gibi dışarı çıkarır.",
    "Yakîn nuruyla bakanlara şu açığa çıkmıştır: İnsanda lanetli şeytana çeken bir damar vardır. Öfkenin ateşi kimi kışkırtırsa, onda şeytanla akrabalık güçlenmiş demektir. Çünkü şeytan şöyle demişti: “Beni ateşten yarattın, onu ise çamurdan yarattın.” (A‘râf, 12) Çamurun şanı sükûnet ve vakardır; ateşin şanı ise alevlenmek, tutuşmak, hareket ve çalkantıdır.",
    "Öfkenin meyvelerinden biri kin ve hasettir. Helâk olanlar bu ikisiyle helâk oldu, bozulanlar bu ikisiyle bozuldu. Bunların kaynağı da öyle bir et parçasıdır ki o düzelince bütün beden düzelir.",
    "Kin, haset ve öfke kulu helâk yerlerine sürüklediğine göre, onların tehlikelerini ve kötülüklerini bilmeye ne kadar muhtaçtır! Ta ki onlardan sakınsın, kalpte varsa onları uzaklaştırsın, kök salmışsa tedavi etsin. Çünkü şerri bilmeyen ona düşer. Şerri bilen için de bilmek yetmez; onu defedecek yolu da bilmesi gerekir."
  ], "aciklama": [
    "Gazâlî’nin ilk benzetmesi bir ocak başı tablosu: Küllerin altında kor. Dışarıdan bakınca ateş sönmüş sanırsın; ama bir rüzgâr eser, bir çubuk dokunur ve kor yeniden alevlenir. Öfke de kalpte böyle durur. Sakin günlerimizde yok sanırız; ama bir söz, bir bakış ve alev.",
    "Çamur ile ateş benzetmesi de çok derin. İnsan topraktan yaratılmıştır; toprağın tabiatı sükûnettir. Şeytan ateştendir; ateşin tabiatı çalkantıdır. Öfkelendiğimizde, farkında olmadan topraktan uzaklaşıp ateşe yaklaşırız.",
    "“O et parçası” sözüyle Gazâlî sahih bir hadise işaret ediyor: “Dikkat edin! Bedende bir et parçası vardır; o düzelirse bütün beden düzelir, o bozulursa bütün beden bozulur. Dikkat edin, o kalptir.” (Buhârî, Müslim)",
    "Son cümle bütün kitabın metodu: Hastalığı bilmek yetmez, ilacını da bilmek gerekir. Gazâlî bu kitapta bize ikisini de verecek."
  ], "ornek": [
    "Bir anne çocuklarına çok sakin davranan biri olarak tanınır. Ama bir gün çok yorgun, sınavdan düşük not almış bir çocuk ve dağınık bir oda… Bir anda sesi yükselir. Sonra kendisi de şaşırır: “Bu öfke nereden çıktı?” Gazâlî cevap veriyor: Küllerin altında hep vardı.",
    "Trafikte, birinin önümüze kırdığı bir an. Bir saniye içinde kalp atışımız hızlanır, elimiz kornaya gider, ağzımızdan söylemeyeceğimiz sözler çıkar. Ateş işte böyle bir anda tutuşur."
  ]},
  {"baslik": "“Öfkelenme!”", "sayfa": 163, "metin": [
    "Allah Teâlâ şöyle buyurur: “Hani inkâr edenler kalplerine hamiyyeti, câhiliye hamiyyetini yerleştirmişlerdi de Allah, Resûlüne ve müminlere sekînetini indirmişti.” (Fetih, 26) Allah, kâfirleri bâtıl yere öfkeden doğan hamiyyetle kötülemiş; müminleri de Allah’ın onlara indirdiği sekînet ile övmüştür.",
    "Ebû Hureyre şöyle anlatır: Bir adam, “Ey Allah’ın Resûlü! Bana bir amel emret, ama az olsun” dedi. Efendimiz, “Öfkelenme!” buyurdu. Adam isteğini tekrar etti; Efendimiz yine “Öfkelenme!” buyurdu. (Buhârî)",
    "İbn Mes‘ûd’un rivayetine göre Efendimiz şöyle sordu: “Sizce pehlivan kimdir?” “Adamların yere seremediği kimsedir” dedik. Şöyle buyurdu: “Hayır. Pehlivan, öfke anında nefsine hâkim olandır.” (Müslim) Ebû Hureyre de şöyle rivayet eder: “Güçlü kimse, güreşte rakibini yenen değildir. Güçlü kimse, öfke anında nefsine hâkim olandır.” (Buhârî, Müslim)",
    "Abdullah b. Mübârek’e, “Güzel ahlâkı bize tek bir kelimede topla” dediler. “Öfkeyi bırak” dedi. Hz. Ömer de hutbelerinde şöyle derdi: “Sizden tamahtan, hevadan ve öfkeden korunan kurtuluşa ermiştir.”",
    "Ömer b. Abdülazîz’e Kureyş’ten bir adam ağır sözler söyledi. Ömer uzun süre başını önüne eğdi, sonra şöyle dedi: “Şeytanın beni sultanlığın gücüyle kışkırtmasını, böylece bugün senden, yarın senin benden alacağın şeyi almamı mı istedin?”",
    "Gazâlî, kitabın ilerisinde öfkeyi yutmanın faziletini anlatırken, Allah’ın müminleri övdüğü şu âyeti zikreder:",
    "وَالْكَاظِمِينَ الْغَيْظَ وَالْعَافِينَ عَنِ النَّاسِ وَاللّٰهُ يُحِبُّ الْمُحْسِنِينَ ((“Onlar öfkelerini yutarlar ve insanları affederler. Allah iyilik yapanları sever.” Âl-i İmrân, 134))"
  ], "aciklama": [
    "Bir sahâbî Efendimiz’den kısa bir tavsiye istiyor ve tek kelimelik bir cevap alıyor: “Öfkelenme!” Tekrar soruyor, yine aynı cevap. Neden bu kadar kısa? Çünkü öfke, pek çok günahın kapısıdır. Öfkeyi kontrol eden, dilini, elini ve kalbini de kontrol etmiş olur.",
    "Ama “Öfkelenme” emri, hiç öfke hissetme demek değildir; çünkü öfke insanın yaratılışında vardır. Âlimler bunu şöyle anlamışlardır: Öfkeye yol açan sebeplerden uzak dur ve öfkelendiğinde ona uyma, onun istediğini yapma.",
    "Pehlivan hadisi bizim güç anlayışımızı tersine çeviriyor. Biz güçlüyü, karşısındakini yenen sanırız. Efendimiz diyor ki: Asıl güçlü, kendini yenendir. Çünkü dışarıdaki rakibi yenmek kolaydır; içerideki öfkeyi yenmek zordur.",
    "Ömer b. Abdülazîz’in cevabı çok derin: Halife olarak o adamı cezalandırabilirdi. Ama düşündü: Bugün ben ondan intikam alırsam, kıyamet günü o benden alacak. Güç elimdeyken intikam almamak, gerçek güçtür."
  ], "ornek": [
    "Bir baba, oğlunun okuldan aldığı uyarı mektubunu okuyor. İçinde bir fırtına kopuyor. Ama derin bir nefes alıyor, “Sonra konuşalım” diyor ve odasına çekiliyor. Bir saat sonra sakin bir şekilde oğluyla oturuyor. O an, Efendimiz’in tarif ettiği “pehlivan” odur.",
    "Bir müdür, kendisine hakaret eden bir çalışanını o an işten atabilir. Ama bekliyor, ertesi gün konuşuyor. Belki çalışanın evinde bir sorun vardı. Ömer b. Abdülazîz’in sabrı, bugün bir iş yerinde de bir insanı kurtarabilir."
  ]},
  {"baslik": "Öfke nedir?", "sayfa": 165, "metin": [
    "Bil ki Allah Teâlâ hayvanı, bedeninin içinden ve dışından gelen sebeplerle bozulmaya ve ölüme açık olarak yarattığı için, ona kendisini bozulmaktan koruyacak ve Kitabında bildirdiği belli bir ecele kadar helâkten uzak tutacak şeyler de vermiştir.",
    "İç sebebe karşı ona gıdayı ve gıdaya karşı bir iştahı verdi. Dış sebeplere, yani kılıç, mızrak ve onu hedef alan diğer helâk edicilere karşı da içinden kabaran ve bu tehlikeleri ondan uzaklaştıran bir kuvvete ve hamiyyete muhtaç oldu. Bunun için Allah öfke tabiatını yarattı ve onu insanın yaratılışına yerleştirdi.",
    "İnsan bir amacından, bir maksadından alıkonulduğunda öfke ateşi tutuşur ve öyle bir kaynar ki kalbin kanı kaynar, damarlara yayılır ve bedenin üst kısımlarına yükselir; tıpkı ateşin yükselmesi ve tencerede kaynayan suyun yükselmesi gibi. Bu yüzden yüze akar; yüz ve gözler kızarır.",
    "Kan, ancak insan kendisinden aşağıdakine öfkelenip ona gücünün yettiğini hissedince dışa yayılır. Öfke kendisinden üstün birine karşı olur ve intikamdan ümidini keserse, kan derinin yüzeyinden kalbin içine çekilir ve hüzne dönüşür; bu yüzden yüz sararır. Öfke kendi dengi olan birine karşıysa, kan bir çekilir bir yayılır; yüz bir kızarır bir sararır ve insan karışır.",
    "Kısacası öfke kuvvetinin yeri kalptir. Anlamı, intikam isteğiyle kalp kanının kaynamasıdır."
  ], "aciklama": [
    "Gazâlî burada bir hekim gibi konuşuyor: Öfke, aslında bir koruma kuvvetidir. Acıkınca yemek istememiz bizi korur; tehlike gelince öfkelenmemiz de bizi korur. Yani öfke kendi başına kötü değildir; Allah onu bir sebeple yaratmıştır.",
    "Yüzün kızarması ve sararması hakkındaki gözlemi çok ince: Kendimizden zayıfa öfkelenince yüzümüz kızarır; çünkü gücümüz yeter. Bir üstümüze öfkelenip bir şey yapamayınca yüzümüz sararır ve öfke içimize, hüzne döner. Dengimize öfkelenince bir kızarır bir sararırız.",
    "Bu gözlem bize bir şey öğretir: Öfkemiz çoğu zaman gücümüzün yettiği kişilere yönelir. Patronumuza kızarız ama susarız; eve gelince çocuğumuza bağırırız. Gazâlî’nin anlattığı kan, işte böyle aşağıya doğru akar.",
    "Peygamber Efendimiz de öfkenin bedene etkisini görmüştü. Huzurunda iki kişi birbirine sövüyordu; birinin yüzü kızarmış, boyun damarları şişmişti. Efendimiz şöyle buyurdu: “Ben bir söz biliyorum ki onu söylese, bu hâli giderdi: Eûzü billâhi mine’ş-şeytâni’r-racîm.” (Buhârî, Müslim)"
  ], "ornek": [
    "Bir öğrenci, öğretmeninin haksız bir notuna çok sinirleniyor ama hiçbir şey diyemiyor. Eve gelince yüzü solgun, içi sıkıntılı. Akşam küçük kardeşi odasına girince ona bağırıyor. Gazâlî’nin anlattığı tablo tam budur: Üste karşı sararma, alta karşı kızarma.",
    "Bir anne, kendi annesinin bir sözüne kırılıyor ama saygısından susuyor. Sonra mutfakta tabakları biraz sert koyuyor. Öfke bir yerden çıkmak istiyor. Gazâlî bize önce bunu fark etmeyi öğretiyor."
  ]},
  {"baslik": "Üç derece", "sayfa": 166, "metin": [
    "İnsanlar bu kuvvette, yaratılışın başında üç derece üzeredir: eksiklik, aşırılık ve denge.",
    "Eksiklik, bu kuvvetin hiç olmaması ya da zayıf olmasıdır. Bu kötülenmiştir; hakkında “Onda hamiyyet yok” denir. Bu yüzden İmam Şâfiî şöyle demiştir: “Öfkelendirilmesi gereken bir şeyle öfkelendirildiği hâlde öfkelenmeyen, merkep gibidir.” Allah Teâlâ, Peygamber Efendimiz’in ashabını şiddet ve hamiyyetle övmüş ve şöyle buyurmuştur: “Kâfirlere karşı çetin, kendi aralarında merhametlidirler.” (Fetih, 29)",
    "Hamiyyetin zayıflığının meyveleri de kötülenmiştir: Kendi namusuna, eşine ve ailesine uzanan bir saldırıya karşı rahatsız olmamak, aşağılık kimselerin zilletine katlanmak, münkerler karşısında susmak. Peygamber Efendimiz şöyle buyurmuştur: “Sa‘d gerçekten gayretli biridir. Ben ondan daha gayretliyim. Allah da benden daha gayretlidir.” (Buhârî, Müslim)",
    "Aşırılık ise bu sıfatın galip gelip aklın ve dinin idaresinden ve itaatinden çıkmasıdır. Öyle ki insanın onunla birlikte ne basireti, ne düşüncesi, ne fikri, ne de seçimi kalır; çaresiz kalmış birinin hâline gelir.",
    "Övülen öfke ise aklın ve dinin işaretini bekleyen öfkedir: Hamiyyetin gerektiği yerde kabarır, hilmin güzel olduğu yerde söner. Onu bu denge sınırında tutmak, Allah’ın kullarını mükellef kıldığı istikamettir. Ortadaki bu doğru yol, kıldan ince ve kılıçtan keskin olan sırat-ı müstakimdir. Ona güç yetiremeyen, ona yaklaşmaya çalışsın. Çünkü hayrın hepsini yapamayan, şerrin hepsini yapmamalıdır; şerrin bir kısmı bir kısmından hafiftir."
  ], "aciklama": [
    "Bu bölüm, öfke hakkındaki en önemli bölüm. Gazâlî diyor ki: Öfkenin hiç olmaması da kötüdür. Ailesine bir saldırı olduğunda, bir zulüm gördüğünde, bir masumun hakkı yendiğinde hiçbir şey hissetmeyen insan, ölçüyü kaybetmiştir.",
    "Sa‘d b. Ubâde hadisi bunu gösteriyor: Gayret, yani namusu ve haramları korumak için duyulan haklı öfke, övülmüş bir sıfattır. Efendimiz bu sıfatın Allah’ta, kendisinde ve Sa‘d’da olduğunu söylüyor.",
    "Efendimiz’in öfkesini Hz. Âişe şöyle anlatır: “Resûlullah kendi nefsi için asla intikam almadı. Ancak Allah’ın haram kıldığı şeyler çiğnenince, Allah için intikam alırdı.” (Buhârî, Müslim) Ölçü budur: Kendi nefsimiz için değil, hak için öfkelenmek.",
    "Fetih sûresinin iki âyeti çok güzel bir denge kuruyor: Müminler aralarında merhametlidir; şiddetleri ise zulme ve inkâra karşıdır. Bugün çoğumuz tam tersini yapıyoruz: En yakınlarımıza, eşimize, çocuğumuza, kardeşimize karşı sertiz.",
    "Son cümle ise çok rahatlatıcı: Mükemmel dengeyi tutturamıyorsan, ona yaklaşmaya çalış. “Hayrın hepsini yapamayan, şerrin hepsini yapmamalıdır.” Bir günde bütün öfkemizi yenemeyiz; ama dün bağırdığımız yerde bugün sesimizi biraz alçaltabiliriz."
  ], "ornek": [
    "Bir baba, kızına sokakta laf atan birine hiçbir şey demiyor, “Boş ver, karışmayalım” diyor. Bir başka baba ise aynı durumda adamın üzerine yürüyüp kavga çıkarıyor. Gazâlî’nin ölçüsü üçüncü bir yol: Kızını korumak, gerekirse yetkilileri çağırmak, ama aklını kaybetmemek.",
    "Bir okul müdürü, öğrencilere zorbalık yapan bir çocuğu görünce gerçekten kızıyor ve gereken cezayı veriyor. Ama kendisine ait bir eşyasının kırılmasına gülümseyip geçiyor. Efendimiz’in “Kendi nefsi için değil, Allah için” ölçüsü budur."
  ]},
  {"baslik": "Öfkenin izleri", "sayfa": 166, "metin": [
    "Öfke ateşi şiddetlendiğinde sahibini kör ve sağır eder; hiçbir öğüdü duymaz. Öğüt verilse dinlemez, bilakis öfkesi artar. Aklının nuruyla aydınlanıp nefsine dönmek istese de bunu yapamaz; çünkü aklın nuru öfkenin dumanıyla söner.",
    "Öfkelenen kişinin beyni, içinde ateş yanan bir mağara gibi olur: İçi kararmış, zemini kızgın, köşeleri dumanla dolmuştur. İçinde zayıf bir kandil vardı; o da silindi ya da söndü. Orada ne bir ayak durabilir, ne bir söz işitilir, ne de bir şekil görülür. Fırtınalı bir denizde dalgaların arasında kalan bir gemi, öfkeyle çalkalanan bir nefisten daha iyi durumdadır. Çünkü gemide onu yatıştırmaya çalışan biri vardır. Kalp ise geminin kaptanıdır; öfke onu kör ve sağır edince kaptanın çaresi kalmaz.",
    "Öfkenin dıştaki izleri şunlardır: Rengin değişmesi, uzuvların titremesi, hareketlerin düzensizleşmesi, sözün ve hareketin karışması. Ağzın kenarlarında köpük belirir, gözler kızarır, burun delikleri açılır, görünüş değişir. Öfkelenen kişi o hâlde yüzünün çirkinliğini görseydi, görüntüsünün çirkinliğinden utanarak öfkesi yatışırdı. İçinin çirkinliği ise dışının çirkinliğinden daha büyüktür.",
    "Dildeki izi, aklı olanın utanacağı sövme ve çirkin sözlerdir; öfke dinince söyleyenin kendisi de utanır. Uzuvlardaki izi ise vurmak, saldırmak, yırtmak, hatta yaralamak ve öldürmektir. Eğer öfkelendiği kişi kaçarsa ya da ona gücü yetmezse, öfke sahibine döner: Kendi elbisesini yırtar, kendini tokatlar. Bazen tabağı yere çarpar, sofrayı kırar; deliler gibi hayvana ve cansız eşyaya söver, sanki akıllı birine konuşuyormuş gibi onlarla konuşur.",
    "Öfkelendiği kişiye karşı kalpteki izi ise kin, haset, kötülük beslemek, başına gelen kötülüğe sevinmek, sevincine üzülmek, sırrını ifşa etmeye ve örtüsünü yırtmaya azmetmek ve onunla alay etmektir. İşte aşırı öfkenin meyvesi budur."
  ], "aciklama": [
    "Gazâlî’nin iki benzetmesi bu dersin en akılda kalan tabloları: Dumanla dolu bir mağara ve fırtınada kaptansız bir gemi. Öfke anında aklımız işte böyledir: Görmeyiz, duymayız, düşünemeyiz. Bu yüzden öfke anında verilen kararlar çoğu zaman pişmanlıkla biter.",
    "“Öfkelenen kişi aynaya baksaydı” cümlesi çok pratik bir ilaç. Bugün bir video kaydında kendimizi öfkeli hâlde görsek, büyük ihtimalle utanırız. Gazâlî diyor ki: İçimizin hâli, o görüntüden daha çirkindir.",
    "Öfkenin dördüncü izi, yani kalpteki izi, bir sonraki derslerin konusu: kin ve haset. Öfke geçer ama izini bırakır; o iz de kindir. Bu yüzden Gazâlî bu üçünü bir kitapta topluyor.",
    "Gazâlî’nin anlattığı hayvana ve eşyaya sövme hâli, bir sahih hadiste de geçer: Bir yolculukta bir kadın, devesine kızıp ona lanet etmişti. Efendimiz, “Üzerindekileri alın ve onu bırakın; çünkü o lanetlenmiştir” buyurdu ve o deveyi kafileden ayırdı. (Müslim) Böylece öfkeyle söylenen sözün ne kadar ağır olduğunu gösterdi."
  ], "ornek": [
    "Bir adam bilgisayarı donunca klavyeye vuruyor, ekrana bağırıyor: “Yine mi sen!” Sanki bilgisayar onu duyacakmış gibi. Gazâlî’nin dokuz yüz yıl önce anlattığı “cansız eşyayla konuşmak” bugün böyle görünüyor.",
    "Bir tartışma sırasında söylenen tek bir söz: “Keşke seninle hiç evlenmeseydim!” Öfke diner, ama o söz yıllarca o evde yankılanır. Gazâlî’nin dediği gibi: Öfke dinince söyleyen de utanır; ama söz geri dönmez."
  ]}
 ],
 "sorular": [
  "En son ne zaman öfkelendin? Gazâlî’nin anlattığı izlerden hangileri sende görüldü: yüzünde mi, dilinde mi, elinde mi, kalbinde mi?",
  "Öfkeni çoğu zaman kime yöneltiyorsun: kendinden güçlülere mi, zayıflara mı? Bu derste kızarma ve sararma hakkında okuduklarımız sana ne söylüyor?",
  "Haklı bir öfke hissettiğin ama hiçbir şey yapmadığın bir durum oldu mu? Gazâlî’nin “denge” ölçüsüyle orada ne yapmalıydın?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: A‘râf, 12; Fetih, 26 ve 29; Âl-i İmrân, 134.',
  'Hadisler: “Öfkelenme!”: Buhârî, Edeb. “Pehlivan kimdir?”: Müslim, Birr. “Güçlü kimse güreşte yenen değildir”: Buhârî, Edeb; Müslim, Birr. “Bedende bir et parçası vardır”: Buhârî, Îmân; Müslim, Müsâkât. Eûzü besmelesi ve öfke: Buhârî, Edeb; Müslim, Birr. “Sa‘d gayretlidir…”: Buhârî, Hudûd ve Tevhîd; Müslim, Li‘ân. “Kendi nefsi için asla intikam almadı”: Buhârî, Menâkıb; Müslim, Fezâil. Lanetlenen deve: Müslim, Birr.',
  'Gazâlî’nin bu bölümde naklettiği, senedi zayıf olan rivayetler (“Öfkesini tutanın ayıbını Allah örter”; “Öfke imanı, sabır otunun balı bozduğu gibi bozar”; “Kim öfkelenirse cehennemin kenarına yaklaşmış olur”; “Ümmetimin hayırlıları hiddetli olanlarıdır”; “Öfke ateştendir” lafzı; İbn Ömer, Ebu’d-Derdâ ve Abdullah b. Amr’dan gelen “Öfkelenme” rivayetlerinin ek lafızları) hadis olarak metne alınmadı. “İşlerin en hayırlısı ortasıdır” sözü hadis olarak sağlam olmadığı için hadis diye verilmedi. Zü’l-Kifl kıssası, Vehb b. Münebbih’in rahip hikâyesi ve öfkenin kökten sökülüp sökülemeyeceği bahsi sonraki derslere bırakıldı ya da kısaltıldı.'
 ]
}

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Gazâlî – İhyâ, Kitâbu Zemmi’l-Gadab ve’l-Hıkd ve’l-Hased
   (Öfke, Kin ve Haset) dizisi.
   metin    : Gazâlî’nin Arapça aslından BİZİM çevirimiz. Yayınevi çevirileri
              telifli olduğu için kullanılmadı.
   Hadisler : Sadece sahih/sağlam olanlar (Irâkî’nin tahricine göre),
              kaynak olarak sadece kitap adı. Zayıf rivayetler alınmadı.
   ============================================================ */

'''
for d in (D1,):
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    print(d['id'], 'toplam', sum(len(x) for b in d['bolumler'] for k in ('metin','aciklama','ornek') for x in b.get(k, [])))
