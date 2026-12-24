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
    "Hâşim’in Medine’de evlenmesi, ilerideki bir olayın hazırlığı gibidir. Efendimiz’in dedesi Abdülmuttalib’in annesi, yani babasının babaannesi Medineli oldu. Yıllar sonra Efendimiz hicret ettiğinde Medine’de akrabalarının yanına gidecekti."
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

# ------------------------------------------------------------------
D4 = {
 "id": "siyer-4",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 4: Fil Vakası",
 "ozet": "Yemen’den gelen koca bir ordu, önünde bir fil, hedefi Kâbe. Abdülmuttalib’in “Ben develerin sahibiyim; evin de bir sahibi var” sözü, çöken fil, ebâbîl kuşları ve Fîl sûresi. Bu olayın yaşandığı yıl, Efendimiz’in doğduğu yıldır.",
 "okunus": {
  "أَلَمْ تَرَ كَيْفَ فَعَلَ رَبُّكَ بِأَصْحَابِ الْفِيلِ": "Elem tera keyfe fe‘ale rabbüke bi-ashâbi’l-fîl.",
  "أَلَمْ يَجْعَلْ كَيْدَهُمْ فِي تَضْلِيلٍ": "Elem yec‘al keydehum fî tadlîl.",
  "وَأَرْسَلَ عَلَيْهِمْ طَيْرًا أَبَابِيلَ": "Ve ersele aleyhim tayran ebâbîl.",
  "تَرْمِيهِمْ بِحِجَارَةٍ مِنْ سِجِّيلٍ": "Termîhim bi-hicâratin min siccîl.",
  "فَجَعَلَهُمْ كَعَصْفٍ مَأْكُولٍ": "Fe-ce‘alehum ke-asfin me’kûl."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen ders Abdullah’ın vefatıyla bitmişti: Âmine hamileydi ve Efendimiz doğmadan yetim kalmıştı. Bu derste, Efendimiz’in doğumundan kısa bir süre önce Mekke’nin yaşadığı büyük olayı okuyoruz: Fil Vakası.",
    "Yemen’de Habeş Krallığı adına hüküm süren Ebrehe, Arapları Kâbe’den çevirmek için büyük bir kilise yaptırır. Bu olmayınca Kâbe’yi yıkmaya karar verir ve önünde bir fil, koca bir orduyla Mekke’ye yürür.",
    "Bu olayın bir kısmını Kur’ân bize Fîl sûresinde anlatır; o kısım kesindir. Ayrıntıları ise İbn İshâk’tan, yani siyer rivayetinden okuyacağız. Bir de önemli bir not: Araplar o yılı bir daha unutmadılar ve ona “Fil Yılı” dediler. Efendimiz işte bu yıl dünyaya geldi."
  ]},
  {"baslik": "Ebrehe’nin kilisesi", "metin": [
    "Ebrehe, Yemen’in başşehri San‘a’da, kendi zamanında yeryüzünde benzeri görülmemiş bir kilise yaptırdı. Arapların ona verdiği ad “Kulleys”ti. Sonra Habeş kralı Necâşî’ye şöyle yazdı: “Ey kral! Senin için senden önceki hiçbir kral için yapılmamış bir kilise yaptım. Arapların haccını buraya çevirmeden de durmayacağım.” (İbn Hişâm, siyer rivayeti)",
    "Ebrehe’nin bu mektubu Araplar arasında duyuldu. Kinâne kabilesinden, hac aylarının takvimini düzenleyen ailelerden bir adam buna çok öfkelendi. Yola çıktı, kiliseye geldi ve içini kirletip kendi yurduna döndü. Böylece “Bu kilise hacca layık değil” demek istemişti. (İbn Hişâm, siyer rivayeti)",
    "Ebrehe’ye haber verdiler: “Bunu, Arapların haccettiği Mekke’deki evin ehlinden biri yaptı. ‘Arapların haccını buraya çevireceğim’ sözünü duyunca öfkelendi.” Ebrehe de öfkelendi ve o evi yıkmak için Mekke’ye yürüyeceğine yemin etti. Habeşlilere hazırlanmalarını emretti. Ordunun önüne de bir fil koydu. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Hikâyenin başlangıcında bir yarış var: Kâbe ile yapılmış bir kilise. Ebrehe şöyle düşünüyor: “Daha büyük, daha gösterişli bir bina yaparsam insanlar buraya gelir.” Ama insanların kalbini Kâbe’ye çeken şey, Kâbe’nin taşı ya da süsü değildi. Kâbe, İbrâhim aleyhisselâmın duasıyla yükselmiş, Allah’ın evi olarak bilinen bir yerdi.",
    "Bu, bugün de karşımıza çıkan bir yanlıştır: Bütün işi binada, görüntüde, büyüklükte sanmak. Bina inşaattır, ama asıl mesele gönülleri ihya etmektir. Altı yüzyıllık bir camiyi ziyarete hâlâ akın akın insan gitmesi, mermerinden değil, içinde kılınan namazdan ve okunan Kur’ân’dandır.",
    "Kinâneli adamın yaptığı çirkin bir şeydi; ama Ebrehe’nin cevabı çok daha büyük bir haddi aşmaktı: Bir kişinin yaptığı yüzünden Allah’ın evini yıkmaya kalkmak."
  ], "ornek": [
    "Bir mahallede eski, sade bir cami var. Biri hemen yanına mermer döşeli, avizeli, çok daha büyük bir cami yaptırıyor ve “Cemaat buraya gelsin” diyor. Ama cemaat yine eski camiye gidiyor; çünkü orada yıllardır kendilerini tanıyan, onlarla ağlayıp gülen bir imam var. Gönül binaya değil, ruha bağlanır.",
    "Bugün de bazı şirketler “En büyük reklamı biz yaparsak herkes bizden alır” diye düşünür. Ama müşteriyi tutan şey reklam değil, güvendir. Ebrehe, güveni ve kutsiyeti parayla, taşla satın alabileceğini sandı."
  ]},
  {"baslik": "“Ben develerin sahibiyim”", "metin": [
    "Ebrehe yola çıkınca Araplar bunu çok büyük bir mesele saydılar. Yolda karşısına çıkıp savaşanlar oldu; ama Ebrehe hepsini yendi. Tâif’e varınca oranın halkı “Bizim evimiz senin aradığın ev değil” dediler ve ona Mekke’nin yolunu gösterecek birini verdiler. Ebrehe, Mekke’nin yakınındaki Muğammes denen yere kadar geldi. (İbn Hişâm, siyer rivayeti)",
    "Ebrehe’nin öncü birlikleri Mekke’nin çevresindeki hayvanları topladı. Bunların arasında, o gün Kureyş’in büyüğü ve efendisi olan Abdülmuttalib’in iki yüz devesi de vardı. Kureyş önce savaşmayı düşündü; sonra buna güçlerinin yetmeyeceğini anlayıp vazgeçti. (İbn Hişâm, siyer rivayeti)",
    "Ebrehe bir elçi gönderip şöyle dedi: “Ben sizinle savaşmaya gelmedim; sadece bu evi yıkmaya geldim. Önüme çıkmazsanız kanınıza ihtiyacım yok.” Abdülmuttalib şöyle cevap verdi: “Vallahi biz onunla savaşmak istemiyoruz, buna gücümüz de yok. Bu, Allah’ın saygıdeğer evidir, dostu İbrâhim’in evidir. Allah onu korursa kendi evini ve harem bölgesini korumuş olur.” (İbn Hişâm, siyer rivayeti)",
    "Sonra Abdülmuttalib, Ebrehe’nin huzuruna çıktı. Ebrehe onu görünce heybetinden etkilendi; tahtından inip onu yanına, halısının üzerine oturttu. “İhtiyacın nedir?” diye sordu. Abdülmuttalib, “Kralın, benden aldığı iki yüz deveyi geri vermesi” dedi.",
    "Ebrehe tercümanına şöyle dedi: “Söyle ona: Seni ilk gördüğümde beğenmiştim; konuşunca gözümden düştün. Benimle aldığım iki yüz deve hakkında konuşuyorsun da, senin ve atalarının dini olan, yıkmaya geldiğim evi hiç konuşmuyorsun!” Abdülmuttalib şöyle dedi: “Ben develerin sahibiyim. O evin de bir sahibi var; onu O koruyacak.” (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Abdülmuttalib’in cevabı, bu dersin en meşhur cümlesidir: “Ben develerin sahibiyim; evin de bir sahibi var.” İlk bakışta Ebrehe haklı gibi görünür: Koca Kâbe yıkılacakken deve mi istenir? Ama Abdülmuttalib aslında çok derin bir şey söylüyor: Benim sorumluluğum benim malımdır; o evin sorumlusu ise onun sahibidir.",
    "Bu cümlenin içinde, putperest bir toplumda bile kalan bir tevhid kırıntısı var. Abdülmuttalib Kâbe’nin içindeki putlara değil, “evin Sahibi”ne güveniyor. Biraz sonra yaptığı duada da putlardan değil, Allah’tan yardım isteyecek.",
    "Ama bir şeyi de unutmayalım: Bu söz, “Ben bir şey yapmam, Allah halleder” tembelliği değildir. Abdülmuttalib elinden gelen her şeyi yaptı: Ebrehe ile konuştu, malını istedi, halkını tedbir için dağlara çıkardı. Gücünün yetmediği yerde ise işi Sahibine bıraktı. Tevekkül budur."
  ], "ornek": [
    "Bir baba düşünelim: Evine hırsız girmiş. Polisi arar, kapıya kilit taktırır, elinden geleni yapar. Ama gece yatarken “Allah’ım, evimi sana emanet ettim” der. Sebebe sarılmak ve Sahibine güvenmek, ikisi birden.",
    "Bir anne, ateşi yükselen çocuğunu hastaneye götürür. Doktor ilacı verir, gerisini beklemek gerekir. Anne koridorda “Ben elimden geleni yaptım, gerisi senin Rabbim” der. Abdülmuttalib’in develer için konuşup Kâbe’yi Sahibine bırakması da işte böyle bir teslimiyettir."
  ]},
  {"baslik": "Kâbe’nin kapısında bir dua", "metin": [
    "Ebrehe develeri geri verdi. Abdülmuttalib Kureyş’e döndü, olanları anlattı. Ordunun zulmünden korkulduğu için onlara Mekke’den çıkıp dağların tepelerine, vadilere sığınmalarını emretti. (İbn Hişâm, siyer rivayeti)",
    "Sonra kalkıp Kâbe’nin kapısının halkasını tuttu. Kureyş’ten bir grup da onunla birlikte Allah’a dua ediyor, Ebrehe’ye ve ordusuna karşı O’ndan yardım istiyordu. Abdülmuttalib kapının halkasını tutarken şöyle diyordu:",
    "“Allah’ım! Kul kendi evini korur; sen de kendi evini koru. Onların haçı ve tuzakları yarın senin kudretine galip gelmesin.” (İbn Hişâm, siyer rivayeti)",
    "Sonra halkayı bıraktı ve yanındakilerle birlikte dağların tepelerine çıktı. Ebrehe Mekke’ye girince ne yapacak diye beklemeye başladılar."
  ], "aciklama": [
    "Bu duanın en dokunaklı yanı sadeliği: “Kul kendi evini korur; sen de kendi evini koru.” Abdülmuttalib’in o gün elinde ne ordu ne silah vardı. Ama doğru kapıyı çalmayı biliyordu.",
    "Dikkat edelim: Kâbe’nin içinde o gün yüzlerce put vardı. Ama Abdülmuttalib, en zor anda putlara değil, Allah’a sığındı. Kur’ân bu hâli başka bir yerde anlatır: Müşrikler gemide fırtınaya yakalanınca dini sadece Allah’a has kılarak dua ederler. (Ankebût, 65) İnsanın fıtratı, gerçek tehlike anında asıl Sahibini hatırlar.",
    "Mekke halkının dağlara çekilmesi de bir tedbirdir. Kâbe’yi koruyamayacaklarını biliyorlardı; ama kendi canlarını korumak onların vazifesiydi."
  ], "ornek": [
    "Ağır bir ameliyata giren bir yakınımız var. Doktorlar kapıyı kapatıyor; artık yapacak bir şey yok. O koridorda en çok namaz kılınan, en çok dua edilen yer olur. Mekke halkı da o gece dağların tepesinde, Abdülmuttalib’in duasıyla beklemişti.",
    "Bir çocuk okulda haksızlığa uğruyor ve gücü yetmiyor. Eve gelip babasına anlatıyor: “Babacığım, sen bir şey yap.” Abdülmuttalib’in duası da biraz böyle: “Rabbim, bu senin evin; sen bir şey yap.”"
  ]},
  {"baslik": "Fil çöküyor", "metin": [
    "Sabah olunca Ebrehe Mekke’ye girmek için hazırlandı. Filini hazırladı, ordusunu dizdi. Kâbe’yi yıkıp Yemen’e dönmeye kararlıydı. (İbn Hişâm, siyer rivayeti)",
    "Fili Mekke’ye doğru çevirdiler. Ama fil çöktü. Kalkması için vurdular; kalkmadı. Başına vurdular; yine kalkmadı. Yemen’e doğru çevirdiler; kalktı ve koşmaya başladı. Şam’a doğru çevirdiler; yine kalktı. Doğuya çevirdiler; yine yürüdü. Mekke’ye doğru çevirdiler; yine çöktü. (İbn Hişâm, siyer rivayeti)",
    "Tam o sırada Allah onların üzerine denizden kırlangıçlara benzeyen kuşlar gönderdi. Her kuşun üç taşı vardı: biri gagasında, ikisi ayaklarında. Taşlar nohut ve mercimek büyüklüğündeydi. İsabet ettiği kimse helâk oluyordu. Ordu geldiği yoldan kaçmaya başladı. Ebrehe de yaralandı; Yemen’e götürüldü ve orada öldü. (İbn Hişâm, siyer rivayeti)",
    "Hz. Âişe validemiz şöyle demiştir: “Filin sürücüsünü ve bakıcısını Mekke’de gördüm; ikisi de kör ve kötürümdü, insanlardan yiyecek dileniyorlardı.” (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Filin Mekke’ye doğru çöküp başka yönlere yürümesi, bu olayın en ibretli sahnesidir. Koca bir hayvan, insanlardan daha iyi anlıyordu kime karşı yürüdüğünü.",
    "Bu sahnenin sahih bir hadiste de bir yankısı var: Hudeybiye yolculuğunda Efendimiz’in devesi Kasvâ bir yerde çöktü. Sahabe “Kasvâ huysuzlandı” dedi. Efendimiz şöyle buyurdu: “Kasvâ huysuzlanmadı; bu onun huyu da değil. Onu, fili durduran durdurdu.” (Buhârî) Yani Efendimiz Fil Vakası’nı biliyor ve onu Allah’ın Mekke’yi korumasının bir örneği olarak anıyordu.",
    "Mekke’nin fethinde de şöyle buyurmuştur: “Allah Mekke’den fili durdurdu; Resûlünü ve mü’minleri ise oraya hâkim kıldı.” (Buhârî, Müslim)",
    "Hz. Âişe’nin sözü de önemlidir: O olaydan yıllar sonra bile Mekke’de filin sürücüsünü ve bakıcısını gören insanlar vardı. Yani Fil Vakası, Efendimiz’in peygamberliği sırasında hâlâ canlı şahitleri olan bir olaydı."
  ], "ornek": [
    "Bir çocuğu düşünün: Annesi “Oraya gitme” der, o yine de koşar ama kapının önünde birden durur, içeri adım atamaz. Bazen kalbimiz, aklımızdan önce bir şeyi sezer. Filin çökmesi de böyle: Hayvan bile, girmemesi gereken yeri bildi.",
    "Bugün dünyanın en güçlü orduları bile bir virüs karşısında çaresiz kaldı. Nohut büyüklüğünde taşlarla bir ordunun dağılması, bize gücün asıl kimde olduğunu hatırlatır."
  ]},
  {"baslik": "Fîl sûresi", "metin": [
    "Allah Teâlâ, Efendimiz’e peygamberlik verdikten sonra, Kureyş’e ettiği nimetleri sayarken bu olayı da hatırlattı ve şöyle buyurdu:",
    "أَلَمْ تَرَ كَيْفَ فَعَلَ رَبُّكَ بِأَصْحَابِ الْفِيلِ ((“Rabbinin fil sahiplerine ne yaptığını görmedin mi?”))",
    "أَلَمْ يَجْعَلْ كَيْدَهُمْ فِي تَضْلِيلٍ ((“Onların tuzaklarını boşa çıkarmadı mı?”))",
    "وَأَرْسَلَ عَلَيْهِمْ طَيْرًا أَبَابِيلَ ((“Üzerlerine sürü sürü kuşlar gönderdi.”))",
    "تَرْمِيهِمْ بِحِجَارَةٍ مِنْ سِجِّيلٍ ((“O kuşlar onlara pişmiş çamurdan taşlar atıyordu.”))",
    "فَجَعَلَهُمْ كَعَصْفٍ مَأْكُولٍ ((“Sonunda onları yenmiş ekin yaprağı gibi yaptı.” Fîl, 1-5))",
    "Hemen ardından gelen Kureyş sûresinde de şöyle buyurur: “Kureyş’e kolaylık ve güven verildiği için; kış ve yaz yolculuklarına alıştırıldıkları için, onlar da bu evin Rabbine ibadet etsinler. O ki onları açlıktan doyurdu ve korkudan emin kıldı.” (Kureyş, 1-4)"
  ], "aciklama": [
    "Fîl sûresi “Görmedin mi?” diye başlar. Efendimiz bu olayı gözüyle görmedi; çünkü o yıl doğdu. Ama Mekke halkı onu ya gözüyle görmüştü ya da görenlerden dinlemişti. “Görmedin mi?” demek, “Bunu herkes biliyor, inkâr edemezsiniz” demektir.",
    "“Ebâbîl” kelimesi kuşların cinsi değil, “sürü sürü, bölük bölük” demektir. “Siccîl” ise sert, pişmiş çamurdan taş anlamına gelir. “Asf” da yaprakları yenmiş, içi boşalmış ekin sapıdır. Koca ordunun sonu, içi yenmiş bir saman gibi oldu.",
    "Kureyş sûresi ise sonucu söyler: Allah Kureyş’i korudu, onlara güven ve rızık verdi. Peki karşılığında ne istiyor? “Bu evin Rabbine ibadet etsinler.” Ama Kureyş, kendilerini kurtaran evin Rabbini bırakıp, o evin içindeki putlara taptılar.",
    "Bu olaydan sonra Araplar Kureyş’e büyük saygı göstermeye başladılar: “Onlar Allah’ın ehlidir; Allah onları korudu” dediler. (İbn Hişâm, siyer rivayeti) Bu saygı, birkaç ay sonra o şehirde doğacak bir peygamberin sesinin uzaklara ulaşmasına zemin hazırladı."
  ], "ornek": [
    "Bir öğrenci sınavdan önce çok çaresiz kalıyor, “Allah’ım, bu sefer geçirirsen bir daha namazı bırakmayacağım” diyor. Sınavı geçiyor. Sonra? Hayat devam ediyor, söz unutuluyor. Kureyş’in hâli de biraz buydu.",
    "Ağır bir kazadan kurtulan biri “Bu bana ikinci bir hayat” der ve hayatını değiştirir. Bir başkası aynı kazadan kurtulur, ertesi gün yine eskisi gibi yaşar. Aynı nimet, iki farklı karşılık."
  ]},
  {"baslik": "Fil Yılı’nda bir doğum", "metin": [
    "Araplar bu olaydan sonra yıllarını onunla saymaya başladılar ve o yıla “Fil Yılı” dediler. Efendimiz de bu yılda, miladi 571 yılı civarında dünyaya geldi.",
    "Sahabeden Kays b. Mahreme şöyle der: “Ben ve Resûlullah Fil Yılı’nda doğduk.” (Tirmizî)",
    "Böylece Allah, son peygamberini dünyaya getirmeden hemen önce, onun doğacağı şehri ve o şehrin ortasındaki evi, herkesin gözü önünde korumuş oldu."
  ], "aciklama": [
    "Fil Vakası ile Efendimiz’in doğumu arasında, rivayetlere göre birkaç hafta ya da birkaç ay vardır. Bu yakınlık tesadüf değildir. Allah, peygamberini ve Kâbe’yi, birbirinden ayrılmaz bir şekilde tarihe yazmıştır.",
    "Bu dersin bize bıraktığı soru şu: Bizim de “develerimiz” var: işimiz, evimiz, çocuklarımız. Onlar için koşturuyoruz ve bu bizim vazifemiz. Ama gücümüzün yetmediği yerde, “Bu evin bir Sahibi var” diyebiliyor muyuz?",
    "Bir sonraki derste, Fil Yılı’nın bir Rebîülevvel sabahında Mekke’de doğan bebeği, Âmine annemizin oğlunu ve onun adını okuyacağız."
  ], "ornek": [
    "Bir ailede büyük bir kriz atlatılıyor ve hemen ardından bir bebek doğuyor. O aile yıllarca şöyle anlatır: “O sene evimiz neredeyse elden gidiyordu; Allah korudu ve o sene oğlumuz doğdu.” Mekke halkı da Efendimiz’in doğumunu böyle bir yılın içinde hatırladı."
  ]}
 ],
 "sorular": [
  "Abdülmuttalib “Ben develerin sahibiyim; evin de bir sahibi var” dedi. Senin hayatında “develer” neler, “ev” ne? Hangisini Allah’a bırakıyorsun?",
  "Ebrehe insanları güzel bir binayla çekebileceğini sandı. Biz de bazen dinî hayatımızı görüntüye mi bağlıyoruz?",
  "Kureyş korundu ama “bu evin Rabbine” ibadet etmedi. Allah’ın seni koruduğu bir olayı hatırla. Ondan sonra neyi değiştirdin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Fîl sûresi; Kureyş sûresi; Ankebût, 65.',
  'Hadisler: Kasvâ’nın çökmesi, “Onu fili durduran durdurdu”: Buhârî, Şurût. “Allah Mekke’den fili durdurdu”: Buhârî, İlim; Müslim, Hac. Kays b. Mahreme, “Ben ve Resûlullah Fil Yılı’nda doğduk”: Tirmizî, Menâkıb.',
  'Fil Vakası’nın ayrıntıları (Kulleys kilisesi, Abdülmuttalib ile Ebrehe’nin konuşması, Kâbe kapısındaki dua, filin çökmesi, kuşlar, Hz. Âişe’nin sözü): İbn Hişâm, 1/43-57 (siyer rivayeti). Ordunun sayısı, filin adı ve sayısı gibi kaynaklarda farklı geçen ayrıntılar derse alınmadı.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}

# ------------------------------------------------------------------
D5 = {
 "id": "siyer-5",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 5: Doğum",
 "ozet": "Fil Yılı’nın bir Pazartesi sabahı Mekke’de bir bebek doğar. Âmine annemizin gördüğü nur, Abdülmuttalib’in sevinci, “Muhammed” ismi, ilk süt anne Süveybe ve ömür boyu yanında kalan Ümmü Eymen.",
 "okunus": {
  "وَمُبَشِّرًا بِرَسُولٍ يَأْتِي مِنْ بَعْدِي اسْمُهُ أَحْمَدُ": "Ve mübeşşiran bi-resûlin ye’tî min ba‘di’smühû Ahmed."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste Fil Vakası’nı okuduk: Allah, Kâbe’yi koca bir ordudan korudu. Araplar o yıla “Fil Yılı” dediler. Bu derste, o yılın içinde Mekke’de doğan bebeğe geliyoruz.",
    "Babası Abdullah, o doğmadan önce vefat etmişti. Annesi Âmine genç bir dul, dedesi Abdülmuttalib ise yaşlı bir Mekke büyüğüydü. Doğumu, ismini, ilk günlerini ve onu ilk kucaklayan kadınları okuyacağız.",
    "Doğumla ilgili halk arasında çok şey anlatılır. Biz burada sahih hadislere ve İbn İshâk’ın rivayetine dayanacağız. Sağlam kaynaklarda olmayan olağanüstü haberleri almadık; bunu ders içinde de belirteceğiz."
  ]},
  {"baslik": "Âmine’nin gördüğü nur", "metin": [
    "Âmine, Efendimiz’e hamile kaldığında şöyle anlatırdı: Rüyasında ona “Sen bu ümmetin efendisine hamilesin. O dünyaya gelince ‘Onu her hasetçinin şerrinden Bir olan Allah’a sığındırırım’ de ve adını Muhammed koy” denilmişti. (İbn Hişâm, siyer rivayeti)",
    "Efendimiz de sahabesine kendini anlatırken şöyle buyurmuştur: “Ben babam İbrâhim’in duası, kardeşim Îsâ’nın müjdesiyim. Annem bana hamileyken kendisinden bir nur çıktığını ve o nurun Şam’daki Busrâ saraylarını aydınlattığını gördü.” (Ahmed b. Hanbel, Müsned)",
    "Âmine annemiz, kendisinden önce hiç böyle kolay ve hafif bir hamilelik görmediğini söylerdi. (İbn Hişâm, siyer rivayeti)",
    "Kur’ân, Îsâ aleyhisselâmın bu müjdesini bize şöyle haber verir:",
    "وَمُبَشِّرًا بِرَسُولٍ يَأْتِي مِنْ بَعْدِي اسْمُهُ أَحْمَدُ ((“…ve benden sonra gelecek, adı Ahmed olan bir peygamberi müjdeleyici olarak geldim.” Saff, 6))"
  ], "aciklama": [
    "Efendimiz’in kendisi hakkında söylediği bu söz çok güzel bir özettir: İbrâhim’in duası, Îsâ’nın müjdesi, annesinin rüyası. Birinci derste İbrâhim aleyhisselâmın Kâbe’yi yükseltirken yaptığı duayı okumuştuk: “Rabbimiz, onların içinden bir peygamber gönder.” İşte o dua burada kabul oluyor.",
    "Îsâ aleyhisselâmın müjdesinde Efendimiz “Ahmed” ismiyle anılır. Yani o daha doğmadan, ismiyle müjdelenmiş bir peygamberdir.",
    "Nurun Şam’daki Busrâ’yı aydınlatması da bir işarettir: Bu nur sadece Mekke’de kalmayacak, uzaklara ulaşacaktı. Nitekim yıllar sonra Şam topraklarında Müslümanların ilk fethettiği şehirlerden biri Busrâ olacaktı."
  ], "ornek": [
    "Bir anne, hamileliğinde çocuğu için ne kadar dua eder! Çoğumuzun annesi, biz doğmadan önce bizim için hayaller kurmuş, adımızı seçmiş, gece kalkıp dua etmiştir. Âmine annemiz de genç bir dul olarak, yalnız başına, karnındaki bebeği Allah’a emanet ediyordu.",
    "Bugün bir aile, doğacak bebeğin odasını hazırlar, kıyafetlerini alır. Âmine’nin ise ne bir eşi ne de bir zenginliği vardı. Ama Allah’ın ona verdiği müjde, bütün hazırlıklardan daha büyüktü."
  ]},
  {"baslik": "Pazartesi sabahı", "metin": [
    "İbn İshâk’ın bildirdiğine göre Efendimiz, Fil Yılı’nda, Rebîülevvel ayının on ikinci günü, bir Pazartesi dünyaya geldi. (İbn Hişâm, siyer rivayeti)",
    "Doğduğu günün Pazartesi olduğunu Efendimiz’in kendisi haber vermiştir. Ona Pazartesi orucunu sorduklarında şöyle buyurdu: “O gün doğduğum gündür; o gün bana peygamberlik verildi.” (Müslim)",
    "Medine’de yaşayan şair Hassân b. Sâbit şöyle anlatır: “Yedi sekiz yaşlarında bir çocuktum, duyduğum her şeyi anlıyordum. Bir sabah bir Yahudi’nin Yesrib’deki yüksek bir kalenin üstünden avazı çıktığı kadar bağırdığını duydum: ‘Ey Yahudiler topluluğu!’ Etrafına toplanıp ‘Ne oldu sana?’ dediler. ‘Bu gece Ahmed’in doğacağı yıldız doğdu’ dedi.” (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Doğum gününün Pazartesi olduğu kesindir; çünkü bunu Efendimiz kendisi söylemiştir. Ayın kaçı olduğu ise siyer âlimleri arasında farklıdır. En meşhuru İbn İshâk’ın söylediği on iki Rebîülevvel’dir; başka günler söyleyen âlimler de vardır. Bugün Mevlid Kandili’ni Rebîülevvel’in on ikinci gecesinde kutlamamız bu meşhur görüşe dayanır.",
    "Pazartesi orucu hadisinde güzel bir incelik var: Efendimiz doğduğu günü bir kutlamayla değil, bir oruçla, yani bir şükürle anıyordu. Doğum günü, Allah’a teşekkür etmek için bir fırsattır.",
    "Hassân’ın hikâyesi, Medine’deki Yahudi âlimlerinin bir peygamber beklediğini gösterir. Bu bekleyiş, ileride Medinelilerin İslâm’a çabuk ısınmasının sebeplerinden biri olacaktı.",
    "Not: Halk arasında doğum gecesi Kisrâ’nın sarayının sarsıldığı, Mecûsîlerin ateşinin söndüğü gibi haberler de anlatılır. Bunların senedi sağlam olmadığı için derse almadık."
  ], "ornek": [
    "Biz doğum günlerinde pasta keseriz, mum üfleriz. Efendimiz ise her hafta doğduğu günü oruç tutarak anardı. Bir doğum gününde iki rekât şükür namazı kılmak, bir sadaka vermek, bu sünnetin güzel bir yansıması olabilir.",
    "Bir mahallede herkes bir misafiri bekler; kapılara bakar, yolları gözetler. Medine’deki Yahudi âlimleri de kitaplarında okudukları bir peygamberi bekliyorlardı. Ama o geldiğinde çoğu, beklediklerinin o olduğunu kabul etmeyecekti."
  ]},
  {"baslik": "Dedenin kucağında", "metin": [
    "Âmine doğum yapınca Abdülmuttalib’e haber gönderdi: “Bir oğlun oldu, gel ona bak.” Abdülmuttalib gelip torununa baktı. Âmine, hamileyken gördüklerini ve ona söylenen ismi dedeye anlattı. (İbn Hişâm, siyer rivayeti)",
    "Rivayete göre Abdülmuttalib torununu kucağına alıp Kâbe’ye girdi. Orada ayakta durup Allah’a dua etti, kendisine verdiği bu nimete şükretti. Sonra çocuğu annesine geri getirdi. (İbn Hişâm, siyer rivayeti)",
    "Ona “Muhammed” adını verdiler. Efendimiz şöyle buyurmuştur: “Benim isimlerim vardır: Ben Muhammed’im, ben Ahmed’im; ben Mâhî’yim, Allah benimle küfrü siler; ben Hâşir’im, insanlar benim ardımdan haşrolunur; ben Âkıb’ım, benden sonra peygamber yoktur.” (Buhârî, Müslim)"
  ], "aciklama": [
    "Bir dedenin, oğlunun yetim kalan bebeğini kucağına alıp Kâbe’ye götürmesini düşünelim. Abdullah, Abdülmuttalib’in en sevdiği oğluydu; adak hikâyesinde yüz deve ile kurtardığı oğluydu. Şimdi o oğul yoktu; ama ondan bir yadigâr vardı.",
    "“Muhammed” ismi o dönemde Araplar arasında pek bilinen bir isim değildi. Anlamı “çok övülmüş, her yönüyle övgüye layık olan” demektir. “Ahmed” ise “Allah’ı en çok öven” demektir. Biri yeryüzünde, biri göklerde bilinen ismidir.",
    "Hadisteki diğer isimler de birer müjdedir: Mâhî, küfrü silen; Hâşir, insanların onun ardından toplanacağı; Âkıb, son gelen. Yani bu bebek, doğduğu gün son peygamber olarak isimlendirilmişti."
  ], "ornek": [
    "Hastanede bir bebek doğduğunda dede ilk kucağına aldığında genellikle gözleri dolar. Hele o bebek, kaybettiği bir evladın çocuğuysa… Abdülmuttalib’in o sabah Kâbe’de ettiği şükür duası, bütün dedelerin kalbindeki duadır.",
    "Çocuğumuza isim koyarken anlamına bakarız. “Muhammed” isminin anlamı “çok övülen”dir. Bugün dünyada en çok konulan isimlerden biri olması, o ismin anlamının nasıl gerçekleştiğini gösteriyor."
  ]},
  {"baslik": "İlk süt anne: Süveybe", "metin": [
    "Efendimiz’i annesinden sonra ilk emziren kadın, amcası Ebû Leheb’in câriyesi Süveybe’dir.",
    "Efendimiz’in hanımı Ümmü Habîbe validemiz bir gün ona, kız kardeşiyle evlenmesini teklif etti. Efendimiz bunun helal olmadığını söyledi. Ümmü Habîbe, “Duyduğumuza göre Ebû Seleme’nin kızıyla evlenecekmişsin” deyince Efendimiz şöyle buyurdu: “O benim himayemde büyüyen üvey kızım olmasaydı bile bana helal olmazdı. Çünkü o, benim süt kardeşimin kızıdır. Beni de Ebû Seleme’yi de Süveybe emzirdi.” (Buhârî, Müslim)"
  ], "aciklama": [
    "Süveybe’nin hikâyesi bize küçük bir iyiliğin ne kadar büyük olabileceğini gösterir. Bir câriye, birkaç gün bir bebeği emzirdi. Efendimiz onu ömür boyu unutmadı; siyer rivayetlerine göre Medine’ye hicretten sonra bile ona hediyeler gönderirdi.",
    "Hadis ayrıca süt kardeşliğin İslâm’da kan kardeşliği gibi bir bağ olduğunu da öğretir. Efendimiz’in süt kardeşleri vardı ve o, bu bağa çok önem verirdi. Amcası Hamza da onun süt kardeşiydi. Efendimiz, Hamza’nın kızı için “O benim süt kardeşimin kızıdır” buyurmuştur. (Buhârî, Müslim) Âlimler bu kardeşliğin de Süveybe vasıtasıyla olduğunu söyler.",
    "Ebû Leheb ileride Efendimiz’in en büyük düşmanlarından biri olacaktı. Ama bebek Muhammed’i ilk emziren kadın, onun evindendi. Kader ne ince dokunmuştu!"
  ], "ornek": [
    "Hepimizin hayatında, çocukken bize küçük bir iyilik yapmış biri vardır: bir komşu teyze, bir öğretmen, bir esnaf amca. Büyüyünce çoğumuz onları unuturuz. Efendimiz ise birkaç gün emziren bir kadını bile ömür boyu unutmadı.",
    "Bir anne düşünün, sütü yetmiyor ve komşusu “Ben de emzireyim” diyor. Bugün bile bazı köylerde bu güzel âdet sürer ve o iki aile birbirine akraba olur. İslâm bu bağı korumuştur."
  ]},
  {"baslik": "Bir ömür yanında: Ümmü Eymen", "metin": [
    "Efendimiz’in babası Abdullah’tan kalan bir câriye vardı: Habeşli Ümmü Eymen. Asıl adı Bereke’ydi. Efendimiz’i küçüklüğünde o büyüttü, ona dadılık yaptı. (Müslim)",
    "Efendimiz büyüyünce onu azat etti ve sevdiği sahabî Zeyd b. Hârise ile evlendirdi. Ümmü Eymen ömrü boyunca Efendimiz’in yanından ayrılmadı."
  ], "aciklama": [
    "Siyer âlimleri, Efendimiz’in hayatında anne şefkati gösteren beş kadından söz ederler: annesi Âmine, ilk süt annesi Süveybe, süt annesi Halîme, dadısı Ümmü Eymen ve ileride yanında büyüyeceği amcası Ebû Tâlib’in hanımı Fâtıma bint Esed. Allah, babasız doğan bu bebeği şefkatsiz bırakmadı.",
    "Ümmü Eymen’in hikâyesi ayrıca İslâm’ın ırk ve renk anlayışını da gösterir. Habeşli bir câriye, Efendimiz’in en çok değer verdiği insanlardan biri oldu. Efendimiz vefat ettikten sonra Hz. Ebû Bekir ve Hz. Ömer onu ziyarete gider, onunla birlikte ağlarlardı. (Müslim)",
    "Bir sonraki derste Efendimiz’i çöle, Benî Sa‘d yurduna götüren süt annesi Halîme’yi okuyacağız."
  ], "ornek": [
    "Bazı ailelerde çocukları büyüten bir yardımcı abla olur. Çocuklar büyüyünce onu “ikinci annemiz” diye anarlar, düğünlerinde en ön sırada otururlar. Ümmü Eymen de Efendimiz’in hayatında böyle bir yerdeydi; ama ondan da fazlası: Efendimiz onu sahabenin büyükleriyle bir tutardı.",
    "Bir babasız çocuğa annesi, dedesi, teyzesi, komşusu sahip çıkınca çocuk eksikliği daha az hisseder. Efendimiz’in etrafında da Allah böyle bir şefkat halkası kurdu."
  ]}
 ],
 "sorular": [
  "Efendimiz doğduğu günü her hafta oruçla anardı. Sen bu yıl Mevlid Kandili’ni ve kendi doğum gününü bir şükürle nasıl anabilirsin?",
  "“Muhammed” ismi “çok övülen” demektir. Bu ismi taşıyan ya da çocuğuna veren biri olarak bu anlamı hayatında nasıl yaşatabilirsin?",
  "Çocukluğunda sana iyilik etmiş, bugün unutmuş olabileceğin biri var mı? Süveybe’yi unutmayan Efendimiz gibi ona nasıl vefa gösterebilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyet: Saff, 6.',
  'Hadisler: “Ben babam İbrâhim’in duası, kardeşim Îsâ’nın müjdesiyim…”: Ahmed b. Hanbel, Müsned. Pazartesi orucu, “O gün doğduğum gündür”: Müslim, Sıyâm. “Benim isimlerim vardır: Muhammed, Ahmed…”: Buhârî, Menâkıb; Müslim, Fezâil. Süveybe ve süt kardeşlik; Hamza’nın kızı hakkındaki hadis: Buhârî, Nikâh; Müslim, Radâ‘. Ümmü Eymen’in dadılığı ve Hz. Ebû Bekir ile Hz. Ömer’in ziyareti: Müslim, Cihâd ve Fezâilü’s-Sahâbe.',
  'Âmine’nin rüyası, doğumun tarihi, Hassân’ın anlattığı Yahudi, Abdülmuttalib’in Kâbe’deki şükrü: İbn Hişâm, 1/157-160 (siyer rivayeti). Doğum gecesiyle ilgili senedi sağlam olmayan olağanüstü haberler (Kisrâ sarayı, söndüğü söylenen ateş vb.) derse alınmadı.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}

# ------------------------------------------------------------------
D6 = {
 "id": "siyer-6",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 6: Halîme ve Benî Sa‘d Yurdu",
 "ozet": "Kıtlık yılında Mekke’ye gelen Benî Sa‘dlı kadınlar, kimsenin istemediği yetim, Halîme’nin kucağına giren bereket, çölde geçen çocukluk ve göğsün yarılması (şakk-ı sadr).",
 "okunus": {
  "أَلَمْ نَشْرَحْ لَكَ صَدْرَكَ": "Elem neşrah leke sadrak."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste Efendimiz’in doğumunu, ismini ve ilk süt annesi Süveybe’yi okuduk. Bu derste onu çöle, Benî Sa‘d kabilesinin yurduna götüren süt annesi Halîme’yi tanıyacağız. Sohbette okuduğumuz kitapta da şu sıralar bu bölümdeyiz.",
    "Halîme’nin anlattığı hikâye, siyerin en sevilen hikâyelerinden biridir: Kıtlık, kimsenin istemediği bir yetim ve o yetimle birlikte gelen bereket. Sonra çölde geçen yıllar ve sahih hadislerde anlatılan göğsün yarılması hadisesi.",
    "Halîme’nin hikâyesi siyer rivayetidir; İbn İshâk onu Halîme’nin kendi ağzından nakleder. Göğsün yarılması ise ayrıca sahih bir hadisle, Müslim’de de gelmiştir."
  ]},
  {"baslik": "Neden çöl?", "metin": [
    "Mekke’nin ileri gelen aileleri, çocuklarını doğumdan kısa bir süre sonra çölde yaşayan kabilelerin süt annelerine verirlerdi. Çocuk birkaç yıl çölde büyür, sonra ailesine dönerdi. Abdülmuttalib de torunu için bir süt anne aradı. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Bu âdetin birkaç sebebi vardı. Birincisi sağlıktı: Mekke kalabalık, sıcak ve salgın hastalıklara açık bir şehirdi. Çölün temiz havası çocuğu güçlendirirdi.",
    "İkincisi dildi: Mekke bir ticaret şehriydi; her yerden insan gelir, dil karışırdı. Çöl kabileleri ise Arapçayı en saf, en fasih hâliyle konuşurdu. Söze çok değer veren bir toplumda, güzel konuşmak bir şeref meselesiydi.",
    "Üçüncüsü ise ruhun genişliğiydi: Dar bir şehirde değil, uçsuz bucaksız bir çölde büyüyen çocuk sabrı, sadeliği ve tabiatı öğrenirdi. Efendimiz’in ileride çölün insanını da şehrin insanını da çok iyi anlaması, bu çocukluğun bir meyvesidir."
  ], "ornek": [
    "Bugün de bazı aileler, çocukları yaz tatilini köyde, dedenin yanında geçirsin ister. Çocuk orada ağaca tırmanır, hayvan besler, temiz hava alır. Döndüğünde sanki biraz daha büyümüş, biraz daha güçlenmiştir. Mekkelilerin çöl âdeti de buna benzer, ama çok daha uzun ve derin bir terbiyeydi."
  ]},
  {"baslik": "Kimsenin istemediği yetim", "metin": [
    "Halîme şöyle anlatır: “Kıtlık yılıydı; elimizde hiçbir şey bırakmamıştı. Kocamla ve emzirdiğim küçük oğlumla birlikte, süt çocuğu arayan Benî Sa‘dlı kadınlarla beraber yola çıktım. Altımda boz renkli bir dişi eşek vardı. Yanımızda yaşlı bir deve vardı ki bir damla süt vermiyordu. Oğlumuz açlıktan ağladığı için bütün gece uyuyamıyorduk. Ne benim göğsümde onu doyuracak süt vardı, ne de devemizde. Ama yağmur ve kurtuluş umuyorduk.” (İbn Hişâm, siyer rivayeti)",
    "“Eşeğim o kadar zayıftı ki kafileyi yavaşlatıyordum. Sonunda Mekke’ye vardık. Aramızda Resûlullah’ın kendisine teklif edilmediği hiçbir kadın kalmadı; ama hepsi, ‘Yetim’ denince onu geri çevirdi. Çünkü biz iyiliği çocuğun babasından umardık. ‘Yetim mi? Annesi ve dedesi ne verebilir ki!’ derdik. Bu yüzden onu istemedik.”",
    "“Benimle gelen her kadın bir süt çocuğu buldu; bir ben kaldım. Dönmeye karar verdiğimizde kocama dedim ki: ‘Vallahi arkadaşlarımın arasından elim boş dönmek hoşuma gitmiyor. Gidip o yetimi alacağım.’ Kocam, ‘Hiç sakıncası yok, belki Allah onda bize bir bereket verir’ dedi. Gidip onu aldım. Onu almamın tek sebebi, başka bir çocuk bulamamış olmamdı.”"
  ], "aciklama": [
    "Hikâyenin bu kısmı çok insanî ve çok samimi. Halîme kendini olduğundan iyi göstermiyor: “Onu almamın tek sebebi başka çocuk bulamamamdı” diyor. Bu samimiyet, hikâyeye ayrı bir güzellik katıyor.",
    "Kadınlar neden yetimi istemiyordu? Çünkü süt anneliğin karşılığını, çocuğun babası verirdi. Babası olmayan bir çocuğun ailesinden pek bir şey beklenmezdi. Yani hesap tamamen dünyalıktı.",
    "Ama Allah’ın hesabı başkaydı: Herkesin “yük” diye geri çevirdiği bebek, dünyaya rahmet olarak gönderilmişti. Halîme’nin kocası Hâris’in sözü de çok güzel: “Belki Allah onda bize bir bereket verir.” Umutla yapılan bir iyilik, sonra göreceğimiz gibi, hayal edilemeyecek bir bereketle döndü."
  ], "ornek": [
    "Bir okulda bir öğrenci var; ailesi yok, kimse onunla ilgilenmiyor. Bir öğretmen “Ben bakayım” diyor. Yıllar sonra o öğrenci büyük bir insan oluyor ve ilk teşekkürünü o öğretmene ediyor. Halîme de herkesin geçtiği yerden geçmedi ve dünyanın en büyük kazancını elde etti.",
    "Bazen hayatımıza istemeden giren bir insan, bir iş, bir sorumluluk en büyük bereketimiz olur. “Başka seçeneğim yoktu” dediğimiz şey, Allah’ın bizim için seçtiği en güzel şey olabilir."
  ]},
  {"baslik": "Kucağa giren bereket", "metin": [
    "Halîme anlatmaya devam eder: “Onu alıp konakladığımız yere döndüm. Kucağıma koyunca göğüslerim süt doldu. O doyuncaya kadar emdi; kardeşi de doyuncaya kadar emdi. Sonra ikisi de uyudu. Daha önce oğlumuz yüzünden uyuyamıyorduk. Kocam yaşlı devemizin yanına gitti; bir de baktı ki memeleri süt dolu! Sağdı, o içti, ben içtim; doyduk. O gece en güzel gecemizi geçirdik. Sabah olunca kocam bana, ‘Vallahi ey Halîme, biliyor musun, çok mübarek bir can aldın’ dedi. Ben de ‘Vallahi öyle umuyorum’ dedim.” (İbn Hişâm, siyer rivayeti)",
    "“Sonra yola çıktık. Onu eşeğime bindirdim. Vallahi eşeğim bütün kafileyi geride bıraktı; hiçbir eşek ona yetişemiyordu. Arkadaşlarım, ‘Ey Ebû Züeyb’in kızı! Yavaş ol, bu senin gelirken bindiğin eşek değil mi?’ diyorlardı. ‘Evet, vallahi o’ diyordum. ‘Vallahi onun bir hâli var’ diyorlardı.”",
    "“Benî Sa‘d yurduna vardık. Allah’ın topraklarında oradan daha kurak bir yer bilmiyorum. Ama koyunlarım akşam tok ve sütlü dönerdi. Biz sağıp içerdik; başka hiç kimse koyunundan bir damla süt sağamazdı. Kabilemizdekiler çobanlarına, ‘Yazık size! Ebû Züeyb’in kızının çobanının otlattığı yerde otlatın’ derlerdi. Onların koyunları aç dönerdi; benimkiler tok ve sütlü. Böylece iki yılı dolup onu sütten kesene kadar Allah’ın bereketini ve hayrını görmeye devam ettik.”"
  ], "aciklama": [
    "Bu kısım, hikâyenin en sevilen yeridir: Bir bebek bir eve giriyor ve o evin her şeyi değişiyor. Kuruyan göğüs süt veriyor, kurumuş deve sağılıyor, zayıf eşek kafileyi geçiyor, aç koyunlar tok dönüyor.",
    "Halîme’nin arkadaşlarının şaşkınlığı da çok tatlı: “Bu senin gelirken bindiğin eşek değil mi?” Aynı eşek, aynı yol; ama sırtında artık başka bir yük var.",
    "Burada bir incelik daha var: Bereket bir anda gelmiyor; Halîme “Allah’ın bereketini ve hayrını görmeye devam ettik” diyor. Yani iki yıl boyunca her gün, her akşam koyunlar dönerken bu nimet tekrar tekrar yaşandı. Bu aile, rahmetin ne demek olduğunu her gün gözleriyle gördü.",
    "Kur’ân Efendimiz’i “âlemlere rahmet” olarak tanıtır. (Enbiyâ, 107) Bu rahmetin ilk tadına bakanlardan biri, çölde yaşayan fakir bir aile oldu."
  ], "ornek": [
    "Bir eve yeni bir bebek gelince bazen evin havası değişir. Küsler barışır, dedeler gençleşir, ev daha sık ziyaret edilir. Halîme’nin çadırına gelen bebek ise sadece bir havayı değil, bütün bir hayatı değiştirdi.",
    "Bir esnaf yetim bir çocuğu çırak olarak yanına alıyor. Sonra dükkânının işleri açılıyor. “Bu çocukla birlikte bereket geldi” diyor. Halk arasında yetime iyiliğin bereket getirdiği söylenir; Halîme’nin hikâyesi bu inancın en güzel örneğidir."
  ]},
  {"baslik": "Bir yıl daha", "metin": [
    "Halîme şöyle devam eder: “O, başka çocuklara benzemeyen bir hızla büyüyordu. İki yaşına gelmeden güçlü kuvvetli bir çocuk oldu. Onu annesine getirdik. Ama onda gördüğümüz bereket yüzünden yanımızda kalmasını herkesten çok istiyorduk. Annesiyle konuştum ve dedim ki: ‘Keşke oğlumu biraz daha güçlenene kadar yanımda bıraksan; Mekke’nin salgınından ona bir şey olmasından korkuyorum.’ Israr ettik; sonunda onu bizimle geri gönderdi.” (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Âmine annemizin kararını düşünelim: Kocasını kaybetmiş genç bir anne, iki yıldır uzakta olan oğluna yeni kavuşmuştu. Ama oğlunun sağlığı için, Mekke’deki salgından korunsun diye, onu tekrar çöle gönderdi. Bu, kendi özleminden önce evladının iyiliğini düşünen bir annenin fedakârlığıdır.",
    "Halîme’nin de ne kadar bağlandığı belli: Artık hiçbir karşılık beklemiyor, “Bırak, ben bakayım” diyor. İlk gün “başka çocuk bulamadığım için aldım” diyen kadın, şimdi onu bırakmamak için yalvarıyor."
  ], "ornek": [
    "Salgın yıllarında birçok ailenin yaşadığı bir şeydi: Yaşlı anne babayı korumak için onları ziyaret etmemek, torunları uzak tutmak. Özlem vardı, ama sevgi bazen uzak durmayı gerektiriyordu. Âmine annemizin kararı da böyle bir sevgiydi."
  ]},
  {"baslik": "Göğsün yarılması", "metin": [
    "Bu çölde geçen yıllarda çok önemli bir hadise yaşandı. Enes b. Mâlik şöyle anlatır:",
    "Resûlullah çocuklarla oynarken yanına Cebrâil geldi. Onu tutup yere yatırdı, göğsünü yardı ve kalbini çıkardı. Kalbinden kan pıhtısı gibi bir parça çıkarıp “Bu, şeytanın senden payıdır” dedi. Sonra kalbini altın bir leğen içinde Zemzem suyuyla yıkadı. Sonra onu bir araya getirip yerine koydu. Çocuklar koşarak annesine, yani süt annesine gidip “Muhammed öldürüldü!” dediler. Gelip onu benzi solmuş hâlde buldular. Enes şöyle der: “Ben o dikişin izini onun göğsünde görürdüm.” (Müslim)",
    "Allah Teâlâ, yıllar sonra indirdiği bir sûrede ona şöyle buyuracaktı:",
    "أَلَمْ نَشْرَحْ لَكَ صَدْرَكَ ((“Senin göğsünü açıp genişletmedik mi?” İnşirâh, 1))",
    "Halîme ise olayı şöyle anlatır: Süt kardeşi koşarak gelip “Kureyşli kardeşimi beyaz elbiseli iki adam tuttu, yatırdı, karnını yardılar!” dedi. Koşarak gittik; onu ayakta, benzi atmış buldum. Bağrıma bastım. “Ne oldu yavrum?” dedik. “Beyaz elbiseli iki adam geldi, beni yatırdılar, karnımı yardılar ve içinde ne olduğunu bilmediğim bir şey aradılar” dedi. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "Bu hadise “şakk-ı sadr”, yani göğsün yarılması diye bilinir. Müslim’deki sahih hadis, olayın gerçekten yaşandığını ve bir sahabinin onun izini Efendimiz’in göğsünde gördüğünü bildirir.",
    "“Bu, şeytanın senden payıdır” sözü çok önemlidir. Her insanın kalbinde şeytanın vesvese verebileceği bir yer vardır. Allah, peygamberlik verecek olduğu bu çocuğun kalbini daha küçükken bu paydan temizledi. Bu yüzden Efendimiz, bütün hayatı boyunca kötülüğe meyletmekten korundu.",
    "İnşirâh sûresinin bu âyetini âlimler daha çok manevî bir genişlik, yani kalbin hikmete, sabra ve vahye açılması olarak anlamışlardır. Göğsün yarılması hadisesi ise bunun gözle görülen bir işaretiydi.",
    "Bir de şuna dikkat edelim: Allah bu olayı herkesin gözü önünde, çocukların ve süt ailesinin şahitliğinde yaşattı. Sanki “Bu çocuğa dikkat edin” diyor, bakışları onun üzerine çeviriyordu."
  ], "ornek": [
    "Değerli bir mücevheri saklayacağımız kutuyu önce temizler, içini kadifeyle kaplarız. Allah da kendi kelâmını, vahyi indireceği kalbi önce böyle hazırladı.",
    "Bir çocuğun kalbi bembeyaz bir sayfa gibidir. Biz anne babalar, o sayfaya ne yazılacağına dikkat ederiz: hangi çizgi filmi izleyecek, kiminle arkadaş olacak… Efendimiz’in kalbi ise daha küçükken bizzat Allah’ın emriyle, Zemzem’le yıkanmıştı."
  ]},
  {"baslik": "Annesine dönüş", "metin": [
    "Halîme şöyle anlatır: Kocam bana, “Ey Halîme, korkarım bu çocuğa bir şey oldu. Bir şey belli olmadan onu ailesine götürelim” dedi. Onu alıp annesine getirdik. Annesi, “Ey süt anne, ne oldu da onu getirdin? Hâlbuki yanında kalması için çok istekliydin” dedi. “Allah oğlumu büyüttü, ben de vazifemi yaptım. Başına bir şey gelmesinden korktum; bu yüzden onu sana istediğin gibi teslim ediyorum” dedim. (İbn Hişâm, siyer rivayeti)",
    "Annesi, “Senin hâlin bu değil, bana doğrusunu söyle” dedi ve ben anlatana kadar beni bırakmadı. “Ona şeytanın bir şey yapmasından mı korktun?” dedi. “Evet” dedim. Şöyle dedi: “Asla! Vallahi şeytanın onun üzerinde hiçbir yolu yoktur. Benim oğlumun büyük bir şanı var. Ona hamileyken kendimden bir nurun çıktığını ve Şam’daki Busrâ saraylarını aydınlattığını gördüm. Ondan daha hafif, daha kolay bir hamilelik görmedim. Onu bırak ve güle güle git.” (İbn Hişâm, siyer rivayeti)",
    "Efendimiz çölde geçen yıllarında süt kardeşleriyle birlikte koyun da güttü. İleride şöyle buyuracaktı: “Allah’ın gönderdiği her peygamber koyun gütmüştür.” Sahabe, “Sen de mi?” deyince, “Evet, ben de Mekkelilerin koyunlarını birkaç kuruş karşılığında güderdim” buyurdu. (Buhârî)"
  ], "aciklama": [
    "Âmine annemizin cevabı ne güçlü bir iman: “Vallahi şeytanın onun üzerinde hiçbir yolu yoktur.” Oğlunun başına gelen tuhaf olayı duyunca korkmuyor; hamileliğinde gördüklerini hatırlıyor ve oğlunun Allah’ın koruması altında olduğunu biliyor.",
    "Böylece Efendimiz, dört beş yaşlarında, annesinin yanına Mekke’ye döndü. Çölde geçen bu yıllar ona güzel bir dil, sağlam bir beden, sabırlı bir kalp ve koyun gütmenin öğrettiği şefkat ve sorumluluk kazandırdı.",
    "Koyun gütmek hadisi çok anlamlıdır: Koyunlar dağılır, kaybolur, kurdun tehlikesine düşer. Onları gütmek sabır, dikkat ve merhamet ister. Allah, insanları gütecek peygamberlerini önce koyunlarla terbiye etmiştir.",
    "Halîme ve ailesi bu çocuğu hiç unutmadılar; o da onları unutmadı. Siyer rivayetlerine göre yıllar sonra süt kız kardeşi Şeymâ, Huneyn’den sonra esir düştüğünde Efendimiz onu tanıdı, ridasını yere serip onu üzerine oturttu ve ikram ederek kabilesine gönderdi. (İbn Hişâm, siyer rivayeti)",
    "Bir sonraki derste Efendimiz’in annesiyle Medine yolculuğunu ve Ebvâ’da yaşanan büyük ayrılığı okuyacağız."
  ], "ornek": [
    "Bir çocuğu bir yaz kampına gönderen aile, onu döndüğünde başka bir çocuk olarak bulur: Daha sorumlu, daha olgun. Efendimiz de çölden döndüğünde, Mekke’nin çocuklarından farklıydı.",
    "Bir çiftlikte büyüyen çocuk, hayvanlara bakmayı, onlara su vermeyi, hasta olanı fark etmeyi öğrenir. Bu, ileride insanlara karşı da dikkatli ve merhametli olmayı öğretir. Efendimiz’in ümmetine olan şefkatinin ilk dersleri, belki de Benî Sa‘d’ın otlaklarında verildi."
  ]}
 ],
 "sorular": [
  "Halîme “başka çocuk bulamadığım için aldım” dediği yetimle dünyanın en büyük bereketini kazandı. Senin hayatında istemeden kabul edip sonra bereketini gördüğün bir şey oldu mu?",
  "Âmine annemiz, kendi özlemine rağmen oğlunun iyiliği için onu tekrar çöle gönderdi. Bir anne baba olarak ya da evlat olarak, sevgi için fedakârlık yaptığın bir an var mı?",
  "“Bu, şeytanın senden payıdır.” Kendi kalbimizi temizlemek için bu hafta hangi küçük adımı atabiliriz?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Enbiyâ, 107; İnşirâh, 1.',
  'Hadisler: Göğsün yarılması (Enes b. Mâlik): Müslim, Îmân. “Allah’ın gönderdiği her peygamber koyun gütmüştür”: Buhârî, İcâre.',
  'Çöl âdeti, Halîme’nin anlattığı kıtlık ve bereket, ikinci kez çöle gidiş, Halîme’nin anlattığı şakk-ı sadr, Âmine ile konuşma: İbn Hişâm, 1/160-166 (siyer rivayeti). Şeymâ’nın Huneyn’den sonraki ağırlanması: İbn Hişâm (siyer rivayeti). “Ben sizin en fasihinizim, Benî Sa‘d’da büyüdüm” rivayeti, senedi sağlam olmadığı için hadis olarak alınmadı.'
 ],
 "kilit": {"kod": None, "not": KILIT_NOT}
}


