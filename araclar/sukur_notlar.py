# Şükür Risalesi'ne "Mecit kardeşin notu" kutuları: her bölüme hoca ağzından sohbet katkısı.
# Risale metnine, açıklamaya ve örneklere dokunmaz; sadece her bölüme  mecitNotu: [...]  ekler.
# Notlar sesli okunmaz, takipte yer almaz. Yeniden çalıştırınca eskileri silip yenisini yazar.
# Kullanım: python3 araclar/sukur_notlar.py
import json, os, re
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DOSYA = REPO + '/dersler/yirmi-sekizinci-mektup-5.js'

N = {
'Başlık': [
 "Kardeşlerim, Üstad bu risaleye bir âyetle başlıyor: “Hiçbir şey yoktur ki O’nu hamd ile tesbih etmesin.” Dikkat edin, âyet sadece “tesbih eder” deyip bırakmıyor, “hamd ile” diyor. Yani kâinattaki her şey hem “Allah’ım, Sen her kusurdan uzaksın” diyor, hem de “Hamd Sana” diyor. Şükür Risalesi’nin bütün dersi bu âyetin içinde saklı: Her şey hamd ediyor; acaba bir tek biz mi susuyoruz?",
 "Şükür kelimesine bir bakalım. Arapçada az yemle çabuk semiren hayvana “şekûr” denir. Az verilene karşı çok karşılık vermek demektir. Allah’ın isimlerinden biri de eş-Şekûr’dur: Kulun küçük amelini büyük mükâfatla karşılayan. Biz şükrettiğimizde, aslında bu ismin küçük bir gölgesini taşımış oluyoruz.",
 "Sohbete başlarken arkadaşlara şunu sorabiliriz: “Bugün kaç defa Elhamdülillah dedik? Kaçını gerçekten hissederek dedik?” Herkes içinden cevap versin, sonra risaleye geçelim."
],
'En mühim iş: şükür': [
 "Kardeşlerim, bir öğretmen bir soruyu derste bir kere sorarsa pek önemsemeyiz. Ama aynı soruyu her derste tekrar ediyorsa, bilin ki sınavda o soru çıkacak. Kur’an şükrü işte böyle tekrar ediyor. Rahmân Sûresi’nde her nimet sayıldıktan sonra aynı soru geliyor: Kur’an’ı öğretmesi, insana konuşmayı öğretmesi, güneş, ay, yıldızlar, denizler, inciler, mercanlar… Ve her birinin arkasından: “Rabbinizin hangi nimetlerini yalanlayabilirsiniz?”",
 "Üstad’ın burada “tekzip”, yani yalanlama kelimesini seçmesi çok manidar. Neden “unutmak” değil de “yalanlamak”? Çünkü her nimet bir mesajdır: “Seni düşünüyorum, seni seviyorum” der. Şükretmeyen insan, bu mesajı okumamış, hatta “böyle bir mesaj yok” demiş olur. Hediye paketini açıp içindeki kartı okumadan çöpe atmak gibi.",
 "Peygamber Efendimiz geceleri ayakları şişinceye kadar namaz kılardı. Hz. Âişe validemiz, “Ya Resûlallah, Allah senin geçmiş ve gelecek bütün günahlarını bağışlamışken neden bu kadar yoruyorsun kendini?” diye sorunca şöyle buyurdu: “Şükreden bir kul olmayayım mı?” (Kaynak: Buhârî, Teheccüd; Müslim, Sıfatü’l-Kıyâme) Bakın, Efendimiz ibadeti bir borç ödemek gibi değil, bir teşekkür gibi görüyordu.",
 "Kur’an, Hz. Nûh’u da şöyle anar: “O çok şükreden bir kuldu.” (İsrâ 3) Peygamberlerin övüldüğü sıfatlardan biri şükürdür."
],
'İki kitap aynı şeyi söylüyor': [
 "Âlimlerimiz Allah’ın iki kitabından bahseder: Biri indirdiği Kur’an, diğeri yarattığı kâinat. Birini okuyup ötekini okumayan eksik kalır. Kur’an’ın cümlelerine “âyet” denir; kâinattaki eserlere de Kur’an “âyet” der: “Göklerin ve yerin yaratılışında, gece ile gündüzün birbiri ardınca gelişinde akıl sahipleri için âyetler vardır.” (Âl-i İmrân 190) Yani bir yaprak da bir âyettir, bir damla da.",
 "Üstad burada “şecere-i hilkat”, yaratılış ağacı diyor. Bir ağacın kökü, gövdesi, dalları, yaprakları hep meyve için çalışır; bahçıvan da meyveye bakar. Kâinat ağacının meyvesi insandır, insanın meyvesi de şükürdür. Düşünün kardeşlerim: Bir mümin samimiyetle “Elhamdülillah” dediğinde, bütün kâinat ağacının emeğinden çıkan meyveyi toplamış oluyor. Bu küçük bir şey değil.",
 "Arkadaşlara şöyle sorabiliriz: Bir fabrika düşünün; bütün bantlar çalışıyor, elektrik yanıyor, işçiler koşturuyor, ama sonunda hiçbir ürün çıkmıyor. O fabrikaya ne dersiniz? Şükürsüz bir hayat da böyle: Bütün kâinat o insana çalışıyor, ama sonunda ürün yok."
],
'Dairenin merkezinde hayat': [
 "Kardeşlerim, insanlık bugün milyarlarca lira harcayıp Mars’a araçlar gönderiyor. Yüz milyonlarca kilometre yol, binlerce mühendis, yıllarca emek… Ne arıyorlar? Bir damla su, bir hayat izi. Bütün bu emek, “Acaba orada hayat var mı?” sorusu için. Demek ki insan da biliyor: Kâinatta en kıymetli şey hayattır.",
 "Oysa bizim dünyamızda hayat her köşeden fışkırıyor. Bir avuç toprağın içinde milyonlarca canlı yaşıyor. Bir damla göl suyunda gözle görülmeyen bir şehir var. Mars’ta bir damla hayat bulunsa bütün dünya haberini yapar; burada her bahar milyarlarca hayat diriliyor, biz fark etmiyoruz bile.",
 "Ve ince bir nokta: Üstad “intihap ediyor”, yani seçiyor diyor. Seçilmek bir şereftir, ama yanında bir sorumluluk da getirir. Bir takıma seçilen oyuncu, onu seçen hocaya mahcup olmamak için çalışır. Hayat verilmiş olmak, o hayatı Veren’e teşekkürle yaşamayı gerektirir."
],
'Canlıların ortasında insan': [
 "Kur’an şöyle buyurur: “Görmediniz mi, Allah göklerde ve yerde ne varsa hepsini sizin hizmetinize verdi; açık ve gizli nimetlerini üzerinize bolca serdi.” (Lokmân 20) Üstad’ın “musahhar” dediği bu. İneğin sütü, arının balı, koyunun yünü, ipek böceğinin ipeği… Hepsi bizim için ücretsiz çalışan işçiler gibi.",
 "Fakat dikkat edelim: “Hâkim kılınmak” bize zorbalık izni vermez. Efendimiz, bir kediyi hapsedip aç bırakan bir kadının bu yüzden azaba uğradığını haber vermiştir. (Kaynak: Buhârî, Bed’ü’l-Halk; Müslim, Selâm) Susuzluktan dili dışarı sarkmış bir köpeğe su veren bir adamın da bu yüzden bağışlandığını haber vermiştir. (Kaynak: Buhârî, Müsâkât; Müslim, Selâm) Demek hâkimiyet bir emanettir. Hayvanlara iyi davranmak da şükrün bir parçasıdır.",
 "Sohbette şunu yapabiliriz: “Bu sabahki kahvaltı sofranıza kaç canlı hizmet etti?” diye soralım. Peynir için inek, yumurta için tavuk, bal için binlerce arı, zeytin için ağaç, ekmek için buğday… Saydıkça insan şaşırıyor."
],
'İnsanın ortasında rızık': [
 "Kardeşlerim, rızık deyince sadece ekmek aklımıza gelmesin. Risale-i Nur’da rızkın maddi ve manevi çeşitleri anlatılır: Göze rızık güzellikler, kulağa rızık güzel sesler, akla rızık ilim, kalbe rızık imandır. Ama Üstad burada özellikle dildeki tat alma cihazına dikkat çekiyor.",
 "Dilimizde binlerce tat tomurcuğu var. Her biri küçük bir laboratuvar gibi: tatlıyı, tuzluyu, ekşiyi, acıyı ayırıyor. Üstad bunlara “mîzancıklar”, yani küçük teraziler diyor. Bir terazi düşünün ki ağzınıza aldığınız lokmanın şekerini, tuzunu, baharatını bir anda ölçüp size rapor veriyor. Hem de her yiyecek için ayrı ayrı.",
 "Burada güzel bir nükte var: Allah bizi sadece doyurmak isteseydi, her şeyi aynı tatta, aynı renkte bir hap gibi yaratabilirdi. Ama hurmayı ayrı, elmayı ayrı, karpuzu ayrı tatta yaratmış. Bu, bir annenin çocuğuna sadece karnı doysun diye değil, sevinsin diye yemek pişirmesine benzer. Her farklı tat, ayrı bir “seni sevindirmek istedim” demektir."
],
'Rızık şükürle ayakta': [
 "Üstad çok güzel bir şey söylüyor: İştah bile bir şükürdür. Hastalandığınızda iştahınız kaçar; en sevdiğiniz yemek önünüze gelse bakmak istemezsiniz. İşte o zaman iştahın ne büyük nimet olduğunu anlarız. Hastanede yatan birine sorun: Bir tabak çorbayı iştahla içebilmek onun için ne demektir?",
 "“Hâlen ve kàlen”, yani hâl diliyle ve söz diliyle. Bir baba küçük çocuğuna bir oyuncak getiriyor. Çocuk henüz “teşekkür ederim” demeyi bilmiyor; ama gözlerinin parlaması, koşup babasına sarılması en güzel teşekkürdür. Hayvanların nimetten lezzet alması da böyle bir hâl şükrüdür.",
 "Şükürden şirke kayma nasıl olur? İnsan bazen “Bu ekmeği ben kazandım, alnımın teriyle” der. Çalışmak elbette lazım. Ama tohumu yaratan, yağmuru yağdıran, toprağı bereketlendiren, bize çalışacak sağlığı veren kim? Kârûn’un hatası buydu: “Bu servet bana ancak bendeki bilgi sayesinde verildi” dedi. (Kasas 78) Nimeti kendine mal etmek, şükrün yönünü değiştirmektir."
],
'Şükrün davetçileri': [
 "Bir düğün davetiyesi düşünün: Güzel bir zarf, özenli bir yazı, belki hoş bir koku… Davetiyenin süsü, “Gel, seni bekliyoruz” demek içindir. Üstad nimetlerdeki güzelliğe “şükrün davetçileri” diyor. Bir çileğin kırmızısı, bir portakalın kokusu birer davetiyedir: “Gel, beni gönderene bak.”",
 "Efendimiz buyurur: “Allah güzeldir, güzeli sever.” (Kaynak: Müslim, Îmân) Nimetlerdeki güzellik, O’nun güzelliğinin yansımalarıdır. Biz o güzelliği fark edip “Mâşâallah, ne güzel yaratmış” dediğimizde davete icabet etmiş oluruz.",
 "Sohbette küçük bir deneme yapılabilir: Bir meyve getirip arkadaşlara bir dakika sadece bakmalarını, koklamalarını, sonra yemelerini söyleyelim. Sonra soralım: “Bunu yerken hiç bu kadar dikkat etmiş miydiniz?” Şükür biraz da dikkat etmektir."
],
'Geçici lezzet, kalıcı lezzet': [
 "Bir misal: Çok sevdiğiniz biri size bir kutu çikolata gönderiyor, içinde de el yazısıyla bir not: “Seni düşündüm.” Çikolatalar birkaç günde biter. Ama o not? Yıllarca saklarsınız. Çünkü asıl kıymetli olan çikolata değil, sizi düşünmüş olmasıdır. Üstad’ın “iltifat-ı Rahmânî” dediği işte bu: Lokma biter, ama Rahmân’ın bizi düşünmüş olması bitmez.",
 "Efendimiz buyurur: “Allah, kulunun bir lokma yiyip ona hamd etmesinden, bir yudum içip ona hamd etmesinden razı olur.” (Kaynak: Müslim, Zikir) Düşünün kardeşlerim: Bir lokma ve bir “Elhamdülillah” ile Allah’ın rızası kazanılıyor. Üstad’ın “bu dünyada Cennet zevkinden bir tat” dediği budur."
],
'Dil: müfettiş mi, kapıcı mı?': [
 "Bu bölüm risalenin en sevilen yerlerinden. Üstad Altıncı Söz’e atıf yapıyor. Orada, Allah’ın bize verdiği her şeyin bir emanet olduğu ve bu emanetleri O’nun hesabına kullanmanın büyük bir kâr olduğu anlatılır. Dil de bu emanetlerden biridir.",
 "Bir misal: Büyük bir otel, mutfağındaki yemekleri denetlemesi için bir müfettiş tutar. Müfettiş her yemeği tadar, not alır, “Çok güzel yapılmış” der. Saygın bir makamdır. Şimdi aynı adam, kimin pişirdiğini hiç sormadan, sadece tadına bakmak için bir lokanta kapısında bekleyen biri olsa… Aynı dil, aynı tat; ama niyet değişince makam yerle bir olur.",
 "Pratik bir tavsiye: Yemeğe “Bismillah” ile başlamak, sonunda “Elhamdülillah” demek, dilimizi kapıcılıktan müfettişliğe terfi ettirir. Efendimiz küçük bir çocuğa şöyle öğretmiştir: “Evladım, Allah’ın adını an, sağ elinle ye, önünden ye.” (Kaynak: Buhârî, Et’ime; Müslim, Eşribe)"
],
'Şükrün ölçüsü': [
 "Kardeşlerim, bu iki cümle bir terazidir; herkes kendini bu teraziye koyabilir. Şükür dilde “Elhamdülillah” demekle başlar, ama asıl ölçüsü hayatta görünür.",
 "Kanaat hakkında Efendimiz buyurur: “Zenginlik mal çokluğu değildir; asıl zenginlik gönül zenginliğidir.” (Kaynak: Buhârî, Rikak; Müslim, Zekât) Ve: “Müslüman olan, kendisine yetecek kadar rızık verilen ve Allah’ın, verdiğine kanaat ettirdiği kimse kurtuluşa ermiştir.” (Kaynak: Müslim, Zekât)",
 "İsraf: Yarısı yenip çöpe atılan ekmek, boşuna akan musluk… Kur’an, “Yiyin, için, fakat israf etmeyin” buyurur. (A’râf 31) “Haram-helâl demeden yemek” ise şükrün en büyük düşmanıdır. Haramla gelen lokmaya “Elhamdülillah” demek, çalınmış bir hediye için teşekkür etmeye benzer.",
 "Bir de Efendimiz’in şu tavsiyesi var: “Kendinizden aşağıda olana bakın, sizden yukarıda olana bakmayın. Bu, Allah’ın size verdiği nimeti küçümsememeniz için daha uygundur.” (Kaynak: Müslim, Zühd) Sosyal medyada hep başkalarının en güzel anlarını görüp kendi hayatımızı küçümsediğimiz bir zamanda bu hadis ne kadar yerinde!"
],
'Karınca ve arı': [
 "Burada bir incelik var: Üstad karıncaya “mübarek” diyor, onu kötülemiyor. Karınca Kur’an’da bir sûreye adını vermiş, Hz. Süleyman’ın ordusunu görüp arkadaşlarını uyaran bir canlıdır. (Neml 18) Üstad sadece hırs yönünü ders olarak alıyor ve “güyâ”, yani “sanki” diyor. Bu bir ibret bakışıdır.",
 "Arıya gelince, Kur’an’da onun da adını taşıyan bir sûre var: Nahl. Allah ona vahyetti, yani ilham etti; karnından da “insanlar için şifa olan” bal çıkar. (Nahl 68-69) Arı çiçekten çiçeğe konar, hiçbir çiçeği kırmaz, azıcık alır; karşılığında insanlara bal ikram eder.",
 "Hırs hakkında Efendimiz buyurur: “Âdemoğlunun iki vadi dolusu malı olsa, üçüncüsünü ister. Onun gözünü ancak toprak doyurur.” (Kaynak: Buhârî, Rikak; Müslim, Zekât)",
 "Arkadaşlara soralım: Bizim hayatımızda karınca tarafımız nerede, arı tarafımız nerede? Dolapta giymediğimiz elbiseler, hiç kullanmadığımız eşyalar… Bir de az olanla yetinip başkasına ikram ettiğimiz anlar. Hangisi daha çok?"
],
'Rahmân, Rezzâk ve namaz': [
 "Besmeledeki Rahmân ismini her gün kaç defa okuyoruz! Üstad diyor ki bu ismin en açık yüzü Rezzâk’tır. Yani “Bismillâhirrahmânirrahîm” deyip sofraya oturduğumuzda, aslında “Bu rızkı bana Rahmân gönderdi” demiş oluyoruz.",
 "Namaz şükrün fihristidir. Bir kitabın fihristine baktığınızda bütün konuları bir sayfada görürsünüz. Namazda da şükrün bütün çeşitleri var: Kıyam, rükû ve secde bedenin şükrü; Fâtiha’daki “Elhamdülillâhi Rabbi’l-âlemîn” dilin şükrü; huşû kalbin şükrü. Sadece farzlarda günde on yedi defa “Elhamdülillah” diyoruz.",
 "Efendimiz, Muâz’ın elini tutup “Ey Muâz, vallahi ben seni seviyorum” dedi ve şunu tavsiye etti: “Her namazın arkasından şu duayı bırakma: Allah’ım, Seni zikretmek, Sana şükretmek ve Sana güzelce ibadet etmek için bana yardım et.” (Kaynak: Ebû Dâvûd, Vitir; Nesâî, Sehv) Şükür bile O’nun yardımıyla olur."
],
'Bir “Elhamdülillah”ta iman': [
 "Bir elmaya bakın kardeşlerim. O elmanın oluşması için güneşin ısısı, yağmurun suyu, toprağın mineralleri, arıların tozlaştırması, ağacın aylarca emeği lazım. Elmayı yaratan, güneşi de yağmuru da arıyı da elinde tutan olmalı. “Elhamdülillah” dediğimizde bütün bu sebepleri bir elin aletleri olarak görüyoruz. Tevhid budur.",
 "Bir incelik: Kur’an’ın ilk sûresi Fâtiha “Elhamdülillah” ile başlar. Cennet ehlinin son sözü de hamddir: “Dualarının sonu da: Hamd, âlemlerin Rabbi Allah’adır.” (Yûnus 10) Bu risale de aynı âyetle bitiyor. Hamd hem başlangıç hem sondur.",
 "Sebeplere teşekkür etmek de güzeldir; Efendimiz buyurur: “İnsanlara teşekkür etmeyen Allah’a şükretmez.” (Kaynak: Ebû Dâvûd, Edeb; Tirmizî, Birr) Garsona yemeği getirdiği için teşekkür ederiz, ama aşçıyı unutmayız. Asıl hamd ise nimetin gerçek sahibinedir."
],
'Elmas mı, kömür mü?': [
 "Elmas ile kömür aynı maddedendir; ikisi de karbondur. Fark, atomların dizilişindedir. Biri dünyanın en kıymetli taşı, öbürü sobada yanan bir yakıt. Üstad’ın benzetmesi ne kadar yerinde! Aynı nimet; şükürle dizilince elmas, şükürsüz kalınca kömür.",
 "Üstad burada yemeğin yolculuğunu da anlatıyor: Özü, yani manevi kısmı yüce makamlara gider; posası aslına, toprağa döner. Şükreden için yemek bitmiyor, şekil değiştiriyor: Dünyada bir lokma, âhirette bir meyve.",
 "Şükürsüzün hâli ise şu: Lezzet biter, geriye “bitti” hüznü kalır. Bunu hepimiz yaşarız; en sevdiğimiz tatlının son lokmasında içimizde bir burukluk olur. Şükreden için o burukluk yoktur, çünkü o lokmanın değil, lokmayı Gönderen’in peşindedir; O’nun rahmeti ise hiç bitmez."
],
'Şükür insanı yükseltir': [
 "Ahsen-i takvîm ve esfel-i sâfilîn, Tîn Sûresi’nden: “Biz insanı en güzel biçimde yarattık. Sonra onu aşağıların en aşağısına indirdik. Ancak iman edip salih amel işleyenler müstesna.” (Tîn 4-6) Üstad bu iki uç arasındaki köprünün şükür olduğunu söylüyor.",
 "İnsan neden bu kadar muhtaç? Bir hayvan otla, suyla yetinir. İnsanın ise hem midesi, hem gözü, hem kulağı, hem aklı, hem kalbi, hem ruhu ayrı ayrı rızık ister. Üstad’a göre bu ihtiyaçların çokluğu bir eksiklik değil, bir genişliktir: Allah’ın isimlerini tanıyacak bir ayna olabilmek için. Acıkınca Rezzâk’ı, hastalanınca Şâfî’yi tanırız; her ihtiyaç bir ismi tanıtan bir kapıdır.",
 "Bir de şu uyarı var: Kur’an “Kullarımdan şükredenler azdır” buyurur. (Sebe 13) Şeytan da “Onların çoğunu şükredici bulmayacaksın” demişti. (A’râf 17) Yani şükür, şeytanın en çok saldırdığı yerdir. Şükredenlerin azınlıkta olması, onların kıymetli olduğunu gösterir."
],
'Kulluk yolunun dört esası': [
 "Bu dört şeyi bir misalle anlatalım: Küçük bir çocuk düşünün. Kendi başına bir şey yapamaz (acz). Her şeye muhtaçtır (fakr). Annesini görünce koşar (şevk). Annesinin verdiğine sevinir, sarılır (şükür). İşte bu çocuk annesinin en çok sevdiği hâldedir. Kul da Rabbinin karşısında bu dört hâlle sevilmeye lâyık olur.",
 "Dikkat edin, acz ve fakr insanı karamsar etmez, çünkü arkasından şevk ve şükür geliyor. Gücüm yetmiyor ama güçlü bir Rabbim var; muhtacım ama zengin bir Rabbim var. Bu bilinç insana huzur verir.",
 "Üstad Yirmi Altıncı Söz’ün sonunda da kulluk yolunu benzer adımlarla anlatır: acz, fakr, şefkat ve tefekkür. Merak eden arkadaşlara orayı da okumalarını tavsiye edebiliriz."
],
'Kapanış duaları': [
 "Risale “Allah’ım, bizi şükredenlerden eyle” duasıyla bitiyor. Bu bize Hz. Süleyman’ın duasını hatırlatır: “Rabbim! Bana ve anne babama verdiğin nimete şükretmemi ilham et.” (Neml 19) Aynı dua Ahkâf Sûresi’nde de geçer. (Ahkâf 15) Şükür bile Allah’ın bir ikramıdır; onu da O’ndan isteriz.",
 "Salâvatta Efendimiz “seyyidü’ş-şâkirîn”, yani şükredenlerin efendisi diye anılıyor. Ayakları şişinceye kadar namaz kılıp “Şükreden bir kul olmayayım mı?” diyen O’dur.",
 "Sohbeti bitirirken bir görev verebiliriz: Bu hafta her yemekte bir an durup, o yemeğin sofraya gelinceye kadar geçtiği yolu düşünmek ve öyle “Elhamdülillah” demek. Gelecek hafta kim neler fark etti, birlikte konuşuruz inşallah."
],
}

s = open(DOSYA).read()
s = re.sub(r"\n      mecitNotu: \[.*?\n      \],", "", s, flags=re.S)   # eskiyi sil
for baslik, pler in N.items():
    satir = "\n      baslik: '" + baslik.replace("'", "\\'") + "',"
    assert s.count(satir) == 1, baslik
    ek = "\n      mecitNotu: [\n" + ",\n".join("        " + json.dumps(p, ensure_ascii=False) for p in pler) + "\n      ],"
    s = s.replace(satir, satir + ek)
open(DOSYA, 'w').write(s)
print(len(N), 'bölüme not eklendi;', sum(len(p) for v in N.values() for p in v), 'harf')
