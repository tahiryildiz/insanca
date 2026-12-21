# Modül: Sunum

Bu modül slayt başlığı, slayt maddeleri, tablo ve grafik etiketleri ile konuşmacı notu için. Konusu sunum metninin Türkçe konuşan bir insanın ağzından çıkmış gibi okunması. Sunumun kurgusu ve görsel tasarımı bu modülün işi değil.

Sunum metni çeviri kokusuna en açık tür. Kısa satırlarda betiğin kelime ve sayı ölçümleri az şey yakalıyor, satırlar bağlamından kopuk okunuyor ve İngilizce kalıplar ("follow", "touch on", "come from") en çok burada sızıyor. Bu modül, betiğin üç turda temiz rapor verdiği halde 55 çeviri kokan cümle taşıyan bir müşteri sunumundan çıkan derslere dayanıyor. Kurallar ayrıca 18 Türkçe konferans sunumu ve üç kurum belgesiyle (bir bakanlık, bir şirketin yatırımcı sunumu, bir üniversite ders notu) sınandı. Ayrıntı: `references/kaynaklar.md`.

Önce oku: §16 çeviri kokusu, §25 başlık yazımı, §28 anons, `references/kalki.md`.


## İz sayılmayanlar (Türkçe sunumlarda olağan)

- **Her kelimesi büyük başlık.** TDK alt başlıkta buna izin veriyor; kurum ve konferans sunumlarının neredeyse hepsi böyle ya da tamamen büyük harfle yazılmış ("Dünyanın En Büyük Ekonomileri"). İnsanlar bağlaç ve edatı küçük bırakıyor: "Herkes için Devops", "Gelir ve Kar Üzerinden Alınan Vergiler".
- **Etiket başlık.** "Giriş", "Avantajlar", "Öne Çıkanlar", "Tarihçe". İnsan sunumları bunlarla dolu. Daha iyi olabilir (bkz. Doğal kuruluş), ama iz değil.
- **İsim öbeği madde.** Kurum sunumlarında olağan biçim: "Emeklilik yaşının kademeli olarak 65'e çıkarılması", "... sağlanmıştır". Konuşma ve eğitim sunumlarında emir ("Bildirimleri kapatın") ve "-mak" maddesi ("Veriyi süzmemek") de yaygın.
- **Gündem slaytı.** "Gündem", "Akış", "Sunum Planı", "Bugün Konuşacaklarımız".
- **Kapanış.** "Teşekkürler", "Dinlediğiniz için teşekkürler", "TEŞEKKÜRLER, SORULAR?", "Soru ve Cevap".
- **Tamamen büyük harfli bölüm ayracı** ("DIŞ TİCARET ve ÖDEMELER DENGESİ") ve terimin ardından parantez içinde İngilizcesi ("Sürekli Tümleşim (Continuous Integration)"), dinleyici terimi bilmiyorsa.


## Bu türde yapay zeka nasıl iz bırakıyor

- **Çeviri fiilleri.** "Bu bölüm geçen çeyreğin peşinden gidiyor" (follow), "Üç bölüm de bu soruya dokunuyor" (touch on), "Bu rakam anketten geliyor" (come from), "Bu açığı kapatmak için" (close the gap). Sunumda her satır kısa ve bağlamsız olduğu için bunlar daha çok batıyor.
- **"Olarak" yığılması.** "Kaynak olarak", "taslak olarak", "örnek olarak" aynı slaytta.
- **Her kelimesi büyük başlıkta bağlaç ve edatın da büyük yazılması.** "Gelir Ve Gider", "Herkes İçin Devops" (§25). İnsan sunumlarında bu neredeyse hiç yok.
- **Öznesi kaybolmuş madde.** "Hataların raporu hazırlarken fark edilmesi", "Hatalar raporu hazırlarken fark edilsin": Raporu kim hazırlıyor? Adlaştırmanın kendisi değil, eylemi kimin yaptığının belirsizliği iz.
- **Açıklanmamış jargon.** Dinleyicinin bilmediği ürün ve teknik adlar: "Gem", "model sağlayıcısı", "RAG".
- **Dinleyicinin sormadığı soruya cevap.** Kimsenin dile getirmediği bir itirazı önceden savunan satır. Kaynakta o itiraz yoksa sil.
- **Düşük güven:** "Temel Çıkarımlar", "Bir Bakışta", "Derinlemesine Bakış", "Neden Önemli?" başlıkları; emoji madde işaretleri; her slaytta "Başlık: alt başlık" düzeni. Tek başına değil, kümelenince bak.


