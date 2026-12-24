# Siyer serisi – çalışma notları

Yeni sohbette kaldığımız yerden devam etmek için.

## Yöntem
- Konu sırası: Salih Suruç, "Peygamberimizin Hayatı" (sadece sıra; metni telifli, alıntı yok).
- Metin tamamen bizim. Kaynaklar: Kur'ân, sahih hadis (sadece kitap adı), İbn Hişâm (cilt/sayfa).
- Siyer haberleri "siyer rivayeti" diye belirtilir. Zayıf hadis yok; Nur-u Muhammedî rivayetleri alınmaz.
- Herkes İçin Siyer (Muhammed Emin Yıldırım – Bekir Develi) transkriptleri: sadece fikir ve örnek için, kelimesi kelimesine alınmaz. Transkriptler repoda yok; Mecit gerekirse yeniden yükler.
- Dersler kilitli; kod dosyaya yazılmaz. Üretim: `python3 araclar/siyer/yap_dersler.py KOD`

## Kaynak metin
- İbn Hişâm Arapça tam metin: OpenITI GitHub deposundaki "0218IbnHisham.SiraNabawiyya" dosyası
  (raw dosyadan indirilir; dosyada PageV01Pxxx = 1. cilt, sayfa xxx)

## Durum
- siyer-1: İbrâhim'in Duası – hazır
- siyer-2: Mekke'nin Dedeleri ve Zemzem – hazır
- siyer-3: Abdullah ve Adak (adak, kur'a, yüz deve, Âmine ile evlilik, vefat) – hazır; üretim: `python3 araclar/siyer/yap_dersler.py KOD siyer-3`

- siyer-4: Fil Vakası – hazır (İbn Hişâm 1/43-57; Kasvâ hadisi Buhârî)
- siyer-5: Doğum – hazır (Pazartesi: Müslim; isimler: Buhârî/Müslim; Süveybe, Ümmü Eymen)
- siyer-6: Halîme ve Benî Sa'd, şakk-ı sadr – hazır (Müslim; İbn Hişâm 1/160-166)

- siyer-7: Ebvâ'da Bir Kabir – hazır (İbn Hişâm 1/167-168; kabir ziyareti Müslim; Ümmü Eymen ve Medine evi İbn Sa'd). Halîme'nin Mekke'de kaybetmesi ve Habeşliler rivayeti alınmadı.

- siyer-8: Dedenin minderi, amcanın kucağı – hazır (İbn Hişâm 1/168-179; Ebû Tâlib beyti Buhârî)
- siyer-9: Şam yolu, Bahîrâ, el-Emîn – hazır (İbn Hişâm 1/179-183; Tirmizî rivayeti tenkitli, kullanılmadı)
- siyer-10: Ficâr ve Hılfu'l-Fudûl – hazır (İbn Hişâm 1/133-134, 184-186)
- siyer-11: Hz. Hatice – hazır (İbn Hişâm 1/187-190; fazilet hadisleri Buhârî/Müslim)
- siyer-12: Kâbe'nin tamiri, Hacerü'l-Esved – hazır (İbn Hişâm 1/192-197; izar ve Hicr Buhârî/Müslim)
- siyer-13: Hakkı arayanlar (dört hanîf, Zeyd b. Amr), sadık rüyalar, Hira'da inziva – hazır (İbn Hişâm 1/222-236; Zeyd hadisleri Buhârî 3826-3828, Saîd b. Zeyd 3862, vahyin başlangıcı Buhârî 3, selam veren taş Müslim). Veri: siyer_veri_13.py

## Sıradaki dersler
14. İlk vahiy (Buhârî Bed'ü'l-Vahy; Varaka'nın sahih haberi burada). 13. ders “Bir melek gelecek: Oku!” cümlesiyle buna bağlanıyor.

## Transkript 2'den kullanılacak fikirler (kendi cümlemizle)
- Cahiliye Mekke'si "vahşi" değil: ticaret merkezi, bilgili insanlar; Efendimiz bilen insanları ikna etti.
- Putperestlik masum başladı: yolculara Harem taşı götürme → taşlara saygı → Amr b. Luhay ve Hübel (İbn Hişâm 1/76-77 de aynı).
- Müşrik ateist değil: Allah'a inanıp yanına ortak koyan (telbiyedeki "illâ şerîken hüve lek").
- Hz. Hâcer: "Allah bizi zâyi etmez" (Buhârî).
- Zeyd b. Amr'ın duası ve oğlu Saîd.

## Ders 3'te alınmayanlar (bir daha sorulmasın)
- "Ben iki kurbanlığın oğluyum" sözü ve "Âdem'den Abdullah'a kadar hep nikâhlıların soyundan geldim" sözü: sağlam kabul edilmediği için alınmadı (Transkript 2'de geçiyor).
- Esedoğulları'ndan kadının "nur" ve Varaka ile ilgili ek rivayetleri: derse alınmadı, sadece ders içinde not düşüldü.
- Abdullah'ın vefat yeri/yolculuğu: İbn Hişâm'da yok (1/157 sadece "çok geçmeden öldü, Âmine hamileydi"); bu yüzden yazılmadı.
- Transkript 3'ten Fil Vakası, Ümmü Eymen, süt anneler, Şakk-ı sadr ve Mevlid ayrıntıları ilgili derslere saklandı (4, 5, 6).
- İbn Hişâm sayfaları OpenITI "Shamela0023833" dosyasından doğrulandı (PageV01Pxxx = o sayfanın başı).

## Hadis metni doğrulama
- Buhârî ve Müslim Arapça tam metin: github.com/fawazahmed0/hadith-api, editions/ara-bukhari.json ve ara-muslim.json (raw dosya indiriliyor)
