# Gençler İçin Özel Sohbet 1: Ömrün Nereye Gidiyor? (45 dakika, Türkçe + Hollandaca)
# Kullanım: python3 araclar/gencler/yap_ozel1.py KOD   (kod dosyaya yazılmaz, sadece özeti)
# Her satır iki dilde yan yana durur; böylece TR ve NL'de bölümler ve sıra hep aynı kalır.
#   K = hatırlatma kelimeleri, S = konuşma, Y = şimdi yap, Q = gençlere sor, B = bekle, A = âyet, C = kopyalanacak mesaj
import json, subprocess, sys, os
KOD = sys.argv[1]
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ID = 'gencler-ozel-1'
def ozet(): return subprocess.check_output(['node', REPO + '/araclar/kilit_kodu.js', KOD, ID]).decode().strip()

K = lambda tr, nl: ('anahtar', tr, nl)
S = lambda tr, nl: ('', tr, nl)
Y = lambda tr, nl: ('yap', tr, nl)
Q = lambda tr, nl: ('sor', tr, nl)
B = lambda tr, nl: ('bekle', tr, nl)
C = lambda tr, nl: ('kopya', tr, nl)
A = lambda tr, nl: ('ayet', tr, nl)
P = lambda tr, nl: ('perde', tr, nl)   # tabletteki "Perde" kutusu: projektör sayfasında (perde/omrun.js) hangi adım. Bir sonraki satırın önünde görünür.

ASR = 'وَالْعَصْرِ ۝ إِنَّ الْإِنْسَانَ لَفِي خُسْرٍ ۝ إِلَّا الَّذِينَ آمَنُوا وَعَمِلُوا الصَّالِحَاتِ وَتَوَاصَوْا بِالْحَقِّ وَتَوَاصَوْا بِالصَّبْرِ'
ASR_OK = 'Ve’l-asr. İnne’l-insâne lefî husr. İllellezîne âmenû ve amilû’s-sâlihâti ve tevâsav bi’l-hakkı ve tevâsav bi’s-sabr.'

