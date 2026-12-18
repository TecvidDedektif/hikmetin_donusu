# Efendimiz'in Hayatı (Siyer): ders dosyalarını üretir
# Kullanım: python3 araclar/siyer/yap_dersler.py KOD [siyer-3 ...]   (kod dosyaya yazılmaz, sadece özeti; ders adı verilmezse hepsi yazılır)
import json, subprocess, sys

KOD = sys.argv[1]
import os
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

def ozet(id_):
    return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, id_]).decode().strip()

GRUP = 'Siyer – Efendimiz’in Hayatı'
KITAP = 'Efendimiz’in Hayatı'
KILIT_NOT = 'Mecit kardeşin siyer hazırlığı. Önce kendisi okuyacak; kıvamına gelince açılacak inşallah.'

KAYNAK_ORTAK = [
    'Anlatım bizimdir. Olaylar; Kur’ân-ı Kerîm, sahih hadis kitapları ve ilk siyer kitabı olan İbn İshâk’ın eserinden İbn Hişâm’ın yaptığı rivayetten (es-Sîretü’n-Nebeviyye, thk. Mustafa es-Sekkâ ve arkadaşları, Kahire 1955) alınmıştır. Konu sırası, sohbette okunan Salih Suruç’un “Peygamberimizin Hayatı” kitabına göre düzenlenmiştir.',
    'Âyet mealleri bizim çevirimizdir. Hadislerde sadece sahih ve sağlam olanlar kitap adıyla verildi. Siyer kitaplarının naklettiği haberler “siyer rivayeti” olarak belirtildi; bunlar hadis kadar sıkı bir senet taşımaz, tarih bilgisi olarak okunmalıdır.',
]