## Doğal Türkçe kuruluş

- **Mesaj taşıyan başlık iyi bir seçenek.** "Sonuçlar" yerine "Siparişlerin yarısı akşam altıdan sonra geliyor" (sayı kaynakta varsa). İnsan sunumlarında da var: Bir yatırımcı sunumunda üstte her kelimesi büyük etiket, altında cümle düzeninde mesaj ("Finansal borç 20 M USD altına düştü"). Başlıkları sırayla okuyan biri sunumun hikayesini anlamalı.
- **Madde biçimi tutarlı.** Bir slayttaki maddeler ya hepsi yüklemli ya hepsi isim öbeği. Konuşma ve eğitim sunumunda yüklemli kısa cümle çoğu zaman daha doğal; kurum sunumunda isim öbeği de doğru.
- **Bir slayt, bir fikir.**
- **Tablo hücresi ve grafik etiketi de cümle kadar denetlenir.**
- **Jargonu ilk geçtiği yerde aç**, ya da kitlenin kelimesiyle değiştir (bkz. `references/jargon.md`).
- **Konuşmacı notu konuşma dili.** Sesli okunacak metin: kısa cümle, okura dönük, slayttaki metni tekrar etmeyen.
- **Açılış somut.** Gündem slaytı doğal; ama ilk konuşma cümlesi "Bu sunumda ... konuşacağız" yerine dinleyicinin tanıdığı bir sahne ya da soru olabilir.


## Satır satır çeviri testi

Sunumda Süreç'in 4. adımı (çeviri testi) her satıra uygulanıyor: başlık, madde, tablo hücresi, grafik etiketi, konuşmacı notu. Her satır için tek soru: Bu sunumu yapan kişi bunu ağzıyla böyle söyler mi? Söylemiyorsa kelimeyi değil düşünceyi baştan kur.

> Çeviri kokan: Üç Hedefin İkisi Bu Soruya Dokunuyor
> Doğal: Üç Hedefin İkisi Bu Soruyla İlgili

> Çeviri kokan: Bu açığı kapatmak için stok verisi lazım.
> Doğal: Bu yüzden stok verisini de sisteme bağlamamız gerekiyor.

Teslimde değişen satırları önce ve sonra halleriyle listele; sunumda bu liste uzun çıkabilir, kısaltma.


## Dokunulmazlar

Sayılar, tarihler, kişi ve kurum adları, alıntılar, grafik değerleri, kaynak notları, logo ve marka adları, sunumun başlık yazım düzeni (her kelimesi büyük ya da cümle düzeni, tutarlı olduğu sürece). Sunum bir kuruma hazırlanıyorsa onun kendi terimleri ve madde biçimi olduğu gibi kalır.


## Ölçü

Betik noktalaması olmayan kısa satırları (başlık, madde, hücre) ritim ölçümünden ayırıyor ama çeviri kalıbı, ek uyumu ve olgu kilidi denetimine katıyor. Sunumda ritim ölçümü bu yüzden çoğu zaman çıkmıyor; bu metnin temiz olduğu anlamına gelmiyor. "Betik temiz rapor verdi diye metin bitmiş sayılmaz" kuralı (SKILL.md, Sayısal Denetim) en çok bu türde geçerli.