BOLUM = [
 (('Sohbetten önce', 'Voor het begint'), ('', ''), [
  Y('Masaya koy: herkese bir kâğıt, bir kalem, bir de boş soru kâğıdı. Kapalı bir kutu. Çay ve yiyecek.', 'Leg klaar: voor iedereen een vel papier, een pen en een leeg vraagbriefje. Een dichte doos. Thee en iets te eten.'),
  Y('Kendi telefonunda ekran süresini nereden açtığını bir kere dene. Onlara göstereceksin.', 'Zoek op je eigen telefoon op waar je de schermtijd vindt. Dat laat je straks zien.'),
  Y('Halka hâlinde oturun. Karşılarına değil, aralarına otur.', 'Ga in een kring zitten. Niet tegenover hen, maar tussen hen in.'),
  P('Projektör varsa laptopta perde/ sayfasını aç, kodunu yaz, dilini seç. Perde olmayacaksa bu kutuları yukarıdan gizle.', 'Met een beamer: open op de laptop perde/ , vul je code in en kies de taal. Geen beamer? Verberg deze kaders hierboven.'),
  Y('Tablette yukarıdan NL’ye bas, sonra “Sohbet modu”nu aç. Ekran kararmaz.', 'Druk op je tablet bovenaan op NL en zet daarna de “Voorleesmodus” aan. Je scherm blijft dan aan.'),
 ]),

 (('Kâğıt', 'Het papier'), ('0–6. dakika', 'minuut 0–6'), [
  P('1. şekle geç: boş kâğıt.', 'Ga naar beeld 1: leeg papier.'),
  K('hoş geldiniz · üç şey · kâğıt', 'welkom · drie dingen · papier'),
  S('Selâmün aleyküm gençler, hoş geldiniz. Geldiğiniz için gerçekten teşekkür ederim. Hafta sonu, dışarıda yapacak bir sürü şey varken buraya geldiniz.', 'Selamün aleyküm allemaal, welkom. Ik ben echt blij dat jullie er zijn. Het is weekend en jullie hadden ook iets anders kunnen doen.'),
  S('Merak etmeyin, size bir saat boyunca “şunu yapmayın, bunu yapmayın” demeyeceğim. Bugün size sadece bir soru soracağım. Cevabını da bana vermeyeceksiniz, kendinize vereceksiniz.', 'Geen zorgen, ik ga jullie geen uur lang vertellen wat er allemaal niet mag. Ik stel vandaag eigenlijk maar één vraag. En het antwoord geef je niet aan mij, maar aan jezelf.'),
  S('Burada tek bir kuralımız var: Kimse kimseye gülmüyor. Herkes rahatça konuşabilir, susmak da serbest.', 'We hebben hier één regel: niemand lacht een ander uit. Je mag alles zeggen en je mag ook gewoon stil zijn.'),
  Y('Şimdi gençlere kâğıt ve kalem dağıt.', 'Deel nu het papier en de pennen uit.'),
  P('İlerlet: 1, 2, 3 yazılır.', 'Verder: 1, 2, 3 verschijnt.'),
  Q('Hayatında en önemli üç şey ne? Güzel görünsün diye değil, gerçekten ne ise onu yaz. Kimse okumayacak.', 'Wat zijn de drie belangrijkste dingen in jouw leven? Schrijf niet op wat mooi klinkt, maar wat echt waar is. Niemand gaat het lezen.'),
  B('1–2 dakika sus. Sen de kendi kâğıdına yaz.', 'Wees 1 à 2 minuten stil. Schrijf zelf ook mee.'),
  P('İlerlet: iç içe altı daire çizilir. Gençler de kâğıdın boş yarısına çizsin. Ne olduklarını söyleme, merak etsinler.', 'Verder: zes kringen worden getekend. Laat ze die ook op hun papier tekenen. Zeg nog niet waarvoor.'),
  Q('Söylemek isteyen var mı? Bir tanesi yeter.', 'Wil iemand er eentje noemen? Eén is genoeg.'),
  Y('Kimse konuşmazsa önce sen kendi kâğıdını oku. Kâğıtlar ters çevrilip önlerinde kalsın.', 'Zegt niemand iets? Lees dan eerst je eigen papier voor. Laat iedereen het papier omgekeerd voor zich leggen.'),
 ]),

 (('Ayna', 'De spiegel'), ('6–10. dakika', 'minuut 6–10'), [
  P('İlerlet, 2. şekil: telefon.', 'Verder, beeld 2: de telefoon.'),
  K('ekran süresi · dünkü gün · altmış gün', 'schermtijd · gisteren · zestig dagen'),
  S('Şimdi telefonlarınızı çıkarın. Evet, doğru duydunuz. Bugün telefon serbest.', 'Pak nu je telefoon erbij. Ja, je hoort het goed. Vandaag mag het.'),
  Y('Ayarlar’dan ekran süresini aç, nerede olduğunu göster (iPhone: Schermtijd, Android: Digitaal welzijn).', 'Open de schermtijd bij Instellingen en laat zien waar het staat (iPhone: Schermtijd, Android: Digitaal welzijn).'),
  S('Dünkü sayıya bakın. Kimseye göstermeyin, yüksek sesle de söylemeyin. Bu sizinle aranızda.', 'Kijk naar het getal van gisteren. Laat het aan niemand zien en zeg het niet hardop. Dit is iets tussen jou en jezelf.'),
  P('İlerlet: perde kararır.', 'Verder: het scherm wordt donker.'),
  B('10 saniye sus.', 'Wees 10 seconden stil.'),
  P('İlerlet: üç şeye kaç dakika?', 'Verder: hoeveel minuten voor de drie dingen?'),
  S('Şimdi kâğıdınızı çevirin. Üç şey yazmıştınız. Dün o üç şeye kaç dakika verdiniz?', 'Draai nu je papier om. Je hebt drie dingen opgeschreven. Hoeveel minuten heb je gisteren aan die drie dingen gegeven?'),
  P('İlerlet: perde kararır.', 'Verder: het scherm wordt donker.'),
  B('10 saniye daha sus. Bu sessizlik sohbetin en önemli yeri; hemen doldurma.', 'Wees nog 10 seconden stil. Dit is het belangrijkste moment van de bijeenkomst. Praat er niet overheen.'),
  P('İlerlet: yılda 60 gün. Başka bir saat için laptopta yukarı ve aşağı ok.', 'Verder: 60 dagen per jaar. Ander aantal uren: pijl omhoog of omlaag op de laptop.'),
  S('Bir hesap yapalım. Günde dört saat ekran, yılda altmış gün eder. Gece gündüz, hiç uyumadan altmış gün. On yılda bir buçuk yıldan fazla.', 'Even rekenen. Vier uur scherm per dag is zestig dagen per jaar. Dag en nacht, zonder te slapen. In tien jaar is dat meer dan anderhalf jaar.'),
  P('İlerlet: on yılda ne kadar?', 'Verder: hoeveel in tien jaar?'),
  S('Yani biri size gelip “Bana hayatından bir buçuk yıl ver” dese, vermezsiniz. Ama dakika dakika isteyince hepimiz veriyoruz. Ben de veriyorum.', 'Stel, iemand vraagt: “Geef mij anderhalf jaar van je leven.” Dan zeg je nee. Maar als hij het minuut voor minuut vraagt, geven we het allemaal. Ik ook.'),
  P('İlerlet: sağlık ve boş vakit.', 'Verder: gezondheid en vrije tijd.'),
  S('Peygamber Efendimiz (s.a.v.) bunu on dört asır önce tek cümleyle söylemiş: “İki nimet var ki insanların çoğu onlarda aldanır: sağlık ve boş vakit.” (Buhârî) Aldanmak ne demek? Elindeki çok değerli bir şeyi çok ucuza satmak. Satıyorsun ama sattığının farkında bile değilsin.', 'De Profeet (vrede zij met hem) zei het veertien eeuwen geleden in één zin: “Er zijn twee gunsten waarin veel mensen zich laten bedriegen: gezondheid en vrije tijd.” (Bukhari) Wat betekent dat, je laten bedriegen? Dat je iets heel kostbaars veel te goedkoop verkoopt. En dat je het niet eens doorhebt.'),
  S('Şunu bilin: Telefona kızmıyorum. Mesele telefon da değil zaten. Bakın, neden değil…', 'Begrijp me goed: ik ben niet boos op je telefoon. Het gaat ook helemaal niet om de telefoon. Ik zal je vertellen waarom niet.'),
 ]),

 (('Benim hikâyem', 'Mijn verhaal'), ('10–13. dakika', 'minuut 10–13'), [
  P('İlerlet, 3. şekil: gece, 1984.', 'Verder, beeld 3: nacht, 1984.'),
  K('1984 · yılan oyunu · farkında değildim · keşke', '1984 · Snake · ik stond er niet bij stil · had ik maar'),
  Y('Tableti kenara koy. Burayı bakmadan, gözlerine bakarak anlat.', 'Leg je tablet even weg. Vertel dit uit je hoofd en kijk ze aan.'),
  S('Ben 1984’te doğdum. Sizin yaşınızdayken Instagram yoktu, TikTok yoktu. Telefonda en fazla yılan oyunu vardı. Yani beni oyalayan bir şey yoktu, vaktim boldu.', 'Ik ben van 1984. Toen ik zo oud was als jullie, was er geen Instagram en geen TikTok. Het leukste op je telefoon was Snake. Niets hield mij bezig. Ik had dus tijd genoeg.'),
  S('Peki ne yaptım o vakitle? Açık konuşayım: Namaz kılmıyordum. Dinle pek alakam yoktu. Kötü biri değildim, sadece farkında değildim. “Bu hayat ne için?” diye kendime hiç sormadım.', 'En wat deed ik met die tijd? Eerlijk? Ik bad niet. Ik had weinig met het geloof. Ik was geen slecht mens. Ik stond er gewoon niet bij stil. Ik heb mezelf nooit gevraagd: waar is dit leven eigenlijk voor?'),
  S('Demek ki insanın ömrünün boş geçmesi için telefona ihtiyacı yok. Soru sormaması yetiyor.', 'Je hebt dus geen telefoon nodig om je leven voorbij te laten gaan. Het is genoeg om jezelf nooit een vraag te stellen.'),
  S('Bugün en çok neye üzülüyorum biliyor musunuz? O boş geçen yıllara. “Keşke o zaman başlasaydım” diyorum. Ama o yılları geri alamam.', 'Weten jullie waar ik nu het meeste spijt van heb? Van die lege jaren. Ik denk vaak: was ik toen maar begonnen. Maar die jaren krijg ik niet terug.'),
  B('Kısa bir an dur.', 'Neem een korte pauze.'),
  P('İlerlet: gün ağarır.', 'Verder: het wordt licht.'),
  S('Ama siz şu an tam o yaştasınız. Benim geri alamadığım yıllar sizin elinizde. Ben buraya size hocalık yapmaya gelmedim. Biraz geç uyanmış bir abiniz olarak geldim.', 'Maar jullie zijn nu precies zo oud. De jaren die ik niet terugkrijg, hebben jullie nog in handen. Ik ben hier niet als jullie leraar. Ik ben hier als een abi die een beetje laat wakker is geworden.'),
 ]),

 (('Suya atılan taş', 'De steen in het water'), ('13–20. dakika', 'minuut 13–20'), [
  P('İlerlet, 4. şekil: radyo.', 'Verder, beeld 4: de radio.'),
  K('savaş ve radyo · taş ve halkalar · kapıdaki anne · yanındaki arkadaş', 'oorlog en radio · steen en kringen · de moeder aan de deur · de vriend naast je'),
  S('Size gerçek bir olay anlatayım. İkinci Dünya Savaşı sürüyor. Bütün dünya altüst. Türkiye’de insanlar radyonun başına koşuyor: Kim kazandı, kim kaybetti? Hatta bazıları haberler kaçmasın diye camiyi, cemaati bırakıyor.', 'Ik vertel jullie iets wat echt gebeurd is. Het is de Tweede Wereldoorlog. De hele wereld staat op zijn kop. In Turkije rennen mensen naar de radio: wie wint er, wie verliest er? Sommigen laten zelfs het gebed in de moskee schieten om het nieuws niet te missen.'),
  S('O günlerde bir âlim var. Yıllarca bir kere bile “Savaş ne oldu?” diye sormuyor. Etrafındakiler şaşırıyor: “Dünya yanıyor, sen hiç merak etmiyor musun? Bundan daha büyük bir şey mi var?”', 'In die tijd leeft er een geleerde. Jarenlang vraagt hij niet één keer hoe het met de oorlog gaat. De mensen om hem heen snappen er niets van: “De wereld staat in brand en jij bent niet eens nieuwsgierig? Is er dan iets wat groter is dan dit?”'),
  Q('Sizce ne cevap vermiş olabilir?', 'Wat denken jullie dat hij antwoordde?'),
  B('Birkaç tahmin al. “Yanlış” deme, “Güzel, başka?” de.', 'Laat een paar mensen raden. Zeg niet “fout”, maar “mooi, wie nog meer?”'),
  S('Şöyle demiş: Ömür kısa, yapılacak önemli iş çok. Sonra da bir resim çizmiş. Gözünüzün önüne getirin.', 'Hij zei: het leven is kort en er is veel belangrijks te doen. En toen schetste hij een beeld. Stel het je maar voor.'),
  P('İlerlet: durgun göl. Bir daha: taş düşer, halkalar açılır.', 'Verder: het stille meer. Nog eens: de steen valt en de kringen verschijnen.'),
  S('Durgun bir göle bir taş atıyorsun. Taşın düştüğü yerde küçük bir halka açılıyor. Sonra daha büyüğü, sonra daha büyüğü. Biz de bu dünyaya atılmış bir taş gibiyiz.', 'Je gooit een steen in een stil meer. Waar de steen valt, ontstaat een kleine kring. Dan een grotere, en nog een grotere. Wij zijn net zo’n steen die in deze wereld is gegooid.'),
  P('Her halkada bir kere ilerlet: kalp, beden, ev, arkadaşlar, ülke, dünya (6 kere).', 'Bij elke kring één keer verder: hart, lichaam, thuis, vrienden, land, wereld (6 keer).'),
  S('En küçük halka kalbin. Sonra bedenin. Sonra evin: annen, baban, kardeşlerin. Sonra arkadaşların, mahallen, okulun. Sonra ülke. En dışta bütün dünya.', 'De kleinste kring is je hart. Dan je lichaam. Dan je huis: je vader, je moeder, je broers en zussen. Dan je vrienden, je buurt, je school. Dan het land. En helemaal aan de buitenkant de hele wereld.'),
  P('İlerlet: kalp parlar, dünya söner.', 'Verder: het hart licht op, de wereld dooft.'),
  S('Şimdi dikkat: En küçük halkada en büyük işin var. En büyük halkada en küçük işin var. Ters orantılı.', 'En nu komt het: in de kleinste kring heb je de grootste taak. In de grootste kring heb je de kleinste taak. Precies andersom dus.'),
  S('Neden? Çünkü kendi kalbinle senden başka kimse ilgilenemez. Senin yerine kimse namaz kılamaz. Senin yerine kimse annene “Nasılsın anne?” diyemez. Ama bir ülkenin transfer haberini, bir ünlünün kavgasını sen takip etmesen de dünya döner.', 'Waarom? Omdat niemand anders voor jouw hart kan zorgen. Niemand kan in jouw plaats bidden. Niemand kan in jouw plaats aan je moeder vragen: “Mam, hoe gaat het met je?” Maar als jij het laatste transfernieuws of de ruzie van een of andere bekende niet volgt, draait de wereld gewoon door.'),
  S('Evden bir örnek vereyim. Anne kapıyı çalıyor, çocuk kulaklıkla bir tartışma izliyor. Anne soruyor: “Bugün nasılsın?” Çocuk kafasını kaldırmadan “İyi” diyor. Kapı kapanıyor. Ekrandaki iki yabancı yarın onu hatırlamayacak. Kapıdaki kadın ise onun için gece kalkmış, ateşini ölçmüş, başında beklemiş biri. Aynı ev, aynı akşam. Hangi halkaya kaç dakika gitti?', 'Een voorbeeld van thuis. Een moeder klopt aan. Haar zoon zit met zijn koptelefoon op naar een discussie te kijken. Ze vraagt: “Hoe gaat het vandaag?” Hij zegt “goed” zonder op te kijken. De deur gaat weer dicht. Die twee vreemden op het scherm zijn hem morgen vergeten. Maar de vrouw aan de deur is ’s nachts voor hem opgestaan, heeft zijn koorts gemeten en naast zijn bed gezeten. Hetzelfde huis, dezelfde avond. Hoeveel minuten gingen er naar welke kring?'),
  S('Bir de arkadaş halkası var. Yanında oturan, her gün gördüğün biri. İçinde bir sıkıntı var, belli etmiyor. Sen dünyanın öbür ucundaki birinin ne yediğini biliyorsun ama yanındakinin üç gündür uyumadığını bilmiyorsun. Bir gün sana “Ben hep senin yanındaydım, neden hiç sormadın?” dese ne deriz?', 'En dan is er de kring van je vrienden. Iemand die naast je zit en die je elke dag ziet. Hij zit ergens mee, maar laat niets merken. Jij weet wat iemand aan de andere kant van de wereld heeft gegeten, maar niet dat je vriend al drie nachten niet slaapt. Stel dat hij op een dag zegt: “Ik zat altijd naast je. Waarom heb je nooit iets gevraagd?” Wat zeg je dan?'),
  S('Yarın sınavı olan bir genç düşünün. Bütün akşam bir futbolcunun transferini okuyor. Kaç milyon, hangi takım? Sabah sınava boş giriyor. Peki o futbolcu o gece onu bir dakika düşündü mü?', 'Stel, iemand heeft morgen een toets. De hele avond leest hij over de transfer van een voetballer. Hoeveel miljoen, welke club? De volgende ochtend weet hij niets. En die voetballer? Heeft die ook maar één minuut aan hem gedacht?'),
  P('İlerlet: örnek bir gencin kartları halkalara düşer, kalp boş kalır. Şimdi gençler kendi kartlarını kendi dairelerine dizsin.', 'Verder: kaartjes van iemands dag vallen in de kringen, het hart blijft leeg. Laat ze nu hun eigen kaartjes leggen.'),
  Q('Senin en küçük halkanda bugünlerde ihmal edilen kim ya da ne var? Söylemek zorunda değilsin, içinden cevapla.', 'Wie of wat komt er in jouw kleinste kring tekort de laatste tijd? Je hoeft het niet te zeggen. Geef in stilte antwoord.'),
  P('İlerlet: perde kararır.', 'Verder: het scherm wordt donker.'),
  B('10 saniye sus.', 'Wees 10 seconden stil.'),
 ]),

 (('Derbi', 'De derby'), ('20–27. dakika', 'minuut 20–27'), [
  P('İlerlet, 5. şekil: bitmeyen kaydırma.', 'Verder, beeld 5: eindeloos scrollen.'),
  K('sonsuz kaydırma · derbi · alkış · dünya umurumuzda · Hanzala', 'eindeloos scrollen · derby · applaus · de wereld laat ons niet koud · Hanzala'),
  S('Peki büyük halka neden bizi bu kadar çekiyor? Çünkü parlak. Kavga var, skandal var, son dakika var. Annenin “Yemek hazır” demesi son dakika haberi gibi gelmiyor insana.', 'Waarom trekt die grote kring ons dan zo? Omdat hij schittert. Er is ruzie, er is een schandaal, er is breaking news. “Het eten is klaar” van je moeder voelt nu eenmaal niet als breaking news.'),
  S('Bir de bu iş tesadüf değil. Aşağı kaydırıyorsun, bitmiyor. Çünkü bitmesin diye yapılmış. Senin dikkatin birilerinin kazancı.', 'En het is geen toeval. Je scrolt naar beneden en het houdt nooit op. Dat is zo gemaakt. Jouw aandacht is voor een ander geld waard.'),
  P('İlerlet: stadyum.', 'Verder: het stadion.'),
  S('O savaş yıllarında ilginç bir şey daha olmuş. Radyo dinleyenler ikiye ayrılmış: Kimi Almancı, kimi İngilizci. Tıpkı Fenerbahçe-Galatasaray gibi, Ajax-Feyenoord gibi.', 'In die oorlogsjaren gebeurde er nog iets opvallends. De luisteraars raakten verdeeld: de een was voor de Duitsers, de ander voor de Engelsen. Net als Fenerbahçe en Galatasaray, of Ajax en Feyenoord.'),
  P('İlerlet: ışıklar söner, bir şehir.', 'Verder: de lichten gaan uit, een stad.'),
  S('Ama o maçta gol yok, bomba var. Tuttuğun taraf bir şehri bombalayınca alkışlıyorsun. O şehirde çocuklar var. Oturduğun yerden, elini bile sürmeden, bir zulmü hoş görmüş oluyorsun.', 'Maar in die wedstrijd vallen geen doelpunten, daar vallen bommen. Jouw kant bombardeert een stad en jij klapt. In die stad wonen kinderen. Zo zit je gewoon op de bank en keur je onrecht goed, zonder een vinger uit te steken.'),
  P('İlerlet: yorumlar.', 'Verder: de reacties.'),
  S('Bugün yorumlarda da öyle. Önce sadece okuyorsun. Sonra bir tarafı tutuyorsun. Sonra kendi tarafının hakaretine gülüyorsun. Hiç tanımadığın birine kızgın yatıyorsun.', 'In de reacties online gaat het net zo. Eerst lees je alleen mee. Dan kies je een kant. Dan lach je om de beledigingen van jouw kant. En ’s avonds lig je in bed, boos op iemand die je niet eens kent.'),
  Q('Hiç tanımadığınız insanların kavgası yüzünden sinirlendiğiniz oldu mu?', 'Ben je weleens boos geworden om een ruzie van mensen die je helemaal niet kent?'),
  B('Bırak anlatsınlar, burada gülerler. 2–3 dakika onlar konuşsun.', 'Laat ze vertellen, hier wordt vast gelachen. Geef ze 2 à 3 minuten.'),
  S('Yanlış anlaşılmasın: “Dünya umurumuzda olmasın” demiyorum. Bir yerde insanlar zulüm görüyorsa kalbimiz sızlar. Sızlamıyorsa asıl sorun odur. Dua ederiz, gücümüz yettiğince yardım ederiz.', 'Begrijp me niet verkeerd. Ik zeg niet dat de wereld ons koud moet laten. Als mensen ergens onrecht wordt aangedaan, doet dat pijn in ons hart. Doet het geen pijn, dan is er pas echt iets mis. We doen dua en we helpen zoveel we kunnen.'),
  P('İlerlet: beş dakika, on dakika, üç saat.', 'Verder: vijf minuten, tien minuten, drie uur.'),
  S('Ama dua beş dakika, yardım on dakika sürer. Üç saat video izlemek o insanlara bir şey kazandırmıyor, senden de üç saat götürüyor.', 'Maar een dua duurt vijf minuten en helpen misschien tien. Drie uur filmpjes kijken levert die mensen niets op, en jou kost het drie uur.'),
  S('Bir de şunu söyleyeyim: Eğlenmek yasak değil. Oyun da oynarsın, maça da gidersin, arkadaşlarınla gülersin de. Ölçü basit: Dersini, aileni ve namazını yiyip bitirmiyorsa afiyet olsun.', 'En nog iets: plezier maken is niet verboden. Je mag gamen, naar een wedstrijd gaan en lachen met je vrienden. De maat is simpel: gaat het niet ten koste van je school, je familie en je gebed? Geniet er dan van.'),
  S('Bunu ben uydurmuyorum. Sahabeden Hanzala bir gün çok üzgün. “Ben münafık oldum galiba” diyor. Neden? “Peygamberimizin yanındayken cenneti sanki gözümle görüyorum. Eve gidince eşimle, çocuklarımla, işimle uğraşıyorum, unutuyorum.” Hz. Ebû Bekir ne diyor biliyor musunuz? “Bana da öyle oluyor.” Beraber Efendimize gidiyorlar. O da onları azarlamıyor. “Bir saat öyle, bir saat böyle” diyor. (Müslim)', 'Dit verzin ik niet zelf. Hanzala, een metgezel van de Profeet, was op een dag erg verdrietig. Hij zei: “Ik ben bang dat ik een huichelaar ben.” Waarom? “Als ik bij de Profeet ben, is het alsof ik het paradijs voor me zie. Maar thuis ben ik bezig met mijn vrouw, mijn kinderen en mijn werk, en dan vergeet ik het.” En weet je wat Abu Bakr zei? “Dat heb ik ook.” Ze gingen samen naar de Profeet (vrede zij met hem). Hij werd niet boos. Hij zei: “Er is een tijd voor dit en een tijd voor dat.” (Muslim)'),
  P('İlerlet: yirmi dört saat.', 'Verder: vierentwintig uur.'),
  S('Yani senden melek olman beklenmiyor. Bekleneni söyleyeyim: O “bir saat”i de unutma. Yirmi dört saatin içinde kalbine de bir yer ayır.', 'Niemand verwacht dus dat je een engel bent. Wat wel van je gevraagd wordt: vergeet dat ene uur niet. Maak in je vierentwintig uur ook een plekje vrij voor je hart.'),
 ]),

 (('Asıl dava', 'De zaak die er echt toe doet'), ('27–33. dakika', 'minuut 27–33'), [
  P('İlerlet, 6. şekil: mahkeme kapısı.', 'Verder, beeld 6: de rechtbank.'),
  K('avukat · on sekiz yıl okul · hediye paketi · teori sınavı', 'advocaat · achttien jaar school · het cadeau · theorie-examen'),
  S('Şimdi o soruya dönelim: Savaştan daha büyük bir şey mi var? O âlim “Evet, var” demiş. Hem de herkesin kendi başında.', 'Terug naar die vraag: is er iets wat groter is dan een oorlog? De geleerde zei: ja, dat is er. En iedereen heeft er zelf mee te maken.'),
  P('İlerlet: küçük bahçe.', 'Verder: het tuintje.'),
  S('Şöyle düşünün: Deden sana küçük bir bahçe bıraktı ama biri “O benim” diyor. Mahkemeye gidiyorsun. Ne yaparsın? Bir avukat tutarsın.', 'Stel je voor: je opa laat je een tuintje na, maar iemand zegt: “Dat is van mij.” Je moet naar de rechter. Wat doe je? Je neemt een advocaat.'),
  P('İlerlet: çiftlik. Bir daha: bütün dünya.', 'Verder: de boerderij. Nog eens: de hele wereld.'),
  S('Bahçe değil de koca bir çiftlik olsaydı? En iyi avukatı arardın. Peki bütün dünya kadar büyük olsaydı ve sonsuza kadar senin olacak olsaydı? Mahkemeden önceki gece oturup başkasının davasını izler miydin?', 'En als het geen tuintje was, maar een enorme boerderij? Dan zocht je de beste advocaat. En als het zo groot was als de hele wereld en voor altijd van jou kon zijn? Zou je dan de avond voor de zitting naar de rechtszaak van een ander gaan kijken?'),
  S('Bütün peygamberler aynı şeyi haber verdi: Bu hayat bitince bitmiyor. Sonsuz bir hayat var. İman, o hayatın tapusu gibi. O âlimin “en büyük mesele” dediği bu.', 'Alle profeten hebben hetzelfde verteld: het houdt niet op als dit leven ophoudt. Er is een leven zonder einde. Het geloof is als het eigendomsbewijs van dat leven. Dat noemde die geleerde de allergrootste zaak.'),
  P('İlerlet: okul, iş, sonsuz hayat.', 'Verder: school, werk, een leven zonder einde.'),
  S('Şimdi bir hesap daha. Dört yaşında okula başladınız. MBO, HBO, üniversite derken yirmi iki yaşına kadar okuyorsunuz. On sekiz yıl hazırlık. Ne için? Kırk, kırk beş yıl çalışmak için. Güzel, okuyun, en iyisini yapın.', 'Nog een rekensom. Op je vierde ging je naar school. Met mbo, hbo of universiteit zit je er tot je tweeëntwintigste. Achttien jaar voorbereiding. Waarvoor? Om veertig, vijfenveertig jaar te werken. Prima, doe dat, en doe het goed.'),
  S('Peki sonsuz bir hayat için günde kaç dakika hazırlanıyoruz?', 'Maar hoeveel minuten per dag bereiden we ons voor op een leven zonder einde?'),
  B('Cevap bekleme. 5 saniye sus, devam et.', 'Wacht niet op een antwoord. Wees 5 seconden stil en ga verder.'),
  P('İlerlet: kapalı hediye.', 'Verder: het dichte cadeau.'),
  S('Bir şey daha. Okulda ya da işte biri sana sorsa: “Sen neden inanıyorsun?” Çoğumuz ne deriz? “Ailem öyle.” Bu kötü bir cevap değil. Ailemizden aldığımız iman çok kıymetli bir hediye.', 'En nog iets. Stel dat iemand op school of op je werk vraagt: “Waarom geloof jij eigenlijk?” Wat zeggen de meesten van ons dan? “Zo ben ik opgevoed.” Dat is geen slecht antwoord. Het geloof dat we van onze familie kregen, is een kostbaar cadeau.'),
  P('İlerlet: hediye açılır.', 'Verder: het cadeau gaat open.'),
  S('Ama hediye paketini hiç açmazsan içinde ne olduğunu bilemezsin. Ben kendi paketimi geç açtım. Bu sohbetlerin sebebi bu: Paketi beraber açalım. Soru sormak imansızlık değildir. Soru, paketi açmaya başlamaktır.', 'Maar als je een cadeau nooit uitpakt, weet je niet wat erin zit. Ik heb mijn cadeau pas laat uitgepakt. Daarom zitten we hier: om het samen uit te pakken. Vragen stellen is geen ongeloof. Met een vraag begin je het papier open te maken.'),
  P('İlerlet: yağmurlu kavşak.', 'Verder: het kruispunt in de regen.'),
  S('Ehliyetin teori sınavını düşünün. Biri bütün cevapları ezberlemiş. Soru biraz değişince şaşırıyor. Öbürü kuralın sebebini anlamış; soru nereden gelirse gelsin yolunu buluyor. İkisi de aynı kitabı okudu. Ama yağmurlu bir gecede, hiç bilmediği bir kavşakta hangisinin yanında oturmak istersiniz?', 'Denk aan het theorie-examen voor je rijbewijs. De een heeft alle antwoorden uit zijn hoofd geleerd. Verandert de vraag een beetje, dan is hij het kwijt. De ander heeft begrepen waarom een regel er is, en komt er altijd uit. Ze hebben hetzelfde boek gelezen. Maar bij wie wil je in de auto zitten, op een regenachtige avond, op een kruispunt dat hij nog nooit heeft gezien?'),
  S('Hayat da bazen öyle bir kavşak. Birini kaybedersin, işler ters gider, içine bir şüphe düşer. O gece ezber yetmez. Anladığın şey seni tutar.', 'Het leven is soms ook zo’n kruispunt. Je verliest iemand, alles loopt anders, of er komt een twijfel in je op. Dan heb je niet genoeg aan wat je uit je hoofd hebt geleerd. Wat je begrepen hebt, houdt je overeind.'),
  P('İlerlet: soru perdeye gelir.', 'Verder: de vraag komt in beeld.'),
  Q('Size biri “Neden inanıyorsun?” dese ne dersiniz? “Bilmiyorum” da bir cevap.', 'Wat zou jij zeggen als iemand vraagt: “Waarom geloof jij?” “Weet ik niet” is ook een antwoord.'),
  B('2 dakika dinle. Hiçbir cevabı düzeltme, sadece teşekkür et.', 'Luister 2 minuten. Verbeter geen enkel antwoord, bedank alleen.'),
 ]),

 (('İkinci ekran', 'Het tweede scherm'), ('33–38. dakika', 'minuut 33–38'), [
  P('İlerlet, 7. şekil: telefon.', 'Verder, beeld 7: de telefoon.'),
  K('iki defter · tevbe · Asr sûresi', 'twee lijsten · tevbe · soera al-Asr'),
  S('Başta telefonunuza baktık. Dün ne yaptığınızı dakika dakika yazmış. Hangi uygulama, kaç dakika. Siz unuttunuz, o unutmadı.', 'Aan het begin keken we op je telefoon. Die heeft precies bijgehouden wat je gisteren deed. Welke app, hoeveel minuten. Jij was het vergeten, je telefoon niet.'),
  P('İlerlet: defter.', 'Verder: het boek.'),
  S('Kur’ân bize başka bir kayıttan haber veriyor: Yanımızda, yaptığımızı bilen ve yazan şerefli melekler var. (İnfitâr, 10-12) Yani bir ekran süresi daha var. Orada sadece telefonda geçen vakit yok, hepsi var.', 'De Koran vertelt ons over een andere lijst: er zijn edele engelen bij ons die weten wat we doen en het opschrijven. (Soera al-Infitar, 10-12) Er is dus nog een schermtijd. Daar staat niet alleen je tijd op je telefoon in, maar alles.'),
  P('Her “Yazıldı”da bir kere ilerlet (3 kere).', 'Bij elk “opgeschreven” één keer verder (3 keer).'),
  S('Korkutmak için söylemiyorum. Düşünün: Annene bir bardak su götürdün, kimse görmedi. Yazıldı. Gece bir dakika “Allah’ım, bana yardım et” dedin. Yazıldı. Bugün buraya geldin. O da yazıldı.', 'Ik zeg dit niet om jullie bang te maken. Denk eens na: je bracht je moeder een glas water en niemand zag het. Opgeschreven. Je zei ’s nachts heel even: “Allah, help mij.” Opgeschreven. Je bent vandaag hier gekomen. Ook opgeschreven.'),
  P('İlerlet: gri satırlar altına döner.', 'Verder: de grijze regels worden goud.'),
  S('Belki biriniz içinden “Benim defterimde güzel olmayan şeyler de var” diyordur. Hepimizin var, benim de var. Ama bu defterin telefondan çok büyük bir farkı var. Telefondaki dünkü sayıyı değiştiremezsin. Allah ise samimi tevbe edenler için ne diyor? Onların kötülüklerini iyiliklere çevirir. (Furkân, 70) Sadece silmiyor, çeviriyor!', 'Misschien denkt iemand nu: in mijn boek staan ook dingen die niet zo mooi zijn. Dat geldt voor ons allemaal, ook voor mij. Maar er is één groot verschil met je telefoon. Het getal van gisteren kun je daar niet meer veranderen. Maar wat zegt Allah over mensen die oprecht tevbe doen, die spijt hebben en terugkeren? Hij verandert hun slechte daden in goede daden. (Soera al-Furqan, 70) Hij wist ze niet alleen uit, Hij verandert ze!'),
  S('O yüzden kimse “Benden geçti” demesin. Ben de öyle sanabilirdim. Geç kalmış olmak, hiç gelmemekten çok daha güzel.', 'Laat dus niemand zeggen: “Voor mij is het te laat.” Dat had ik ook kunnen denken. Laat komen is zoveel mooier dan nooit komen.'),
  S('Telefonun dün ne yazdı, gördünüz. Peki senin defterine dün ne yazıldı?', 'Wat je telefoon gisteren opschreef, heb je gezien. Maar wat is er gisteren in jouw boek geschreven?'),
  P('İlerlet: perde kararır.', 'Verder: het scherm wordt donker.'),
  B('10 saniye sus. Sohbetin son sessizliği.', 'Wees 10 seconden stil. Dit is de laatste stilte van de bijeenkomst.'),
  P('İlerlet: kum saati.', 'Verder: de zandloper.'),
  S('Kur’ân’da üç âyetlik bir sûre var. Hepiniz biliyorsunuz, belki namazda sık sık okuyorsunuz, çünkü kısa. Bugün konuştuğumuz her şey onun içinde.', 'In de Koran staat een soera van maar drie verzen. Jullie kennen hem allemaal. Misschien lees je hem vaak in je gebed, omdat hij kort is. Alles waar we het vandaag over hadden, zit erin.'),
  P('Her âyette bir kere ilerlet (3 kere).', 'Bij elk vers één keer verder (3 keer).'),
  Y('Asr sûresini yavaşça oku, sonra manasını söyle. İsteyen seninle birlikte okusun.', 'Lees soera al-Asr rustig voor en vertel daarna wat het betekent. Wie wil, leest mee.'),
  A('Zamana yemin olsun ki insan gerçekten ziyandadır. Ancak iman edenler, güzel işler yapanlar, birbirlerine hakkı ve sabrı tavsiye edenler başka. (Asr, 1-3)', 'Bij de tijd! De mens lijdt werkelijk verlies. Behalve zij die geloven, goede daden doen, en elkaar aansporen tot de waarheid en tot geduld. (Soera al-Asr, 1-3)'),
  S('Allah zamana yemin ediyor. Ve ziyandan kurtulanları sayarken “birbirlerine” diyor. Yani bu iş tek başına olmuyor. Bugün burada yaptığımız tam olarak bu: birbirimize hatırlatmak.', 'Allah zweert bij de tijd. En als Hij vertelt wie er geen verlies lijden, zegt Hij: “elkaar”. Dit doe je dus niet in je eentje. En dat is precies wat we hier vandaag doen: elkaar eraan herinneren.'),
 ]),

 (('Görev ve soru kutusu', 'De opdracht en de vragendoos'), ('38–45. dakika', 'minuut 38–45'), [
  P('İlerlet, 8. şekil: on dakika.', 'Verder, beeld 8: tien minuten.'),
  K('günde on dakika · kutu · haftaya', 'tien minuten per dag · de doos · volgende week'),
  S('Bu haftanın görevi tek ve kolay: Günde on dakika. Kâğıdınıza yazdığınız üç şeyden birine her gün on dakika verin. Telefon başka odada dursun. Anneyle bir çay, bir namaz, bir sayfa Kur’ân, bir arkadaşı arayıp hâlini sormak. Hangisi olursa.', 'De opdracht voor deze week is simpel: tien minuten per dag. Kies een van de drie dingen op je papier en geef daar elke dag tien minuten aan. Leg je telefoon zolang in een andere kamer. Thee drinken met je moeder, een gebed, een bladzijde uit de Koran, een vriend bellen om te vragen hoe het gaat. Wat je maar wilt.'),
  S('“On dakikadan ne olur?” demeyin. Efendimiz, Allah’ın en sevdiği işin az da olsa devamlı yapılan iş olduğunu söylüyor. (Buhârî, Müslim) Spor salonuna yılda bir gün gidip on saat çalışan güçlenmez, sadece her yeri ağrır. Her gün on dakika yapan ise bir yıl sonra başka biridir.', 'Zeg niet: wat maken tien minuten nou uit? De Profeet (vrede zij met hem) zei dat Allah het meest houdt van wat je regelmatig doet, ook al is het weinig. (Bukhari, Muslim) Wie één dag per jaar tien uur naar de sportschool gaat, wordt niet sterk. Die heeft alleen overal spierpijn. Maar wie elke dag tien minuten traint, is na een jaar een ander mens.'),
  S('Kâğıdı cebinize koyun, sizde kalsın. Haftaya bir tek şey soracağım: “Kim denedi?” Yapamayan da gelsin, onu da konuşuruz.', 'Stop je papier in je zak, het is van jou. Volgende week vraag ik maar één ding: wie heeft het geprobeerd? Is het niet gelukt? Kom dan juist ook, dan hebben we het daarover.'),
  P('İlerlet: soru kutusu.', 'Verder: de vragendoos.'),
  Y('Boş soru kâğıtlarını dağıt, kutuyu ortaya koy.', 'Deel de lege vraagbriefjes uit en zet de doos in het midden.'),
  S('Şimdi herkes bir soru yazsın, isim yazmadan. Din, hayat, şüphe, kimseye soramadığınız bir şey. Yasak soru yok. Sorusu olmayan “yok” yazıp atsın, böylece kimin yazdığı belli olmaz.', 'Schrijf nu allemaal één vraag op, zonder je naam. Over het geloof, over het leven, over een twijfel, of iets wat je nooit aan iemand durfde te vragen. Er zijn geen verboden vragen. Heb je geen vraag? Schrijf dan “geen” en doe het briefje toch in de doos. Zo weet niemand wie wat schreef.'),
  B('2 dakika. Kutuyu orada açma, eve götür.', 'Geef ze 2 minuten. Maak de doos daar niet open, neem hem mee naar huis.'),
  P('İlerlet: iki yolcu.', 'Verder: de twee reizigers.'),
  S('Haftaya içinizden birinin sorusunu konuşacağız. Bir de size iki adamın hikâyesini anlatacağım: Biri çok güzel bir memlekete gidiyor ve “Buranın sahibi yok” diyor. Öbürü “Olur mu öyle şey?” diyor. Bakalım kim haklı.', 'Volgende week bespreken we een vraag van een van jullie. En ik vertel jullie het verhaal van twee mannen. Ze komen in een prachtig land. De een zegt: “Dit is van niemand.” De ander zegt: “Dat kan toch niet?” We zullen zien wie er gelijk heeft.'),
  S('O savaşta hiç haber sormayan âlimi merak eden varsa, bugünkü fikirlerin çoğunu onun kitabından aldım. Bana sorsun, anlatayım.', 'En ben je benieuwd wie die geleerde was die nooit naar het nieuws vroeg? Veel van wat ik vandaag vertelde, komt uit zijn boek. Vraag het me gerust, dan vertel ik je meer.'),
  P('İlerlet: kapanış.', 'Verder: het slot.'),
  S('Birinizin canı sıkkınsa, bir derdi varsa, bana her zaman gelebilir. Sohbet günü olması gerekmez. Allah hepinizden razı olsun. Hadi, çay soğumasın.', 'En zit je ergens mee? Dan kun je altijd bij me terecht, ook als er geen sohbet is. Moge Allah tevreden zijn over jullie allemaal. Kom, de thee wordt koud.'),
 ]),

 (('Cebinde dursun', 'Voor het geval dat'), ('Sadece senin için', 'Alleen voor jou'), [
  Y('Bilmediğin bir şey sorulursa: “Güzel soru. Emin değilim. Araştırayım, haftaya söyleyeyim.”', 'Krijg je een vraag waarop je het antwoord niet weet? “Goede vraag. Ik weet het niet zeker. Ik zoek het uit en volgende week hoor je het.”'),
  Y('Biri “Ben inanmıyorum” derse: Şaşırma, kızma. “Bunu söyleyebilmen güzel. Seni buna ne götürdü?” de ve dinle. Orada tartışmaya girme.', 'Zegt iemand: “Ik geloof niet”? Schrik niet en word niet boos. Zeg: “Goed dat je dat durft te zeggen. Hoe ben je daartoe gekomen?” En luister. Ga er niet over in discussie.'),
  Y('Vakit yetmezse “Derbi” bölümünü kısalt. Hikâyeni, Asr sûresini ve soru kutusunu atlama.', 'Kom je tijd tekort? Kort dan het stuk over de derby in. Sla je eigen verhaal, soera al-Asr en de vragendoos niet over.'),
  Y('45 dakikada bitir. “Keşke biraz daha sürseydi” dedikleri yerde bırak.', 'Stop na 45 minuten. Hou op als ze eigenlijk nog wel even door willen.'),
  Y('Kutudan ağır bir dert çıkarsa (kendine zarar verme, şiddet gibi) kimin yazdığını herkesin içinde sorma. O hafta hepsine “Bana her zaman gelebilirsiniz” diye yaz. Kimin olduğunu biliyorsan yanında ol ve huisarts’a birlikte gidin. Hemen bir tehlike varsa 112’yi ara.', 'Zit er een zwaar briefje in de doos (bijvoorbeeld over zelfbeschadiging of geweld)? Vraag dan niet in de groep wie het schreef. Stuur diezelfde week iedereen een bericht: “Je kunt altijd bij me terecht.” Weet je van wie het is? Blijf dan bij diegene en ga samen naar de huisarts. Is er direct gevaar, bel dan 112.'),
 ]),

 (('Davet mesajı', 'De uitnodiging'), ('WhatsApp için', 'Voor WhatsApp'), [
  Y('Günü ve saati yaz, gruba at. Mesaj Hollandaca:', 'Vul de dag en de tijd in en stuur het naar de groep:'),
  C('Selamün aleyküm! [dag] om [tijd] bij mij thuis: eten, thee en één vraag die bijna niemand je stelt. Drie kwartier, geen preek. Kom je ook? Neem je telefoon mee, die heb je deze keer echt nodig.', 'Selamün aleyküm! [dag] om [tijd] bij mij thuis: eten, thee en één vraag die bijna niemand je stelt. Drie kwartier, geen preek. Kom je ook? Neem je telefoon mee, die heb je deze keer echt nodig.'),
 ]),
]