D7 = {
 "id": "siyer-7",
 "grup": GRUP,
 "kitap": KITAP,
 "baslik": "Efendimiz’in Hayatı 7: Ebvâ’da Bir Kabir",
 "ozet": "Çölden annesinin kucağına dönen çocuk, dayılarının şehri Yesrib’e ilk yolculuk, Ebvâ’da Âmine annemizin vefatı, Ümmü Eymen’in vefası ve yıllar sonra o kabrin başında ağlayan Peygamber. Yetimliğin hikmeti.",
 "okunus": {
  "أَلَمْ يَجِدْكَ يَتِيمًا فَآوٰى": "Elem yecidke yetîmen fe-âvâ."
 },
 "bolumler": [
  {"baslik": "Bu derste ne var?", "giris": True, "aciklama": [
    "Geçen derste Efendimiz’i çölde, Halîme’nin yanında bıraktık. Bu derste o, annesinin kucağına dönüyor. Ama bu kavuşma uzun sürmeyecek.",
    "Âmine annemiz altı yaşındaki oğlunu alıp Yesrib’e, yani ileride Medine adını alacak şehre, dayılarının yanına götürüyor. Dönüş yolunda, Ebvâ denilen yerde hastalanıp vefat ediyor. Babasını hiç görmemiş çocuk, şimdi annesini de kaybediyor.",
    "Bu derste o yolculuğu, Ümmü Eymen’in vefasını, yıllar sonra Efendimiz’in annesinin kabrini ziyaretini ve yetimliğin hikmetini okuyacağız. Vefat haberi İbn Hişâm’da gelen bir siyer rivayetidir; kabir ziyareti ise sahih bir hadisle Müslim’de geçer."
  ]},
  {"baslik": "Annesinin kucağına dönüş", "metin": [
    "Efendimiz Benî Sa‘d yurdunda birkaç yıl kaldıktan sonra Halîme onu Mekke’ye, annesine geri getirdi. Resûlullah, annesi Âmine binti Vehb’in ve dedesi Abdülmuttalib’in yanında, Allah’ın koruması ve gözetimi altında büyüyordu. Allah, ona vereceği ikram için onu güzel bir şekilde yetiştiriyordu. (İbn Hişâm, siyer rivayeti)"
  ], "aciklama": [
    "İbn İshâk’ın cümlesi çok güzel: “Allah onu güzel bir bitki gibi büyütüyordu.” Bu ifade Kur’ân’da Hz. Meryem için de kullanılır: “Rabbi onu güzel bir şekilde kabul etti ve onu güzel bir bitki gibi büyüttü.” (Âl-i İmrân, 37)",
    "Bir yetim çocuğun ne kadar korunmasız olduğunu düşünelim. Ama İbn İshâk’ın dediği gibi, o yetim “Allah’ın koruması ve gözetimi altında” büyüyordu. Babası yoktu ama Rabbi vardı.",
    "Bu dönemde annesiyle geçirdiği yıllar çok kısa. Belki iki, belki üç yıl. Ama bir çocuk için annesinin kokusu, sesi, kucağı… Bunlar bir ömür boyu unutulmaz."
  ], "ornek": [
    "Bugün de yatılı okulda ya da uzakta büyüyen bir çocuk, tatilde evine döndüğü günleri hep hatırlar: annesinin onu kapıda nasıl karşıladığını, sofrada en sevdiği yemeği nasıl yaptığını. Efendimiz’in çölden dönüşü de böyle bir kavuşmaydı."
  ]},
  {"baslik": "Dayılarının şehri", "metin": [
    "Resûlullah altı yaşına geldiğinde annesi Âmine, onu Yesrib’e, dayıları Benî Adî b. Neccâr’a götürdü. Onları ziyaret ettirmek istiyordu. (İbn Hişâm, siyer rivayeti)",
    "İbn Hişâm şöyle açıklar: Abdülmuttalib’in annesi Selmâ binti Amr, Neccâroğulları’ndandı. İbn İshâk’ın bahsettiği dayılık işte budur. (İbn Hişâm)"
  ], "aciklama": [
    "Burada ilginç bir bağ var: Efendimiz’in dedesi Abdülmuttalib’in annesi Medineliydi, Neccâroğulları kabilesindendi. Siyer-2’de Hâşim’in Medine’de Neccâroğulları’ndan Selmâ ile evlendiğini ve oğulları Şeybe’nin, yani Abdülmuttalib’in, çocukluğunu orada geçirdiğini okumuştuk. Yani Efendimiz’in ailesinin Medine ile eski bir akrabalığı vardı.",
    "Bu küçük yolculuk, yıllar sonraki büyük bir yolculuğun habercisi gibidir. Elli yaşını geçmiş bir Peygamber olarak hicret ettiğinde, Allah onu yine bu şehre, bu dayıların yanına getirecekti.",
    "Enes b. Mâlik’in anlattığı sahih habere göre, Efendimiz hicret edip Medine’ye gelince Neccâroğulları’na haber gönderdi. Onlar kılıçlarını kuşanarak onu karşılamaya geldiler. Efendimiz sonunda Neccâroğulları’ndan Ebû Eyyûb el-Ensârî’nin evinin önünde konakladı. (Buhârî) Efendimiz onlar hakkında şöyle de buyurmuştur: “Ensârın evlerinin en hayırlısı Neccâroğulları’dır.” (Buhârî, Müslim)",
    "Bazı siyer kaynakları, Efendimiz’in hicretten sonra Medine’de, çocukken annesiyle kaldığı evi gösterip “Annem beni burada indirmişti; Adî b. Neccâr’ın havuzunda yüzmeyi öğrenmiştim” dediğini nakleder. (İbn Sa‘d, siyer rivayeti)"
  ], "ornek": [
    "Bir çocuğun yaz tatilinde anneannesinin köyüne gittiğini düşünün. Yıllar sonra büyüyüp hayatı zorlaşınca, kendisini yine o köyde, o akrabaların arasında bulur. Çocukken bir kere gördüğü kapı, yıllar sonra ona en güvenli sığınak olur. Medine, Efendimiz için böyle bir şehirdir."
  ]},
  {"baslik": "Ebvâ’da", "metin": [
    "Abdullah b. Ebî Bekir şöyle anlatır: Resûlullah’ın annesi Âmine, Resûlullah altı yaşındayken, Mekke ile Medine arasındaki Ebvâ’da vefat etti. Onu dayıları Benî Adî b. Neccâr’a ziyarete götürmüştü; onunla birlikte Mekke’ye dönerken vefat etti. (İbn Hişâm, siyer rivayeti)",
    "Siyer kaynaklarına göre bu yolculukta yanlarında Ümmü Eymen de vardı. Âmine’nin vefatından sonra küçük Muhammed’i Mekke’ye, dedesi Abdülmuttalib’e o geri getirdi. (İbn Sa‘d, siyer rivayeti)"
  ], "aciklama": [
    "Bu satırlar çok kısa; ama arkasında bir çocuğun yaşadığı en büyük acılardan biri var. Altı yaşında bir çocuk, ıssız bir yolda, annesini toprağa veriyor. Babasını hiç görmemişti; annesinin kabri ise şimdi burada, yolun ortasında kalıyor.",
    "Ümmü Eymen’i Siyer-5’te tanımıştık: Babasından kalan Habeşli bir câriye. Şimdi bu çocuğun anneliğini o üstleniyor. Efendimiz onu ömür boyu bir anne gibi saydı. Enes b. Mâlik şöyle anlatır: Efendimiz vefat ettikten sonra Hz. Ebû Bekir Hz. Ömer’e, “Haydi, Resûlullah’ın ziyaret ettiği gibi Ümmü Eymen’i ziyaret edelim” dedi. Yanına varınca Ümmü Eymen ağladı. (Müslim)",
    "Ümmü Eymen’in o gün ağlamasının sebebi de çok güzel: “Ben Resûlullah için Allah katındakinin daha hayırlı olduğunu bilmediğim için ağlamıyorum; vahyin gökten kesildiği için ağlıyorum” dedi ve Ebû Bekir ile Ömer de onunla birlikte ağladılar. (Müslim)"
  ], "ornek": [
    "Bir çocuğun hastane koridorunda, annesinin artık uyanmayacağını öğrendiği anı düşünün. Yanında bir teyze, bir abla, bir komşu var ve o çocuğun elini bırakmıyor. Ümmü Eymen o gün Ebvâ’da o eli tutan kişiydi.",
    "Hayatımızda bir zor anda elimizi tutan insanları hatırlayalım: bir öğretmen, bir komşu, bir akraba. Efendimiz Ümmü Eymen’e ömür boyu vefa gösterdi. Biz de bize iyilik edenlere vefa göstermeyi ondan öğreniyoruz."
  ]},
  {"baslik": "Yıllar sonra, o kabrin başında", "metin": [
    "Ebû Hureyre şöyle anlatır: Peygamber Efendimiz annesinin kabrini ziyaret etti. Ağladı ve etrafındakileri de ağlattı. Sonra şöyle buyurdu: “Rabbimden ona istiğfar etmek için izin istedim, bana izin verilmedi. Kabrini ziyaret etmek için izin istedim, bana izin verildi. Kabirleri ziyaret edin; çünkü kabirler ölümü hatırlatır.” (Müslim)"
  ], "aciklama": [
    "Siyer kaynakları bu ziyaretin, Efendimiz’in Mekke’ye doğru yaptığı bir yolculukta Ebvâ’dan geçerken olduğunu nakleder. Düşünelim: Altı yaşında bıraktığı annesinin kabrine, belki elli yıl sonra, bir peygamber olarak, yanında binlerce sahabesiyle geliyor. Ve bir çocuk gibi ağlıyor.",
    "Bu hadis, bir anneye duyulan sevginin ve özlemin peygamberlik makamıyla bile azalmadığını gösteriyor. Efendimiz’in gözyaşları, annesini hiç unutmadığının en güzel şahididir.",
    "Hadiste geçen istiğfar meselesi, âlimlerin üzerinde çok durduğu ince bir konudur. Ehl-i sünnet âlimlerinin büyük çoğunluğu, Efendimiz’in anne babasının kendilerine bir peygamber tebliği ulaşmamış olan “fetret ehli”nden olduğunu söyler. Allah Teâlâ şöyle buyurur: “Biz bir peygamber göndermedikçe azap edici değiliz.” (İsrâ, 15) Bu yüzden onlar hakkında edebe uygun olan, hüsnüzan etmek ve dilimizi tutmaktır.",
    "Hadisin sonu ise hepimiz için bir emirdir: “Kabirleri ziyaret edin; çünkü ölümü hatırlatır.” Efendimiz kendi acısını bile bize bir ders yaptı: Kabir ziyareti, ölenle bağımızı sürdürür, bize de kendi sonumuzu hatırlatır."
  ], "ornek": [
    "Yıllar önce annesini kaybetmiş, şimdi kendisi dede olmuş birinin, bayram sabahı annesinin kabrine gidip orada çocuk gibi ağladığını görmüşüzdür. Yaş ilerler, makam yükselir; ama annenin kabri başında herkes yine bir çocuktur.",
    "Bir cuma sonrası, ailece bir kabristana gidip bir Fâtiha okumak… Efendimiz’in tavsiyesidir. Hem gidenlere bir hediye, hem de bize ölümü hatırlatan bir ders."
  ]},
  {"baslik": "Yetimliğin hikmeti", "metin": [
    "Allah Teâlâ, Duhâ sûresinde Peygamberine şöyle seslenir:",
    "أَلَمْ يَجِدْكَ يَتِيمًا فَآوٰى ((“O seni yetim bulup barındırmadı mı?” Duhâ, 6))",
    "“Seni yolunu bilmez bulup doğru yola iletmedi mi? Seni fakir bulup zengin etmedi mi? O hâlde sakın yetimi ezme! İsteyeni de azarlama! Rabbinin nimetini de anlat.” (Duhâ, 7-11)"
  ], "aciklama": [
    "Allah Teâlâ, sevgili Peygamberine yetimliğini hatırlatıyor; ama bir kınama olarak değil, bir teselli olarak: Seni yetim buldum ve barındırdım. Annen ve baban yoktu; ama Ben vardım.",
    "Âlimler, Efendimiz’in yetim büyümesinin hikmetlerinden birini şöyle anlatırlar: O, babasından, annesinden ya da bir hocadan değil, doğrudan Rabbinden terbiye alsın. Hiç kimse “Onu babası yetiştirdi, ona annesi öğretti” demesin.",
    "Bir hikmeti de şudur: Yetimin acısını bilen bir peygamber, yetimlere en merhametli olan peygamber olur. Duhâ sûresinin hemen devamında “Sakın yetimi ezme!” emri gelir. Efendimiz de şöyle buyurmuştur: “Ben ve yetime bakan kimse cennette şöyleyiz” ve işaret parmağıyla orta parmağını birleştirip aralarını biraz açtı. (Buhârî)",
    "Bu acı yolculuğun sonunda küçük Muhammed, dedesi Abdülmuttalib’in himayesine girdi. Gelecek derste dedesinin yanındaki günlerini ve ardından amcası Ebû Tâlib’in evine geçişini okuyacağız inşallah."
  ], "ornek": [
    "Bir yetimhaneye ya da bir yetimler derneğine, bir bayram günü hediyelerle gittiğimizi düşünelim. Bir çocuğun başını okşamak, Efendimiz’in “cennette parmaklar gibi yan yana” dediği o yakınlığın kapısıdır.",
    "Yetim olmayan bir çocuk da bazen kendini yalnız hisseder: Babası çok çalışır, annesi yorgundur. Duhâ sûresinin teselli edici sesi her yalnız kalbe aynı şeyi söyler: “O seni bulup barındırmadı mı?”"
  ]}
 ],
 "sorular": [
  "Efendimiz altı yaşında annesini kaybetti. Bu, onun yetimlere ve kimsesizlere karşı merhametini nasıl etkilemiş olabilir?",
  "Ümmü Eymen gibi, senin hayatında zor bir anda elini tutan biri oldu mu? Ona vefanı nasıl gösterebilirsin?",
  "En son ne zaman bir kabir ziyareti yaptın? “Kabirler ölümü hatırlatır” hadisini bu hafta nasıl yaşayabilirsin?"
 ],
 "kaynaklar": KAYNAK_ORTAK + [
  'Âyetler: Âl-i İmrân, 37; İsrâ, 15; Duhâ, 6-11.',
  'Hadisler: Annesinin kabrini ziyaret ve “Kabirleri ziyaret edin”: Müslim, Cenâiz. Neccâroğulları’nın Efendimiz’i karşılaması ve Ebû Eyyûb’un evi: Buhârî, Salât ve Menâkıbü’l-Ensâr. “Ensârın evlerinin en hayırlısı Neccâroğulları’dır”: Buhârî, Menâkıbü’l-Ensâr; Müslim, Fezâilü’s-Sahâbe. Ebû Bekir ve Ömer’in Ümmü Eymen’i ziyareti: Müslim, Fezâilü’s-Sahâbe. “Ben ve yetime bakan cennette şöyleyiz”: Buhârî, Talâk ve Edeb.',
  'Efendimiz’in annesine dönüşü, Yesrib yolculuğu ve Ebvâ’da vefat, Selmâ binti Amr’ın akrabalığı: İbn Hişâm, 1/167-168 (siyer rivayeti). Ümmü Eymen’in yolculukta bulunması ve Medine’deki ev/havuz hatırası: İbn Sa‘d, et-Tabakât (siyer rivayeti). İbn İshâk’ın “insanların anlattığına göre” diye naklettiği, Halîme’nin Efendimiz’i Mekke’de kaybetmesi hikâyesi ve Habeşli Hristiyanlar rivayeti, senetleri zayıf olduğu için derse alınmadı.'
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
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from siyer_veri_8_12 import D8, D9, D10, D11, D12
from siyer_veri_13 import D13
for d in (D8, D9, D10, D11, D12, D13):
    d.update({"grup": GRUP, "kitap": KITAP, "kilit": {"kod": None, "not": KILIT_NOT}})
    d["kaynaklar"] = KAYNAK_ORTAK + d.pop("kaynaklar_ek")

for d in (D1, D2, D3, D4, D5, D6, D7, D8, D9, D10, D11, D12, D13):
    if SECILI and d['id'] not in SECILI:
        continue
    d['kilit']['kod'] = ozet(d['id'])
    js = ACIKLAMA_UST.format(baslik=d['baslik']) + 'RISALE.dersEkle(' + json.dumps(d, ensure_ascii=False, indent=1) + ');\n'
    open(f"{REPO}/dersler/{d['id']}.js", 'w').write(js)
    say = sum(len(x) for b in d['bolumler'] for k in ('metin', 'aciklama', 'ornek') for x in b.get(k, []))
    print(d['id'], 'toplam', say)