# ------------------------------------------------------------------
D1 = {
 "id": "siyer-1",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 1: İbrâhim’in Duası",
 "ozet": "Hikâye Mekke’de değil, ıssız bir vadide başlar: Hâcer annemiz, bebeği İsmâil, Zemzem ve Kâbe’yi yükselten baba-oğulun duası. O dua binlerce yıl sonra Efendimiz’le kabul olur.",
 "okunus": {
  "رَبَّنَا إِنِّي أَسْكَنْتُ مِنْ ذُرِّيَّتِي بِوَادٍ غَيْرِ ذِي زَرْعٍ عِنْدَ بَيْتِكَ الْمُحَرَّمِ": "Rabbenâ innî eskentü min zürriyyetî bi-vâdin gayri zî zer‘in inde beytike’l-muharram.",
  "رَبَّنَا تَقَبَّلْ مِنَّا إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ": "Rabbenâ tekabbel minnâ inneke ente’s-semî‘u’l-alîm.",
  "رَبَّنَا وَابْعَثْ فِيهِمْ رَسُولًا مِنْهُمْ يَتْلُو عَلَيْهِمْ آيَاتِكَ وَيُعَلِّمُهُمُ الْكِتَابَ وَالْحِكْمَةَ وَيُزَكِّيهِمْ": "Rabbenâ ve’b‘as fîhim resûlen minhum yetlû aleyhim âyâtike ve yu‘allimuhumu’l-kitâbe ve’l-hikmete ve yuzekkîhim.",
  "لَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ": "Lekad kâne lekum fî resûlillâhi üsvetün hasenetün."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Bugün yeni bir diziye başlıyoruz: Peygamber Efendimiz’in hayatı. Bu ilme “siyer” denir. Siyer, bir insanın yürüdüğü yol demektir.",
    "Neden siyer okuyoruz? Çünkü Allah Teâlâ şöyle buyurur: لَقَدْ كَانَ لَكُمْ فِي رَسُولِ اللَّهِ أُسْوَةٌ حَسَنَةٌ ((“Andolsun ki Allah’ın Resûlü’nde sizin için güzel bir örnek vardır.” Ahzâb, 21)) Örnek alacağımız kişiyi tanımadan ona benzeyemeyiz. Siyer, Efendimiz’i bir tarih kitabının satırlarından çıkarıp evimize, işimize, sofrumuza getirmektir.",
    "Bilgilerimizi nereden alacağız? Önce Kur’ân’dan, sonra Buhârî ve Müslim gibi sahih hadis kitaplarından, sonra da ilk siyer kitabı olan İbn İshâk’ın eserinden. Bu eseri bize İbn Hişâm ulaştırmıştır; derslerde “İbn Hişâm” diye anacağız. Siyer kitaplarındaki bazı haberler hadis kadar sağlam bir senetle gelmez. Onları “siyer rivayeti” diye ayrıca belirteceğiz ki hangisinin ne kadar sağlam olduğunu bilelim.",
    "Sohbette okuduğumuz kitabın sırasını takip edeceğiz. Hikâyemiz Mekke’de, Efendimiz’in doğumuyla değil, ondan çok önce, ıssız bir vadide başlıyor."
  ]},
  {"baslik": "Issız vadide bir anne ve bebeği", "metin": [
    "Bu olayı bize Abdullah b. Abbâs anlatıyor; Buhârî kitabına almıştır.",
    "Hz. İbrâhim, hanımı Hâcer’i ve kucağındaki bebek İsmâil’i alıp yola çıktı. Uzun bir yolculuktan sonra bugün Kâbe’nin bulunduğu yere geldiler. Orada ne bir ev vardı, ne bir insan, ne de su. İbrâhim onları büyük bir ağacın dibine oturttu. Yanlarına bir dağarcık hurma ile bir kırba su bırakıp geri döndü.",
    "Hâcer arkasından koştu: “Ey İbrâhim! Bizi kimsenin, hiçbir şeyin olmadığı bu vadide bırakıp nereye gidiyorsun?” Birkaç kez sordu. İbrâhim dönüp bakmadı. Sonunda Hâcer sordu: “Bunu sana Allah mı emretti?” İbrâhim “Evet” dedi. Hâcer’in cevabı şu oldu: “O hâlde Allah bizi zayi etmez.” Sonra bebeğinin yanına döndü.",
    "İbrâhim, onları göremeyeceği bir tepeye varınca yüzünü vadiye çevirdi, ellerini kaldırdı ve dua etti: رَبَّنَا إِنِّي أَسْكَنْتُ مِنْ ذُرِّيَّتِي بِوَادٍ غَيْرِ ذِي زَرْعٍ عِنْدَ بَيْتِكَ الْمُحَرَّمِ ((“Rabbimiz! Ben çocuklarımdan bir kısmını, ekin bitmeyen bir vadiye, senin kutsal evinin yanına yerleştirdim.” İbrâhim, 37)) Duanın devamında, insanların gönüllerinin onlara meyletmesini ve onların meyvelerle rızıklandırılmasını istedi.",
    "Su bitti. Anne de bebek de susadı. Bebek susuzluktan kıvranıyordu. Hâcer onun bu hâline bakamadı; en yakın tepe olan Safâ’ya çıktı, birini görür müyüm diye vadiye baktı. Kimse yoktu. İndi, vadinin ortasında eteğini toplayıp koştu, karşıdaki Merve tepesine çıktı. Yine kimse yoktu. Bunu yedi kez yaptı. Peygamber Efendimiz bu olayı anlatırken şöyle buyurmuştur: “İnsanların Safâ ile Merve arasında sa‘y etmesi işte bundandır.” (Buhârî)",
    "Yedinci kez Merve’ye çıktığında bir ses duydu. Baktı ki Zemzem’in yerinde bir melek duruyor. Melek topuğuyla (ya da kanadıyla) yeri kazdı ve su çıktı. Hâcer suyun etrafını eliyle çevirip havuz gibi yapmaya, avucuyla kırbasına doldurmaya başladı. Efendimiz bu kısmı anlatırken gülümseyerek şöyle buyurmuştur: “Allah İsmâil’in annesine rahmet etsin! Zemzem’i kendi hâline bıraksaydı, yeryüzünde akan bir pınar olurdu.” (Buhârî)",
    "Melek ona şöyle dedi: “Zayi olmaktan korkmayın. Burada bu çocukla babasının yapacağı bir Allah evi vardır. Allah, ehlini zayi etmez.” Bir süre sonra Cürhüm kabilesinden bir kafile oradan geçti. Bir kuşun vadinin üzerinde döndüğünü görünce “Bu kuş suyun üzerinde dönüyor” dediler. Gelip Hâcer’den izin istediler ve yanına yerleştiler. İsmâil onların arasında büyüdü, Arapçayı onlardan öğrendi ve onlardan biriyle evlendi. (Buhârî)"
  ], "aciklama": [
    "Bu hikâyede iki şey yan yana duruyor: Hâcer’in “Allah bizi zayi etmez” diyen sağlam tevekkülü ve Safâ ile Merve arasında yedi kez koşan çabası. Tevekkül oturup beklemek değildir. Hâcer Allah’a güvendi ama elinden geleni de yaptı. Su ise onun koştuğu tepelerden değil, hiç beklemediği bir yerden, bebeğinin yanından çıktı.",
    "Bugün hacca giden her mü’min, Safâ ile Merve arasında yedi kez gidip gelir. Yani Allah, bir annenin çaresizlik içindeki koşusunu kıyamete kadar bir ibadet yapmıştır. Hiçbir samimi çaba Allah katında boşa gitmez.",
    "Dikkat edelim: Hikâyede iki yerde dua var. İbrâhim tepeden dua ediyor, Hâcer koşarken içinden dua ediyor. Biri gidiyor, biri kalıyor; ama ikisi de aynı Rabbe yöneliyor.",
    "Efendimiz’in “Zemzem’i kendi hâline bıraksaydı akan bir pınar olurdu” sözü de çok tatlıdır. Bir annenin suyu kaybetmekten korkup onu avuçlarıyla toplamasını, şefkatle ve gülümseyerek anlatıyor."
  ], "ornek": [
    "İş arayan bir genç düşünelim. Sabah namazından sonra dua ediyor, sonra otuz ayrı yere başvuru gönderiyor. Cevap belki başvurduğu yerlerin hiçbirinden değil, hiç aklına gelmeyen bir tanıdıktan geliyor. Hâcer’in yedi koşusu gibi: Su koştuğu yerden çıkmadı, ama koşmasaydı da çıkmayacaktı.",
    "Bir anne gece yarısı ateşi çıkan çocuğuyla acile koşar. O koridorda bir aşağı bir yukarı yürürken hem dua eder hem doktor arar. Hâcer annemiz, bütün çaresiz annelerin örneğidir."
  ]},
  {"baslik": "Baba ile oğul Kâbe’yi yükseltiyor", "metin": [
    "Aradan yıllar geçti. İbrâhim tekrar geldi. Oğlu İsmâil’i Zemzem’in yakınındaki büyük bir ağacın altında ok yontarken buldu. İsmâil babasını görünce ayağa kalktı; baba ile oğul, hasret gidermiş bir baba ve oğlun yapacağı gibi kucaklaştılar.",
    "İbrâhim şöyle dedi: “Ey İsmâil! Allah bana bir iş emretti.” İsmâil: “Rabbinin emrettiğini yap” dedi. İbrâhim: “Bana yardım eder misin?” diye sordu. İsmâil: “Yardım ederim” dedi. İbrâhim etrafından yüksekçe bir tepeciği göstererek “Allah bana burada bir ev yapmamı emretti” dedi. (Buhârî)",
    "Böylece işe koyuldular. İsmâil taş taşıyor, İbrâhim duvarı örüyordu. Duvar yükselince İsmâil babası için bir taş getirdi; İbrâhim onun üzerine çıkıp yapmaya devam etti. Bugün “Makâm-ı İbrâhim” denilen taş budur. Çalışırken ikisi birlikte şöyle diyorlardı: رَبَّنَا تَقَبَّلْ مِنَّا إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ ((“Rabbimiz! Bizden kabul et. Şüphesiz sen hakkıyla işitensin, hakkıyla bilensin.” Bakara, 127))",
    "Kur’ân, onların o gün ettiği duanın devamını da bize bildirir: رَبَّنَا وَابْعَثْ فِيهِمْ رَسُولًا مِنْهُمْ يَتْلُو عَلَيْهِمْ آيَاتِكَ وَيُعَلِّمُهُمُ الْكِتَابَ وَالْحِكْمَةَ وَيُزَكِّيهِمْ ((“Rabbimiz! İçlerinden onlara bir peygamber gönder; onlara âyetlerini okusun, onlara Kitab’ı ve hikmeti öğretsin, onları arındırsın.” Bakara, 129))",
    "Bu dua, kabul edilmek için yıllarca, belki iki bin beş yüz yıl kadar bekledi. İsmâil’in neslinden, o vadide doğacak bir yetimle kabul oldu. Peygamber Efendimiz kendisini şöyle tanıtırdı: “Ben babam İbrâhim’in duası, kardeşim Îsâ’nın müjdesiyim.” (Ahmed b. Hanbel, Müsned)"
  ], "aciklama": [
    "Kâbe’yi yapan iki usta, bir peygamber ile peygamber oğlu. Ama dilleri “Biz ne büyük bir iş yaptık” demiyor; “Rabbimiz, bizden kabul et” diyor. Yaptığı işi Allah’a sunup kabulünü dilemek, ihlâsın ta kendisidir.",
    "İsmâil’in cevabına bakalım: “Rabbinin emrettiğini yap.” Babasından önce Rabbini düşünüyor. Sonra da “Yardım ederim” diyor. İyi evlat, babasının sırtındaki yükü fark eden evlattır.",
    "Bakara 129’daki dua, Efendimiz’in vazifelerini tek tek sayıyor: âyetleri okumak, Kitab’ı ve hikmeti öğretmek, insanları arındırmak. Siyer boyunca Efendimiz’in bu dört işi nasıl yaptığını göreceğiz.",
    "Duanın kabulü bin yıllarca sürebilir. Biz bir duanın cevabını bir hafta bekleyince sabırsızlanırız. İbrâhim’in duası ise torunlarının torunlarına kadar bekledi ve en güzel şekilde kabul oldu."
  ], "ornek": [
    "Bir baba çocuğuyla birlikte bahçeye zeytin fidanı diker. Zeytin ağacı yıllar sonra meyve verir; belki o meyveyi torunu toplar. İbrâhim’in duası da böyle bir fidandı. Bugün çocuklarımız için ettiğimiz dua, belki torunlarımızın hayatında meyve verecek.",
    "Evde bir iş biter: cami için bir yardım, bir komşuya yapılan iyilik. İnsan kendini beğenmeye başlar. O an İbrâhim ile İsmâil’in sözünü hatırlayalım: “Rabbimiz, bizden kabul et.”"
  ]},
  {"baslik": "Seçilmiş bir nesil", "metin": [
    "İsmâil’in çocukları çoğaldı ve Arap yarımadasına yayıldı. Peygamber Efendimiz kendi neslini şöyle anlatmıştır: “Allah, İsmâil’in çocuklarından Kinâne’yi seçti. Kinâne’den Kureyş’i seçti. Kureyş’ten Hâşimoğulları’nı seçti. Hâşimoğulları’ndan da beni seçti.” (Müslim)",
    "Efendimiz’in babadan babaya nesebi, bütün kaynakların ittifakla bildirdiği şekilde Adnân’a kadar şöyledir: Muhammed, Abdullah’ın oğludur. Abdullah, Abdülmuttalib’in; o Hâşim’in; o Abdümenâf’ın; o Kusay’ın; o Kilâb’ın; o Mürre’nin; o Ka‘b’ın; o Lüey’in; o Gâlib’in; o Fihr’in; o Mâlik’in; o Nadr’ın; o Kinâne’nin; o Huzeyme’nin; o Müdrike’nin; o İlyâs’ın; o Mudar’ın; o Nizâr’ın; o Mead’in; o da Adnân’ın oğludur. (Buhârî)",
    "Adnân’ın Hz. İsmâil’in soyundan geldiğinde âlimler birleşir. Ama Adnân ile İsmâil arasında kaç nesil olduğu, isimleri ve sırası kesin olarak bilinmez. Bu yüzden siyer âlimleri nesebi Adnân’a kadar sayar ve orada dururlar."
  ], "aciklama": [
    "Bu hadis bir övünme değil, bir şükür ve bir bilgidir. Allah, son peygamberini insanların en temiz, en itibarlı ailesinden çıkardı ki kimse onu soyu sopu yüzünden küçümsemesin.",
    "Ama dikkat: İslâm’da üstünlük soyla değildir. Kur’ân şöyle der: “Allah katında en üstününüz, takvası en fazla olanınızdır.” (Hucurât, 13) Efendimiz de “Allah sizin suretlerinize ve mallarınıza değil, kalplerinize ve amellerinize bakar” buyurmuştur. (Müslim) Ebû Leheb, Efendimiz’in öz amcasıydı; Bilâl-i Habeşî ise Habeşistanlı bir köleydi. Hangisinin nerede olduğunu hepimiz biliyoruz.",
    "Not: Bazı siyer kitaplarında, Efendimiz’in nurunun her şeyden önce yaratıldığını ve atalarının alınlarında parladığını anlatan rivayetler vardır. Sohbette okuduğumuz kitap da bunlara yer verir. Bu rivayetleri hadis âlimleri sahih kabul etmediği için derslerimize almadık. Efendimiz’in kıymeti, sahih kaynakların anlattıklarıyla zaten bize yeter de artar."
  ], "ornek": [
    "Bir ailede “Bizim sülale şöyledir, böyledir” diye övünen biri çıkar. Ebû Leheb’in Kur’ân’da adıyla anılması, soyun tek başına kimseyi kurtarmadığını gösterir. Asıl soru “Kimin torunusun?” değil, “Nasıl bir torunsun?” sorusudur.",
    "Yeni nesil gençlerimiz soy ağacı uygulamalarıyla atalarını araştırıyor. Güzel bir merak. Efendimiz’in soy ağacı ise bize şunu öğretiyor: Her nesil, bir sonraki nesle bir emanet bırakır."
  ]},
  {"baslik": "Tevhidden putlara", "metin": [
    "İsmâil’in çocukları uzun zaman babaları İbrâhim’in dini olan tevhid üzere yaşadılar. Kâbe’yi tavaf ediyor, hac yapıyor, Allah’ı birliyorlardı. Ama zamanla bu din bozuldu.",
    "İbn İshâk’ın anlattığına göre, Mekke’de putperestliği ilk başlatan Huzâa kabilesinden Amr b. Luhay’dır. Şam taraflarına bir yolculuk yapmış, oranın halkının putlara taptığını görmüş, “Bunlarla yağmur istiyoruz, yardım istiyoruz” cevabını alınca bir putu Mekke’ye getirip Kâbe’nin yanına dikmişti. (İbn Hişâm, siyer rivayeti)",
    "Peygamber Efendimiz bu adam hakkında şöyle buyurmuştur: “Amr b. Âmir b. Luhay el-Huzâî’yi cehennemde bağırsaklarını sürüklerken gördüm. Hayvanları putlar adına salıveren ilk kişi oydu.” (Buhârî, Müslim)",
    "Yüzyıllar geçti. Efendimiz Mekke’yi fethettiği gün Kâbe’nin etrafında üç yüz altmış put vardı. (Buhârî, Müslim) İbrâhim’in “Rabbim, bu şehri güvenli kıl; beni ve oğullarımı putlara tapmaktan uzak tut” (İbrâhim, 35) diye dua ettiği şehir putlarla dolmuştu.",
    "Yine de bütün Mekke bu karanlığa teslim olmamıştı. Putlara tapmayan, “Ben İbrâhim’in dini üzereyim” diyen az sayıda insan vardı. Bunlardan biri Zeyd b. Amr b. Nüfeyl’dir. Kureyşlilere “Koyunu Allah yarattı, suyu Allah indirdi, otu Allah bitirdi; sonra siz onu Allah’tan başkası adına kesiyorsunuz!” derdi. (Buhârî)",
    "İşte dünya bu hâldeyken, İbrâhim’in duası kabul edilmek üzereydi."
  ], "aciklama": [
    "Bir din bir anda bozulmaz. Önce küçük bir değişiklik gelir: “Putlar Allah değil, sadece aracı” denir. Sonra o aracılar asıl olur. Amr b. Luhay’ın getirdiği ilk put, yüzyıllar sonra üç yüz altmış puta dönüştü.",
    "Efendimiz’in Amr b. Luhay hakkındaki sözü çok ağırdır. Çünkü kötü bir çığır açan, o yoldan giden herkesin günahından da pay alır. Efendimiz başka bir hadiste şöyle buyurur: “Kim İslâm’da kötü bir çığır açarsa, onun günahı ve ondan sonra onunla amel edenlerin günahı ona aittir.” (Müslim)",
    "Zeyd b. Amr’ın sözü ise aklın sesidir: Rızkı veren Allah ise, şükür de O’na olmalıdır. Bu soru bugün de geçerlidir: Bize nimeti kim verdi, biz kime teşekkür ediyoruz?"
  ], "ornek": [
    "Bir evde “Bir kereden bir şey olmaz” diye başlayan küçük bir alışkanlık, yıllar sonra o evin âdeti olur. Mesela sofrada besmeleyi bir gün unuturuz, sonra bir gün daha… Çocuklar ise besmelesiz sofrayı normal sanarak büyür. Amr b. Luhay’ın hikâyesi, küçük sapmaların büyük yollar açabileceğini hatırlatır.",
    "Bugün “uğur getirsin” diye arabaya asılan nazarlıklar, “şans” için taşınan eşyalar… Bunlar putlara tapmak değil belki; ama kalbin bir parçasını Allah’tan başka bir şeye bağlamanın ilk adımı olabilir. Zeyd b. Amr gibi soralım: Koruyan kim?"
  ]}
 ],
 "sorular": [
  "Hâcer annemiz hem “Allah bizi zayi etmez” dedi hem de yedi kez koştu. Senin hayatında tevekkül ile çabanın dengesi nasıl?",
  "Bugün bitirdiğin bir iş için “Rabbimiz, bizden kabul et” diyebileceğin bir an oldu mu?",
  "İbrâhim’in duası binlerce yıl sonra kabul oldu. Senin çocukların ve torunların için ettiğin bir dua var mı?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Hâcer, İsmâil, Zemzem ve Kâbe’nin inşası: Buhârî, Ehâdîsü’l-Enbiyâ (İbn Abbâs’ın uzun rivayeti). “Ben babam İbrâhim’in duasıyım”: Ahmed b. Hanbel, Müsned. Seçilmiş nesil: Müslim, Fezâil. Neseb silsilesi: Buhârî, Menâkıbü’l-Ensâr. Amr b. Luhay: Buhârî, Menâkıb ve Tefsîr; Müslim, Cennet. Kâbe çevresindeki 360 put: Buhârî, Meğâzî; Müslim, Cihâd. Zeyd b. Amr: Buhârî, Menâkıbü’l-Ensâr. “Kötü bir çığır açan”: Müslim, Zekât. “Allah kalplerinize bakar”: Müslim, Birr.',
  'Amr b. Luhay’ın putu Şam’dan getirmesi: İbn Hişâm, 1/76-77 (siyer rivayeti). Neseb ve Adnân ile İsmâil arası: İbn Hişâm, 1/1-3.',
  'Nur-u Muhammedî ile ilgili rivayetler (her şeyden önce yaratılan nur, “Sen olmasaydın…” sözü ve benzerleri) hadis âlimlerince sahih kabul edilmediği için derse alınmadı.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}

# ------------------------------------------------------------------
D2 = {
 "id": "siyer-2",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 2: Mekke’nin Dedeleri ve Zemzem",
 "ozet": "Kureyş’i toplayan Kusay, kıtlıkta ekmek dağıtan Hâşim, “köle” sanılan Şeybe ve rüyasında Zemzem’i kazması emredilen Abdülmuttalib. Ve dersin sonunda ağır bir yemin.",
 "okunus": {
  "لِإِيلَافِ قُرَيْشٍ ۝ إِيلَافِهِمْ رِحْلَةَ الشِّتَاءِ وَالصَّيْفِ ۝ فَلْيَعْبُدُوا رَبَّ هَذَا الْبَيْتِ ۝ الَّذِي أَطْعَمَهُمْ مِنْ جُوعٍ وَآمَنَهُمْ مِنْ خَوْفٍ": "Li-îlâfi kurayş. Îlâfihim rihlete’ş-şitâi ve’s-sayf. Fe’l-ya‘budû rabbe hâze’l-beyt. Ellezî at‘amehum min cû‘in ve âmenehum min havf."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste İbrâhim ile İsmâil’in Kâbe’yi yükselttiğini ve Mekke’nin zamanla putlarla dolduğunu gördük. Bu derste Efendimiz’in doğumundan önceki son birkaç nesle, yani Mekke’nin meşhur dedelerine bakacağız.",
    "Dört kişiyle tanışacağız: Kureyş’i Mekke’de toplayan Kusay, kıtlıkta halkı doyuran Hâşim, “köle” sanılarak adı değişen Şeybe ve Zemzem’i yeniden bulan Abdülmuttalib.",
    "Bu dersteki bilgilerin çoğu siyer rivayetidir; İbn İshâk’ın anlattıklarını İbn Hişâm’dan kendi cümlelerimizle aktarıyoruz. Âyet ve hadisleri ayrıca kaynaklarıyla vereceğiz."
  ]},
  {"baslik": "Kusay: Kureyş’i toplayan dede", "metin": [
    "Kusay, Efendimiz’in beşinci kuşaktan dedesidir. O zamana kadar Kureyş’in aileleri Mekke çevresindeki vadilere dağılmış yaşıyordu. Kâbe’nin idaresi de başka bir kabilenin, Huzâa’nın elindeydi.",
    "Kusay, Kureyş’i bir araya topladı ve Kâbe’nin idaresini yeniden İsmâil’in çocuklarına kazandırdı. Mekke’yi mahallelere ayırıp her aileyi kendi yerine yerleştirdi. Bu yüzden Kureyş ona “Mücemmi‘”, yani “toplayan” adını verdi. (İbn Hişâm, siyer rivayeti)",
    "Kâbe ile ilgili bütün önemli görevler onun elindeydi: Kâbe’nin anahtarını tutmak (hicâbe), hacılara su dağıtmak (sikâye), hacılara yemek yedirmek (rifâde), toplantıları yönetmek (nedve) ve savaşta sancağı bağlamak (livâ).",
    "Kendine bir ev yaptırdı; kapısını Kâbe’ye açtı. Bu eve “Dâru’n-Nedve”, yani toplantı evi dendi. Kureyş’in evlilikleri, istişareleri, bütün önemli işleri burada konuşulur, burada karara bağlanırdı. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Kusay’ın dağınık bir kabileyi toplaması, Efendimiz’in doğacağı ortamın hazırlanması gibidir. Efendimiz, Mekke’nin en tanınmış, Kâbe’ye en yakın ailesinin içinde dünyaya gelecekti.",
    "“Hacılara su ve yemek” görevlerine dikkat edelim. Mekkeliler putlara tapsalar bile, Kâbe’ye gelen misafiri ağırlamayı bir şeref sayıyorlardı. Bu, İbrâhim’den kalma güzel bir mirastı. İslâm geldiğinde putları kaldırdı, ama bu güzel âdeti yaşattı.",
    "Dâru’n-Nedve’nin ilginç bir kaderi var: Yıllar sonra Kureyşliler, Efendimiz’i öldürme planını da bu evde yapacaklardı. Bir yapı, içinde alınan kararlarla değer kazanır ya da kaybeder."
  ], "ornek": [
    "Bir camide cemaatin dağınık olduğunu düşünelim; herkes kendi köşesinde. Bir gün biri çıkar, çay ocağını kurar, kahvaltı düzenler, gençleri toplar. Birkaç yıl sonra o cami bir aile olmuştur. Kusay’ın Mekke’de yaptığı buydu: insanları bir araya getirmek.",
    "Evimizde misafire gösterdiğimiz ikram, bize İbrâhim’den kalan bir mirastır. Kapıyı çalan misafire “Allah’ın misafiri” gözüyle bakmak, Kusay’ın torunlarının bile unutmadığı bir edepti."
  ]},
  {"baslik": "Hâşim: ekmeği ufalayan cömert", "metin": [
    "Kusay’ın torunu Amr, Efendimiz’in üçüncü kuşaktan dedesidir. Mekke’de büyük bir kıtlık olmuştu. Amr, Şam’dan un getirtti; ekmek yaptırdı, develer kestirdi. Ekmeği ufalayıp et suyuna doğradı ve bütün Mekke’ye tirit yedirdi. Arapçada “ufalamak” fiili “haşm”dır. Bu yüzden ona “Hâşim”, yani “ekmeği ufalayan” dendi. Efendimiz’in ailesine bugün “Hâşimîler” denmesi onun adındandır. (İbn Hişâm, siyer rivayeti)",
    "Hac mevsimi gelince Hâşim Kureyş’e şöyle seslenirdi: “Ey Kureyş! Sizler Allah’ın komşularısınız, O’nun evinin ehlisiniz. Bu mevsimde size Allah’ın ziyaretçileri, O’nun evinin hacıları geliyor. Onlar Allah’ın misafirleridir; misafirlerin ikrama en layık olanı da O’nun misafirleridir. Malım buna yetseydi sizi zahmete sokmazdım.” Herkes gücü kadar verir, Hâşim de bununla hacılara yemek hazırlatırdı. (İbn Hişâm, siyer rivayeti)",
    "Kureyş’in kışın Yemen’e, yazın Şam’a yaptığı iki büyük ticaret yolculuğunu ilk başlatan da Hâşim’dir. (İbn Hişâm, siyer rivayeti) Kur’ân’da adıyla bir sûre vardır ki bu yolculukları anar: لِإِيلَافِ قُرَيْشٍ ۝ إِيلَافِهِمْ رِحْلَةَ الشِّتَاءِ وَالصَّيْفِ ۝ فَلْيَعْبُدُوا رَبَّ هَذَا الْبَيْتِ ۝ الَّذِي أَطْعَمَهُمْ مِنْ جُوعٍ وَآمَنَهُمْ مِنْ خَوْفٍ ((“Kureyş’in alışması için; kış ve yaz yolculuklarına alışmaları için, bu Evin Rabbine ibadet etsinler. O ki onları açlıktan kurtarıp doyurdu ve onları korkudan emin kıldı.” Kureyş, 1-4))",
    "Hâşim, bir ticaret yolculuğunda Medine’ye uğradı ve orada Neccâroğulları’ndan Selmâ ile evlendi. Sonra bir Şam yolculuğunda Gazze’de vefat etti. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Kureyş Sûresi’ni namazlarda sık okuruz, ama içindeki hikâyeyi pek düşünmeyiz. Sûre Kureyş’e şunu söylüyor: Sizi doyuran, kervanlarınızı güvende tutan Allah’tır. O hâlde putlara değil, bu Evin Rabbine ibadet edin. Bu sûre, nimetin sahibini hatırlatan bir ihtardır.",
    "Hâşim’in sözündeki “Allah’ın misafirleri” ifadesi çok güzeldir. İslâm geldikten sonra da hacılara ve umrecilere “Allah’ın misafirleri” denmeye devam etmiştir.",
    "Hâşim’in Medine’de evlenmesi, ilerideki bir olayın hazırlığı gibidir. Efendimiz’in babasının annesi, yani babaannesi Medineli oldu. Yıllar sonra Efendimiz hicret ettiğinde Medine’de akrabalarının yanına gidecekti."
  ], "ornek": [
    "Bir mahallede ekonomik sıkıntı yaşayan aileler olur. Biri öncülük eder, herkesten gücü kadar toplar, yardım kolileri hazırlar. Hâşim’in “Malım yetseydi sizi zahmete sokmazdım” sözü, öncülük edenin önce kendi cebinden vermesi gerektiğini de hatırlatır.",
    "Kureyş Sûresi’ni bir dahaki namazda okurken buzdolabımızı, maaşımızı, sokağımızın güvenliğini düşünelim. “Açlıktan doyuran, korkudan emin kılan” sadece Mekke’nin değil, bizim de Rabbimizdir."
  ]},
  {"baslik": "Şeybe’den Abdülmuttalib’e", "metin": [
    "Hâşim’in Medine’de Selmâ’dan bir oğlu oldu. Başında beyaz saçlar olduğu için adını “Şeybe”, yani “ak saçlı” koydular. Babası vefat edince Şeybe Medine’de annesinin yanında büyüdü.",
    "Bir gün amcası Muttalib, onu Mekke’ye götürmek için Medine’ye geldi. Annesi önce vermek istemedi. Muttalib şöyle dedi: “Kardeşimin oğlu büyüdü. Burada kendi kavminden uzakta, bir garip. Biz ise kavmimizin içinde şerefli bir aileyiz, onların birçok işini biz görürüz. Kavmi, şehri ve akrabaları onun için daha hayırlıdır.” Şeybe de annesinin izni olmadan ayrılmayacağını söyledi. Annesi izin verdi. (İbn Hişâm, siyer rivayeti)",
    "Muttalib, Şeybe’yi devesinin terkisine alıp Mekke’ye girdi. Mekkeliler yolculuktan yıpranmış bu genci görünce “Muttalib bir köle satın almış” dediler: “Abdülmuttalib”, yani “Muttalib’in kölesi.” Muttalib “Yazıklar olsun size! O benim kardeşim Hâşim’in oğlu” dedi. Ama isim bir kere yapışmıştı; Şeybe bundan sonra tarihe “Abdülmuttalib” olarak geçti. (İbn Hişâm, siyer rivayeti)",
    "Muttalib vefat edince hacılara su ve yemek dağıtma görevi Abdülmuttalib’e geçti. Abdülmuttalib bu görevleri en güzel şekilde yaptı. Kavmi içinde atalarından hiçbirinin ulaşmadığı bir şerefe ulaştı; herkes onu sevdi, saydı. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Bir yanlış anlamayla takılan bir lakap, Efendimiz’in dedesinin asıl adı gibi olmuş. Ama Abdülmuttalib bu lakaba kızmadı; şerefini adıyla değil, işiyle kazandı. Kavminin en sevilen, en saygı duyulan insanı oldu.",
    "Şeybe’nin “Annemin izni olmadan ayrılmam” demesi de güzel bir edeptir. Amcası şerefli bir hayat teklif ediyor, ama o önce annesinin gönlünü alıyor."
  ], "ornek": [
    "Okulda bir çocuğa yanlış bir lakap takılır ve yıllarca peşini bırakmaz. Abdülmuttalib’in hikâyesi bize şunu söyler: İnsanın değeri ona takılan isimle değil, yaptığı işlerle ölçülür.",
    "Yurt dışında büyüyen bir genç, yıllar sonra Türkiye’deki akrabalarının yanına döner. Şeybe’nin Medine’den Mekke’ye gelişi buna benzer: Bir şehirden kopup başka bir şehirde kök salmak."
  ]},
  {"baslik": "Rüyada gelen emir: Zemzem’i kaz", "metin": [
    "Zemzem kuyusu yüzyıllar önce kaybolmuştu. Rivayete göre Cürhüm kabilesi Mekke’den çıkarılırken Kâbe’nin bazı değerli eşyalarını kuyuya atmış, üstünü toprakla kapatmıştı. Zemzem’in adı biliniyordu, ama yeri unutulmuştu. (İbn Hişâm, siyer rivayeti)",
    "Bu olayı İbn İshâk, Hz. Ali’den gelen bir rivayetle anlatır. Abdülmuttalib şöyle demiş: “Hicr’de (Kâbe’nin yanındaki yarım daire şeklindeki alanda) uyuyordum. Rüyamda biri geldi ve ‘Tayyibe’yi kaz’ dedi. ‘Tayyibe nedir?’ dedim; cevap vermeden gitti. Ertesi gün ‘Berre’yi kaz’ dedi, sonraki gün ‘Madnûne’yi kaz’ dedi. Dördüncü gün ‘Zemzem’i kaz’ dedi. ‘Zemzem nedir?’ diye sordum. Şöyle dedi: ‘Hiç tükenmez, hiç kınanmaz. Hacıların en büyük kalabalığını sular. Kurban kanının döküldüğü yer ile işkembenin atıldığı yer arasındadır; alacalı kanatlı bir karganın gagaladığı yerde, bir karınca yuvasının yanındadır.’” (İbn Hişâm, siyer rivayeti)",
    "Abdülmuttalib ertesi sabah tek oğlu Hâris’i yanına alıp kazmaya başladı. Kuyunun taş duvarı görününce “Allâhu ekber!” diye tekbir getirdi. Kureyşliler koşup geldi: “Bu, babamız İsmâil’in kuyusudur; bizim de hakkımız var, bizi de ortak et!” Abdülmuttalib “Bu iş bana verildi” diyerek kabul etmedi. Anlaşamayınca Şam taraflarında yaşayan bir hakeme gitmeye karar verdiler.",
    "Yolda, çölün ortasında Abdülmuttalib ile yanındakilerin suyu bitti. Kureyş’in diğer kafileleri “Biz de çöldeyiz, bize de lazım” diyerek su vermedi. Ölümün yaklaştığını anlayınca Abdülmuttalib şöyle bir teklif yaptı: Herkes gücü varken kendi mezarını kazsın; ölen olursa arkadaşları onu gömsün. Kazdılar ve beklemeye başladılar. Sonra Abdülmuttalib vazgeçti: “Böyle elimizi kolumuzu bağlayıp ölümü beklemek acizliktir. Belki Allah bize bir yerde su nasip eder. Kalkın!” Devesine bindi. Deve ayağa kalkarken ayağının altından tatlı bir su fışkırdı. (İbn Hişâm, siyer rivayeti)",
    "Abdülmuttalib tekbir getirdi, arkadaşları da. Kana kana içtiler, kırbalarını doldurdular. Sonra kendilerine su vermeyen Kureyşlileri çağırdı: “Gelin, Allah bize su verdi; siz de için.” Onlar da içtiler ve şöyle dediler: “Vallahi hüküm verildi ey Abdülmuttalib! Bu çölde sana suyu veren, Zemzem’i de sana vermiştir. Zemzem konusunda seninle bir daha asla çekişmeyiz.” Hakeme gitmeden hep birlikte Mekke’ye döndüler. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Hâcer annemizin bebeği için çıkan su, yüzyıllar sonra torunlarının torunu Abdülmuttalib’in eliyle yeniden ortaya çıktı. Zemzem, İbrâhim ailesinin hikâyesinin içinden akan bir su gibidir.",
    "Abdülmuttalib’in çöldeki kararına dikkat edelim: Önce “Mezarımızı kazalım” diye ümitsizliğe düşüyor; sonra “Bu acizliktir, kalkın” diyor. Su, onlar yola çıkınca çıkıyor. Hâcer’in koşusunda olduğu gibi: Rızık, harekete geçenin önünde açılır.",
    "Kureyşlilerin “Sana bu çölde suyu veren, Zemzem’i de vermiştir” sözü de ince bir tespittir. Nimetin sahibini tanıdılar. Keşke bu tanımayı putlarını bırakacak kadar ileri götürselerdi.",
    "Zemzem hakkında Efendimiz’in sahih bir sözü vardır: “Zemzem mübarektir. O, doyurucu bir yiyecektir.” (Müslim)"
  ], "ornek": [
    "Bir şirket batma noktasına gelir; ortaklar “Her şey bitti” der, masaya kapanır. Biri kalkar: “Oturup beklemek çare değil, son bir kapı daha çalalım.” Bazen kurtuluş o son kapının arkasında çıkar. Abdülmuttalib’in “Kalkın!” demesi, ümitsizliğe karşı bir duruştur.",
    "Kendisine yardım etmeyenlere, eline imkân geçince “Gelin, siz de için” demek kolay değildir. Abdülmuttalib’in bu davranışı, bizim küs olduğumuz akrabalarımıza karşı tavrımızı düşündürmeli."
  ]},
  {"baslik": "Ağır bir yemin", "metin": [
    "Zemzem’i kazdığı günlerde Kureyşliler Abdülmuttalib’e karşı çıkmış, onu yalnız bırakmıştı. O gün yanında tek bir oğlu vardı, Hâris. Kureyş’in bu muamelesi, az evlatlı olmasını küçümsemeleri Abdülmuttalib’in çok ağırına gitti. (İbn Hişâm, siyer rivayeti)",
    "O günlerde Allah’a bir adak adadı: “Eğer bana on oğul verilir de onlar büyüyüp beni koruyacak hâle gelirlerse, onlardan birini Kâbe’nin yanında Allah için kurban edeceğim!” (İbn Hişâm, siyer rivayeti)",
    "Yıllar geçti. Abdülmuttalib’in on oğlu oldu. En küçüğü ve en sevdiği oğlunun adı Abdullah’tı. Bu yeminin hikâyesini ve Abdullah’ın başına gelenleri bir sonraki derste okuyacağız."
  ], "aciklama": [
    "İnsanı en çok yaralayan sözlerden biri, onu kimsesizlikle küçümsemektir. Abdülmuttalib bu yaranın acısıyla çok ağır bir söz verdi. Öfke ve kırgınlık anında verilen sözler, sonradan insanın önüne bir dağ gibi çıkabilir.",
    "Bu yeminin, putperestlik devrinden kalma bir adet olduğunu da unutmayalım. İslâm, insan kurban etmeyi kesin olarak yasaklamıştır. Hikâyenin devamında, Allah’ın bu yemini nasıl hayra çevirdiğini göreceğiz."
  ], "ornek": [
    "Tartışmanın en sıcak anında “Bir daha bu eve adımımı atarsam…” diye yemin eden biri, sonra o yeminle yıllarca boğuşur. Kızgınken söz vermemek, büyüklerimizin de öğüdüdür.",
    "Birine “Kimsen yok” demek, onu en zayıf yerinden vurmaktır. Bu sözü bir yetime, bir gurbetçiye, bir yaşlıya söylemekten Allah’a sığınalım."
  ]}
 ],
 "sorular": [
  "Hâşim hacılara “Allah’ın misafirleri” diyordu. Evine gelen misafire nasıl bakıyorsun?",
  "Kureyş Sûresi’nde Allah “sizi açlıktan doyurdu, korkudan emin kıldı” buyuruyor. Senin hayatında bu iki nimeti en çok nerede hissediyorsun?",
  "Abdülmuttalib çölde “Oturup ölümü beklemek acizliktir, kalkın” dedi. Ümitsizliğe düştüğün bir anda seni ayağa kaldıran ne oldu?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Kusay ve Mekke’nin görevleri: İbn Hişâm, 1/123-125. Hâşim, tirit ve hacılara hitabı: İbn Hişâm, 1/134-136. Şeybe’nin “Abdülmuttalib” adını alması: İbn Hişâm, 1/136-137. Abdülmuttalib’in görevleri üstlenmesi: İbn Hişâm, 1/141. Zemzem’in kazılması ve çöldeki su: İbn Hişâm, 1/141-146 (İbn İshâk, Hz. Ali’den gelen bir rivayetle). Abdülmuttalib’in yemini: İbn Hişâm, 1/150-151.',
  'Âyet: Kureyş Sûresi, 1-4. Hadis: “Zemzem mübarektir, doyurucu bir yiyecektir”: Müslim, Fezâilü’s-Sahâbe (Ebû Zer’in Müslüman oluşu).',
  'Bu dersteki tarihî bilgiler siyer rivayetidir; hadis kadar sağlam senetle gelmez.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}

# ------------------------------------------------------------------
D3 = {
 "id": "siyer-3",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 3: Abdullah ve Adak",
 "ozet": "Abdülmuttalib’in kırgınlıkla verdiği ağır söz, Hübel’in önünde atılan oklar, Abdullah’a çıkan kur’a, Kureyş’in itirazı, yüz deve ve ardından Âmine ile kurulan yuva. Ders, Efendimiz’in doğmadan yetim kalışıyla biter.",
 "okunus": {
  "وَفَدَيْنَاهُ بِذِبْحٍ عَظِيمٍ": "Ve fedeynâhu bi-zibhin azîm.",
  "أَلَمْ يَجِدْكَ يَتِيمًا فَآوَى": "Elem yecidke yetîmen fe-âvâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen ders Abdülmuttalib’in Zemzem’i bulmasıyla ve o günlerde verdiği ağır adakla bitmişti. Bu derste o adağın devamını okuyoruz. Hikâyenin merkezinde Efendimiz’in babası Abdullah var.",
    "Sırayla göreceğiz: Kâbe’nin içinde atılan oklar, Abdullah’a çıkan kur’a, Kureyş’in ve bir kâhinin araya girmesiyle gelen çıkış yolu, sonra da Abdullah’ın Âmine ile evliliği ve vefatı.",
    "Bu dersteki olayların hepsi siyer rivayetidir; İbn İshâk bu haberi anlatırken kendisi de “onların dediğine göre, doğrusunu Allah bilir” anlamında bir ifade kullanır. Bu yüzden yaşananları tarih bilgisi olarak okuyacağız, hadis gibi değil. Âyet ve sahih hadisleri ise kaynaklarıyla ayrıca vereceğiz."
  ]},
  {"baslik": "Hübel’in önünde oklar", "metin": [
    "Zemzem’i kazarken Kureyş’ten gördüğü sıkıntı ve yalnızlık Abdülmuttalib’in içinde bir yara bırakmıştı. O günlerde, yanında sadece bir oğlu varken, “Bana on oğul verilir de onlar büyüyüp beni koruyacak hâle gelirlerse, birini Kâbe’nin yanında Allah için keseceğim” diye adak adamıştı. (İbn Hişâm 1/150, siyer rivayeti)",
    "Yıllar geçti, Abdülmuttalib’in on oğlu oldu. Onlar da büyüyüp babalarını koruyacak yaşa gelince Abdülmuttalib hepsini topladı. Adağını anlattı ve onları, Allah’a verilen sözün yerine getirilmesine çağırdı. Oğulları ona itaat ettiler: “Nasıl yapalım?” dediler. Abdülmuttalib şöyle dedi: “Her biriniz bir fal oku alsın, üzerine kendi adını yazsın, sonra bana getirsin.” (İbn Hişâm 1/150-151)",
    "Hepsi okunu getirdi. Abdülmuttalib oğullarını alıp Kâbe’nin içine, Hübel adlı putun yanına girdi. Hübel’in önünde bir kuyu vardı; Kâbe’ye adanan hediyeler orada toplanırdı. Putun yanında yedi tane fal oku dururdu. Arapların bir işte tereddüde düştüğü, mesela bir çocuğu sünnet edecekleri, evlilik yapacakları, bir ölüyü gömecekleri ya da bir kişinin nesebinden şüphe edecekleri zaman başvurdukları yer burasıydı. Yüz dirhem ile bir deve verirler, okları atan kişiye giderler, “Ey ilahımız, falan kişinin oğlu falan hakkında şunu yapmak istiyoruz, doğruyu çıkar” diye bu putun önünde ok attırırlardı. (İbn Hişâm 1/151-152)",
    "Abdülmuttalib oklara bakan adama, “Oğullarım adına oklarını at” dedi ve adağını ona da anlattı. Her oğul kendi okunu verdi. Abdülmuttalib’in en küçük oğlu Abdullah’tı; Abdullah ile Zübeyr ve Ebû Tâlib aynı anneden, Mahzûmoğulları’ndan Fâtıma’nın çocuklarıydı. (İbn Hişâm 1/152)"
  ], "aciklama": [
    "Hikâyede dikkat çekici bir yer var: Abdülmuttalib Allah’a adak adıyor, ama kararı Hübel’in önünde fal oklarına bırakıyor. Putperestliğin nasıl iç içe girdiğini burada görüyoruz: Allah’a inanıyorlar, ama işlerini putun önünde, putla çözmeye çalışıyorlar. Bu, ilk derste gördüğümüz “tevhidden putlara” yolculuğunun bir devamıdır.",
    "Kur’ân bu âdeti kesin olarak kaldırdı: “Fal oklarıyla kısmet aramanız da size haram kılındı; bu bir fısktır.” (Mâide, 3) Bugün bizim için mesele, ok atmak değildir elbette. Ama kararsız kaldığımızda önce Allah’a danışmak yerine “nazar boncuğu”na, burcuna ya da falcının sözüne bakmak, aynı yolun bugünkü hâlidir. Müslüman’ın yolu istihâredir: Allah’a sığınıp yapabileceğini yapmak, sonra tevekkül etmek.",
    "Oğulların tavrına da bakalım: Hiçbiri “Baba, bu adak caiz değil” demiyor, “Nasıl yapalım?” diyorlar. Onlar için baba sözü ağırdı, ama bu itaat yanlış bir şeye gidiyordu. Bunun cevabını biraz sonra Kureyş verecek."
  ], "ornek": [
    "Biri öfkeli bir günde “Bir daha o adamla konuşursam şöyle olsun” diye yemin eder. Aradan yıllar geçer, öfke biter ama söz hâlâ ortadadır. Abdülmuttalib’in adağı da kırgın bir günde verilmiş, yıllar sonra karşısına büyük bir imtihan olarak çıkmıştı.",
    "Bugün de zor bir karar anında “Ne yapsam?” diye ilk önce internette burç yorumu açan insanlar var. Hübel’in önündeki oklar sadece kâğıttan, ekrandan ibaret hâle gelmiş olsa da mesele aynı: Kararımın gerçek sahibine mi, başka bir şeye mi dayanıyorum?"
  ]},
  {"baslik": "Ok Abdullah’a çıkıyor", "metin": [
    "Abdülmuttalib, oklara bakan adama oğullarının oklarını verdi. Oklara bakacağı sırada kendisi Hübel’in yanında durup Allah’a dua etti. Adam okları attı ve ok Abdullah’a çıktı. Abdullah, Abdülmuttalib’in en sevdiği oğluydu; o, okun başkasına çıkıp Abdullah’ın kurtulmasını umuyordu. Ama ok, Efendimiz’in babası olacak bu oğula çıktı. (İbn Hişâm 1/152-153)",
    "Abdülmuttalib, Abdullah’ı elinden tuttu, bıçağı aldı ve onu, Kâbe’nin yakınındaki İsâf ile Nâile adlı putların yanına, kesmek için götürdü. Bunu gören Kureyşliler meclislerinden kalkıp geldi: “Ne yapıyorsun ey Abdülmuttalib?” “Onu keseceğim.” Kureyş ile Abdülmuttalib’in diğer oğulları şöyle dedi: “Vallahi bir mazeret bulmadıkça sen onu kesemezsin. Böyle bir şey yaparsan, bir daha her adam oğlunu getirip keser; insanlar nasıl yaşar?” (İbn Hişâm 1/153)",
    "Abdullah’ın dayıları Mahzûmoğulları’ndan Mugîre b. Abdullah da şöyle dedi: “Vallahi mazur görülecek bir çözüm bulmadan onu kesemezsin. Fidyesi mallarımızla verilecekse biz öderiz.” Kureyş ve oğulları şu teklifi yaptı: “Bunu yapma. Onu Hicaz’a götür. Orada tâbii olan, yani gaibden haber getirdiği söylenen bir kadın var. Ona sor. Sonra yolunu seçersin: Sana onu kesmeyi söylerse keser, sizin için bir çıkış yolu gösterirse onu kabul edersin.” (İbn Hişâm 1/153)"
  ], "aciklama": [
    "Siyerin bu sahnesi bize bir tarafıyla çok tanıdık gelmeli: Baba ile oğul, bıçak ve bir kurban. İbrâhim ile İsmâil’in hikâyesini hatırlayalım. Orada baba, Allah’ın emriyle bunu yapıyordu ve Allah, oğul yerine “büyük bir kurbanlık” bağışladı: وَفَدَيْنَاهُ بِذِبْحٍ عَظِيمٍ ((“Ona büyük bir kurbanlık fidye verdik.” Sâffât, 107)) Burada ise durum başka: Kimse bunu Allah’ın emrettiğini söylemiyor. Bu, kırgınlıkla verilmiş bir sözden doğan bir adaktı.",
    "İslâm’ın hükmü açıktır: İnsan öldürmek bir ibadet olamaz. Efendimiz şöyle buyurmuştur: “Kim Allah’a itaat etmeyi adarsa itaat etsin; kim Allah’a isyan etmeyi adarsa isyan etmesin.” (Buhârî, Eymân ve’n-Nüzûr) Masum bir canı kıymak bir isyandır; böyle bir adak yerine getirilmez. Efendimiz ayrıca adağın, kaderde olmayan bir şeyi getirmediğini, sadece cimriden bir şey çıkardığını da söylemiştir. (Müslim, Nezir)",
    "Kureyş’in tepkisi çok önemli: Cahiliye Mekke’sini sadece vahşilik olarak düşünmeyelim. Burada bir şehir meclisi, bir toplum vicdanı var. “Bu yola açılırsak herkes oğlunu kesmeye başlar” diye sorumluluk hissediyorlar. Abdülmuttalib’in şerefini korumak, ama aynı zamanda adağa da bir çıkış yolu bulmak istiyorlar. Aklın, akrabalığın ve toplumsal sorumluluğun birlikte çalıştığı bir an bu.",
    "Dayıların “Fidyesini biz veririz” demesi de çok değerli. Abdullah’ın akrabaları, onu yalnız bırakmıyor. Zor anda yanında duran akraba, bir ailenin en büyük sermayesidir."
  ], "ornek": [
    "Bir ailede baba, öfkeyle verdiği bir karara sonuna kadar sarılmak ister. O sırada ailenin akıllı bir üyesi söze girer: “Böyle yaparsan sonrası çok kötü olur, gel bir çıkış yolu bulalım.” Kureyş’in o gün yaptığı buydu: Büyüğe saygıyı bozmadan hataya engel olmak.",
    "Sınav öncesi bir genç, “Ya başarılı olursam şunu adayacağım” diye ağır bir söz verir. Kaygıyla verilen sözler zamanla yük olur. Bu yüzden dinimiz adağı övmemiş, yerine getirilmesi gereken sözleri özenle seçmemizi istemiştir."
  ]},
  {"baslik": "Yüz deve", "metin": [
    "Abdülmuttalib, Abdullah ve beraberindekiler Medine’ye vardılar. Kâhineyi Hayber’de buldular ve oraya kadar yola devam ettiler. Abdülmuttalib ona kendi haberini, oğlunun haberini, oğlu hakkında ne yapmak istediğini ve adağını anlattı. Kadın şöyle dedi: “Bugün gidin, benim tâbiim gelsin, ona soracağım.” Dışarı çıktılar; Abdülmuttalib orada durup Allah’a dua etti. Ertesi gün tekrar gittiler. Kadın: “Haber geldi. Sizde bir kişinin diyeti kaç deve?” diye sordu. “On deve” dediler; o günkü âdet buydu. (İbn Hişâm 1/153)",
    "Kadın dedi ki: “Memleketinize dönün. Sonra arkadaşınızı, yani Abdullah’ı ve on deveyi yan yana getirin. Hem onun hem develerin üzerine ok atın. Ok Abdullah’a çıkarsa develeri artırın, Rabbiniz razı olana kadar. Ok develere çıkarsa onları onun yerine boğazlayın; Rabbiniz razı olmuştur, arkadaşınız kurtulmuştur.” (İbn Hişâm 1/153)",
    "Mekke’ye döndüler. Abdülmuttalib Hübel’in yanında durup dua ederken Abdullah ile on deveyi yan yana getirdiler ve ok attılar. Ok Abdullah’a çıktı. Develeri yirmiye çıkardılar, ok yine Abdullah’a çıktı. Otuz, kırk, elli, altmış, yetmiş, seksen, doksan… Her turda Abdülmuttalib duada duruyordu. Deve sayısı yüze çıkınca ok nihayet develere çıktı. (İbn Hişâm 1/153-154)",
    "Orada bulunan Kureyşliler: “Rabbinin rızası tamam oldu, ey Abdülmuttalib!” dediler. Abdülmuttalib ise şöyle dedi: “Hayır, vallahi! Üç kez daha atmadan olmaz.” Üç kez daha ok attılar; üçünde de ok develere çıktı. Yüz deve boğazlandı ve hiç kimse engellenmeden, isteyenin alması için bırakıldı. (İbn Hişâm 1/154)"
  ], "aciklama": [
    "Yüz deve, o gün Arap toplumunun en büyük diyetiydi. Mekke’de bir canın diyeti o gün on devedi; kâhine bunu yüze kadar çıkarmayı söyledi. Daha sonra İslâm da bir canın diyetini yüz deve olarak belirledi. (Nesâî, Kasâme; Amr b. Hazm’ın mektubu) Yani bu hikâye, can bedeli konusunda bir hukuk meselesine de dokunuyor.",
    "Abdülmuttalib’in turlar boyunca duada durması çok güzel bir detay. Yüz devenin ve bir sürü okun arasında, her seferinde ellerini açıp Allah’a dönüyor. Oğlunun hayatı, bir babanın duasının tam ortasında duruyor.",
    "Develerin kesilip herkese bırakılması, Mekke’nin cömertlik âdetinin de örneğidir: Abdullah’ın canının bedeli, fakirin, yolcunun, aç olanın sofrasına dönüştü. Bir musibetten kurtulmanın en güzel şükrü, bunu başkasıyla paylaşmaktır.",
    "Not: Halk arasında bilinen “Ben iki kurbanlığın oğluyum” sözü, hadis âlimlerince sağlam kabul edilmediği için dersimize alınmamıştır."
  ], "ornek": [
    "Ağır bir ameliyattan sağ çıkan bir yakınımız için kurban keseriz ya da bir sofra kurup komşuyu doyururuz. Bu, Abdülmuttalib’in o yüz devesinin küçük bir yankısıdır: Şükür, nimeti paylaşmaktır.",
    "Hasta çocuğunun yanında bekleyen bir anne babayı düşünelim: Doktoru arar, ilacı verir, bir yandan da dua eder. Çaba ile dua yan yana yürür. Abdülmuttalib’in her turda yeniden dua etmesi bunu hatırlatır."
  ]},
  {"baslik": "Abdullah ile Âmine", "metin": [
    "Abdülmuttalib, Abdullah’ın elinden tutarak Kâbe’den ayrıldı. Yolda Esedoğulları’ndan bir kadın, Varaka b. Nevfel’in kız kardeşi, Kâbe’nin yanında Abdullah’ın yüzüne bakıp şöyle dedi: “Nereye gidiyorsun, ey Abdullah?” “Babamla.” Kadın: “Senin için kesilen develer kadar sana vereyim; hemen şimdi benimle birlikte ol” dedi. Abdullah: “Ben babamla beraberim. Ona karşı gelemem, ondan ayrılamam” diye cevap verdi. (İbn Hişâm 1/154-155, siyer rivayeti)",
    "Abdülmuttalib oğlunu alıp Zühreoğulları’nın o günkü reisi Vehb b. Abdimenâf’a götürdü ve ona kızı Âmine’yi istedi. Vehb kızını Abdullah’a verdi. İbn İshâk, Âmine’nin o gün Kureyş kadınları içinde soy ve mevki bakımından en seçkin kadın olduğunu söyler. (İbn Hişâm 1/155)",
    "Abdullah, Âmine ile evlenince Âmine Efendimiz’e hamile kaldı. İbn İshâk’a göre Efendimiz, hem baba hem anne tarafından, kavminin soyca en seçkini ve şerefçe en büyüğü oldu. (İbn Hişâm 1/155-156)",
    "Zühreoğulları ile Hâşimoğulları’nın akrabalığı bundan ibaret değildi. Abdülmuttalib’in hanımı Hâle de Zühre soyundandı; Efendimiz’in amcası Hamza ile halası Safiyye’nin annesi Hâle’dir. (İbn Hişâm 1/108) Hâle’nin babası Vüheyb, Âmine’nin babası Vehb’in kardeşidir; yani Hâle, Âmine’nin amcasının kızıdır. İki aile birbirine çok yakındı."
  ], "aciklama": [
    "Abdullah bu sahnede genç bir adam olarak karşımıza çıkıyor. İki özelliği dikkat çekiyor: Babasına saygı ve kendisine kolayca sunulan bir şeyi geri çevirmesi. Gençlik, hevesin en güçlü olduğu çağdır; Abdullah iffetin ve edebin örneği olarak anılır. (Bu haber, siyer rivayetidir.)",
    "Bu sahnenin ayrıntılarında, kadının Abdullah’ı neden çağırdığına dair başka rivayetler de vardır. Bunların bir kısmı, kadının Varaka’dan “Bu ümmette bir peygamber çıkacak” sözünü duyduğunu ve bu yüzden Abdullah’ı çağırdığını anlatır, bazısı daha da ileri gider. Bu ayrıntılar sağlam senetle gelmediği için derse almadık.",
    "Efendimiz’in köklü ve itibarlı bir aileden gelmesini, ilk derste gördüğümüz sahih hadisle birlikte anıyoruz: Allah, İsmâil’in çocuklarından Kinâne’yi, Kinâne’den Kureyş’i, Kureyş’ten Hâşimoğulları’nı seçti. (Müslim, Fezâil)",
    "İbn İshâk, Âmine’yi o gün Kureyş kadınlarının en seçkini olarak tarif eder. Efendimiz’in annesi, Kureyş’in en itibarlı kadınlarından biriydi."
  ], "ornek": [
    "Bir gence kolay yoldan, ama haram bir kazanç teklif edilir ve “Ailemin yüzüne bakamam” diyerek reddeder. Abdullah’ın “Babamla beraberim” demesi, aynı duruştur.",
    "Evlilik düşünen bir aile, ilk önce ailenin dinine, ahlâkına ve güvenine bakar. Abdülmuttalib de oğlu için servet ya da gösteriş aramadı; soy, iffet ve itibar aradı."
  ]},
  {"baslik": "Doğmadan yetim", "metin": [
    "Abdullah ile Âmine’nin birlikte geçirdiği zaman çok kısa sürdü. İbn Hişâm şöyle anlatır: Efendimiz’in babası Abdullah b. Abdülmuttalib çok geçmeden vefat etti; Âmine henüz Efendimiz’e hamileydi. (İbn Hişâm 1/157)",
    "İbn Hişâm bundan fazla bir ayrıntı vermez. Yani Efendimiz babasını hiç görmedi; dünyaya gelmeden önce yetim kaldı. Kur’ân daha sonra Efendimiz’e bunu hatırlatır: أَلَمْ يَجِدْكَ يَتِيمًا فَآوَى ((“Seni yetim bulup da barındırmadı mı?” Duhâ, 6))",
    "Efendimiz’in annesi Âmine de, ilerleyen derslerde göreceğimiz gibi, onu altı yaşındayken kaybedecekti. (İbn Hişâm 1/167) Yani Efendimiz’in çocukluğu hasretle, ama Allah’ın korumasıyla geçecekti."
  ], "aciklama": [
    "Allah Teâlâ son peygamberini yetim olarak büyüttü. Bunda ne büyük bir hikmet olabilir? Her yetim çocuğun yüreğine, “Senin de Efendimiz gibi bir sığınağın var” diye dokunmuş oluyor. Efendimiz yetimin acısını ders kitabından değil, kendi hayatından bilir.",
    "Duhâ Sûresi, o tarifsiz acıyı ve Allah’ın verdiği sığınağı tek bir cümleyle hatırlatıyor: “Seni yetim bulup barındırmadı mı?” Efendimiz de yıllar sonra yetime sahip çıkmayı en yüksek ahlâkî görevlerden biri olarak öğretti: “Ben ile yetime sahip çıkan kimse cennette şöyle beraberiz.” dedi ve işaret parmağı ile orta parmağını birleştirdi. (Buhârî, Edeb)",
    "Dedesi Abdülmuttalib’in o sırada ne yapacağını, annesi Âmine’nin neler yaşadığını ve Efendimiz’in dünyaya nasıl geldiğini sonraki derslerde okuyacağız. Önce Fil Vakası’na, yani Efendimiz’in doğumundan kısa bir süre önceki büyük olaya bakacağız."
  ], "ornek": [
    "Mahalledeki yetim bir çocuğun okul alışverişini kimse yapmayabilir. Bir komşu bunu fark edip çocuğa çanta, defter alırsa, o gün Efendimiz’in bu hadisini yaşamış olur.",
    "Babalar Günü’nde okulda herkes babasına kart yaparken babası olmayan çocuğun yüzü bir an düşer. Öğretmen ya da bir büyük o an ona hiçbir şey söylemeden yanına otursa, Efendimiz’in yetim sevgisinden küçük bir pay almış olur."
  ]}
 ],
 "sorular": [
  "Abdülmuttalib, kırgınlıkla verdiği sözün altında ezilmek üzereydi. Sen öfkeyle bir söz verdiğinde bunun yükünü nasıl taşıdın?",
  "Abdullah’a sunulan kolay yolu “Babamla beraberim” diyerek reddetmesinden bugün kendin için ne öğrenirsin?",
  "Yetim bir çocuğa bu hafta ne yapabilirsin? Efendimiz’in “yetime sahip çıkan benimle cennette” müjdesine nasıl ortak olabilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Adak ve Hübel’in önündeki oklar: İbn Hişâm, 1/150-152. Abdullah’a ok çıkması, Kureyş’in itirazı ve kâhine gidiş: İbn Hişâm, 1/152-153. Yüz deve: İbn Hişâm, 1/153-154. Esedoğulları’ndan kadın, Âmine ile evlilik, hamilelik: İbn Hişâm, 1/154-156 (siyer rivayeti). Abdullah’ın vefatı: İbn Hişâm, 1/157. Hamza’nın ve Safiyye’nin annesi Hâle: İbn Hişâm, 1/108. Âmine’nin vefatı: İbn Hişâm, 1/167.',
  'Âyet: Mâide Sûresi, 3 (fal okları); Sâffât Sûresi, 107 (büyük kurbanlık); Duhâ Sûresi, 6 (yetim). Hadis: “Kim Allah’a itaat etmeyi adarsa…”: Buhârî, Eymân ve’n-Nüzûr. Adağın kaderi değiştirmediği: Müslim, Nezir. Yüz deve diyet: Nesâî, Kasâme (Amr b. Hazm’ın mektubu). “Ben ile yetime sahip çıkan kimse…”: Buhârî, Edeb. Seçilmiş nesil: Müslim, Fezâil.',
  'Bu dersteki tarihî bilgiler siyer rivayetidir; hadis kadar sağlam senetle gelmez. Esedoğulları’ndaki kadının Abdullah’a teklifiyle ilgili ek rivayetler ve “iki kurbanlığın oğluyum” sözü sağlam kabul edilmediği için derse alınmadı.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}

ACIKLAMA_UST = '''/* ============================================================
   DERS: {baslik}

   Siyer – Efendimiz’in Hayatı dizisi.
   Konu sırası: sohbette okunan Salih Suruç kitabı. Metin ondan alınmadı
   (telifli): Kur’ân, sahih hadis ve İbn Hişâm’dan BİZİM anlatımımız.
   Hadisler : Sadece sahih/sağlam olanlar, kaynak olarak sadece kitap adı.
   Siyer haberleri “siyer rivayeti” diye ayrıca işaretlenir.
   ============================================================ */

'''

SECILI = sys.argv[2:]   # ör. siyer-3; boşsa hepsi
for d in (D1, D2, D3):
    if SECILI and d['id'] not in SECILI:
        continue
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    say = sum(len(x) for b in d['bolumler'] for k in ('metin', 'aciklama', 'ornek') for x in b.get(k, []))
    print(d['id'], 'toplam', say)