def akis(l):
    out = []
    for i, (tur, tr, nl) in enumerate(BOLUM[l][2]):
        out.append((tur, tr, nl))
    return out
def oge(tur, yazi):
    if not tur: return yazi
    if tur == 'ayet': return {'ayet': ASR, 'okunus': ASR_OK, 'meal': yazi}
    return {tur: yazi}

def bolumler(d):   # d: 0 = tr, 1 = nl
    r = []
    for (bas, sure, satirlar) in BOLUM:
        ak, pr = [], {}
        for s in satirlar:
            if s[0] == 'perde': pr[str(len(ak))] = s[1 + d]
            else: ak.append(oge(s[0], s[1 + d]))
        b = {'baslik': bas[d], 'akis': ak}
        if pr: b['perde'] = pr
        if sure[d]: b['sure'] = sure[d]
        r.append(b)
    return r

ders = {
 'id': ID, 'grup': 'Gençler İçin Özel Sohbet', 'kitap': 'Gençler İçin Özel Sohbet',
 'baski': 'Yaklaşık 45 dakika · Türkçesi çalışmak, Hollandacası anlatmak için',
 'baslik': 'Ömrün Nereye Gidiyor?',
 'ozet': 'İlk sohbet: bir kâğıt, bir ekran süresi ve bir soru. Suya atılan taş, derbi, avukat ve Asr sûresi. Sonunda soru kutusu.',
 'kilit': {'kod': ozet(), 'not': 'Mecit kardeşin gençler sohbeti hazırlığı. Önce kendisi çalışacak inşallah.'},
 'bolumler': bolumler(0),
}
nl = {
 'id': ID, 'kitap': 'Speciaal voor jongeren', 'baski': 'Ongeveer 45 minuten',
 'baslik': 'Wie krijgt jouw tijd?',
 'ozet': 'De eerste bijeenkomst: een vel papier, je schermtijd en één vraag. De steen in het water, de derby, de advocaat en soera al-Asr. Met aan het eind de vragendoos.',
 'bolumler': bolumler(1),
}
BAS = '''/* ============================================================
   %s
   Gençler İçin Özel Sohbet dizisi: Mecit kardeşin ağzından, düz sohbet (Risale metni ve şekil yok).
   akis: konuşma paragrafları + yapılacaklar (yap, sor, bekle, anahtar, ayet).
   Üretim: python3 araclar/gencler/yap_ozel1.py KOD   (metni orada değiştir, iki dil yan yana)
   ============================================================ */

'''
def yaz(yol, bas, fn, o):
    open(os.path.join(REPO, yol), 'w', encoding='utf8').write(BAS % bas + 'RISALE.%s(%s);\n' % (fn, json.dumps(o, ensure_ascii=False, indent=1)))
yaz('dersler/%s.js' % ID, 'SOHBET: Ömrün Nereye Gidiyor?', 'dersEkle', ders)
yaz('dersler/nl/%s.js' % ID, 'NL: Wie krijgt jouw tijd?', 'ceviriEkle', nl)

if '--say' in sys.argv:
    for d, ad in ((1, 'TR'), (2, 'NL')):
        k = [sum(len(s[d].split()) for s in b[2] if s[0] in ('', 'sor')) for b in BOLUM[1:9]]
        print(ad, 'konuşma kelimesi', k, sum(k), '→ dk (110/dk):', round(sum(k) / 110, 1))
