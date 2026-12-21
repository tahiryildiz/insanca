# Metin tanımları

> Bu dosya MesutARIDORU'nun [İnsanlık öldü mü?](https://github.com/MesutARIDORU/insanlik-oldu-mu) skill'indeki `references/genres.md` dosyasından uyarlandı (MIT lisansı). Kalıp kodları insanca'nın § numaralarına ve akış kurallarına çevrildi. SKILL.md'deki Sicil Ayarı tablosu her türün özetini verir; ayrıntı burada.

Her metin türünün kendi doğru dili var. Şiirde dize kırılması yazarın kararıdır. Teknik şartnamede "-malıdır" gerekliliği bildirir, kurumsal e-postadaki selamlama da nezaket gereği orada durur. Bunları yapay zeka izi sanıp düzeltmek metni bozar. Bu dosya her tür için şunları söyler:
- Türü nereden tanırsın?
- Neye dokunmazsın?
- O türde yapay zeka nasıl iz bırakır?
- Hangi dille yazarsın?

`scripts/olcum.py --profile` yüzeydeki ipuçlarından bir tahmin verir. Tahmin bir ipucudur. Metni okuyup son kararı sen verirsin. Bir metin iki türün arasındaysa (örneğin LinkedIn'de paylaşılan bir şirket duyurusu) asıl okura göre karar ver ve tanımda ikisini de söyle: "Sosyal medya dili · kurumsal duyuru".

**Alan** (sektör), metnin konusu olan iş kolu: yazılım, finans, sağlık, hukuk, eğitim, kamu, perakende, insan kaynakları. Alan, okuru, hassas bilgileri ve terimleri belirler. Her alanın rehberi `alanlar.md`, terim tabloları `jargon.md` dosyasında. Edebi metinde alan "edebiyat"tır.

---

## Şiir dili

**Tanıma:** Kısa dizeler, satır sonunda noktalama yok ya da seyrek, kıtalar, ses tekrarı ve uyak.

**Dokunma:** Dize kırılmaları, kıta düzeni, uyak, ölçü, noktalama tercihleri, devrik söz dizimi. Bunlar şiirin kendisidir.

**Yapay zeka izi:**
- Soyut adlarla kurulmuş imgeler: "sessizliğin dansı", "zamanın nehri", "umudun ışığı".
- Her kıtanın bir teselliyle bitmesi ("yeniden doğdum her nefeste").
- Zorlama uyak için anlamı bükmek.
- "Fısıltı, yankı, eşik, sonsuzluk, derinlik" kelime kümesi.
- Her dizenin aynı uzunlukta olması.

**Yazım dili:** Varsayılan mod **teşhis**. Kullanıcı açıkça istemedikçe şiiri yeniden yazma. İzleri göster, dizeye dokunmadan nedenini söyle. Kullanıcı düzeltme isterse hafif dokunuşla yalnızca işaretli dizeyi değiştir. Soyut imgenin yerine somut bir nesne koymayı öner ama nesneyi uydurma, kullanıcıya sor. Akış kuralları (`akis-kurallari.md`) şiirde geçerli değildir.

## Edebi anlatı dili

**Tanıma:** Öykü, roman, anı. Diyalog, konuşma çizgisi, geçmiş zamanlı anlatı, karakter adları, sahne.

**Dokunma:** Karakterin sesi ve sicili, diyalog düzeni ve satır başı konuşma çizgisi, yazarın bilinçli devrikleri, anlatıcının kişisi ve zamanı.

**Yapay zeka izi:** Duyguyu adıyla söylemek ("içini bir huzursuzluk kapladı"), aynı anda iki zıt duygu, her sahnenin bir sonuç cümlesiyle bitmesi, "dedi" kalıbının tekdüzeliği (bkz. `kaliplar/iletisim-dolgu-kurgu.md` §41).

**Yazım dili:** Anlatı kuralları (akış kuralı 9, 11, 12, 19, 20, 21, 22, 24) burada işin çoğunu görür. Satır başındaki konuşma çizgisi (—) TDK'nin tanımladığı işarettir, kalır (bkz. §22). Duyguyu bedenle gösterirken (akış kuralı 9) kaynakta olmayan bir beden ya da sahne ayrıntısı eklediysen teslimde "eklenen ayrıntı" diye ayrıca belirt ki yazar istemezse geri alsın. Olay örgüsüne, karakterin kararlarına ve sona dokunma.

## Deneme ve köşe yazısı dili

**Tanıma:** Birinci kişiden görüş, tartışma, okura soru, gündelik örnekler.

**Dokunma:** Yazarın görüşü ve tezi, ironisi, kişisel örnekleri.

**Yapay zeka izi:** Her paragrafın vecizeyle bitmesi, "X değil, Y" iskeleti, "asıl mesele" anonsları, iki taraflı ve kimseyi kızdırmayan sonuç.

**Yazım dili:** Ses yazarda varsa güçlendir, yoksa uydurma. Okurla konuşma (kural 7), tavır sözcükleri (kural 25) ve devrik vurgu (kural 6) bu türde yerindedir.

## Kişisel yazı dili

**Tanıma:** Blog, gezi yazısı, kişisel paylaşım. Birinci tekil kişi ("gittim, düşündüm"), yaşanmış an.

**Dokunma:** Yazarın yaşadığı her ayrıntı, kendi kelimeleri, şakaları.

**Yapay zeka izi:** Broşür dili ("büyüleyici bir deneyim", "sizi bekliyor"), klişe giriş ve kapanış, yaşanmamış genellemeler.

**Yazım dili:** Somut olan yazarın deneyimidir. Deneyim metinde yoksa uydurma, yer tutucu bırak ya da sor. Sohbet tonu serbesttir ama argo serpiştirme (§45).

## Kurumsal yazışma dili

**Tanıma:** E-posta, duyuru, bilgilendirme yazısı. Selamlama ("Merhaba", "Sayın"), kapanış ("Saygılarımla", "İyi çalışmalar"), kurumun "biz" ağzından okura "siz" diye seslenmesi.

**Dokunma:** Selamlama ve kapanış biçimi (kurum kültürüdür), ad ve unvanlar, tarih, tutar, ekler, istenen eylem.

**Yapay zeka izi:**
- "Umarım bu e-posta sizi iyi bulur". İngilizceden birebir çeviri, Türkçe yazışmada kullanılmaz.
- "Konuyla ilgili olarak sizinle iletişime geçmek istedim" gibi amaca gelmeyen giriş.
- "Herhangi bir sorunuz olursa çekinmeden iletişime geçin" kalıbı.
- Duyuruda klişe giriş ("Günümüzün hızla değişen dünyasında") ve slogan kapanış.

**Yazım dili:** İlk cümle amacı söyler. İstenen eylem ve son tarih tek ve açık bir cümlede durur. Sicil kurumun sicilidir. Ekip içi yazışmada "Merhaba" ve "deadline" doğaldır, müşteriye giden yazıda "Sayın" ve "son tarih" tercih edilir (bkz. `jargon.md`). Deyim ve devrik cümle kullanma.

**Modül:** E-posta için ayrıntılı rehber (şablon çevirileri, konu satırı, soğuk e-posta, hatırlatma): `references/moduller/e-posta.md`.

## Teknik şartname dili

**Tanıma:** Numaralı maddeler, "-malıdır, -melidir, -ecektir" gereklilik kipi, ölçü birimleri, "en az, en fazla", sistem ve modül adları.

**Dokunma:** Gereklilik kipi. "-malıdır" burada bir yükümlülüğü, "-ebilir" bir seçeneği bildirir ve ikisi birbirine çevrilemez. Ayrıca madde numaraları, sayılar, birimler, standart adları (AES-256, ISO 27001) ve tanımlı terimler.

**Yapay zeka izi:** Sınanamayan sıfatlar: "kullanıcı dostu", "sorunsuz", "kapsamlı", "uygun formatlarda", "yüksek performanslı". "Olanak tanıyacaktır" gibi süslü yüklemler. Bir maddeye iki gereklilik sıkıştırmak.

**Yazım dili:** Her madde tek ve sınanabilir bir gereklilik söyler. Belirsiz sıfatı kaldır ve yerine ölçüt koy. Ölçüt metinde yoksa uydurma, yer tutucu bırak: "Raporlama modülü [hangi biçimler: PDF, CSV?] biçiminde dışa aktarabilmelidir." Akış kuralları, ikileme, deyim ve devrik cümle kullanılmaz. Burada aynı ekle biten cümleler (§13) iz sayılmaz, türün gereğidir.

## Teknik doküman dili

**Tanıma:** Kurulum rehberi, README, API belgesi, kullanım kılavuzu. Başlıklar, kod blokları, komutlar, okura emir kipiyle yol gösterme ("yükleyin, çalıştırın").

**Dokunma:** Kod, komut, dosya yolu, parametre, arayüz etiketi, sürüm numarası. Bunlar harfi harfine kalır.

**Yapay zeka izi:** "Bu kapsamlı rehberde...", "Hadi başlayalım!", başlıklarda emoji, aşırı çeviri terimler ("konuşlandırma", "çekme isteği", bkz. `jargon.md`), aynı kavrama üç ad.

**Yazım dili:** Adım adım, kısa emir ve tek gerekçe (kural 15). Her adım bir iş. Terimler belge boyunca aynı kalır. Hedef okur geliştiriciyse yerleşik İngilizce terimler kalır.

## Akademik dil

**Tanıma:** Kaynak gösterimi, "bu çalışmada", yöntem, bulgular, edilgen çatı, "-maktadır".

**Dokunma:** "-maktadır", edilgen çatı, terimler, kaynak gösterimi, istatistik ve tablo atıfları.

**Yapay zeka izi:** Önem şişirmesi ("kritik bir rol oynamaktadır"), yapay zeka kelime kümesi (§8), belirsiz otorite (§4), şablon "zorluklar ve gelecek" paragrafı (§5).

**Yazım dili:** Varsayılan mod **hafif dokunuş**. Sicili koru, yalnız şişirmeyi ve dolguyu al. Kaynağı belli olmayan iddiayı uydurma bir kaynakla destekleme, kullanıcıya sor.

## Hukuki dil

**Tanıma:** "İşbu", "taraflar", madde numaraları, "yükümlüdür", kanun ve yönetmelik adları.

**Dokunma:** Hukuki terimler, kalıplaşmış ifadeler, madde yapısı, tanımlı terimlerin büyük harfi. Anlamı değiştirebilecek her şey.

**Yapay zeka izi:** Hukuki metne karışmış pazarlama ve broşür dili, gereksiz tekrar, belirsiz atıflar.

**Yazım dili:** Varsayılan mod **teşhis ya da hafif dokunuş**. Önerilerini cümle cümle listele, metni kendin değiştirmeden önce kullanıcıya sor. Hukuki sonucu olan bir değişikliği asla sessizce yapma.

## Haber dili

**Tanıma:** Yer ve kaynak girişi ("İSTANBUL (Haber Merkezi) –"), aktarım fiilleri ("açıkladı, bildirildi"), kurum adları, sayılar.

**Dokunma:** Alıntılar, kaynak adları, sayılar, tarih ve yer.

**Yapay zeka izi:** Yorum ve övgü sızması ("projenin kente büyük değer katacağı"), broşür dili, belirsiz otorite.

**Yazım dili:** Yansız ses. En önemli bilgi ilk cümlede. Birinci kişi ve okura seslenme yoktur.

## Pazarlama dili

**Tanıma:** Kampanya, indirim, satış çağrısı, ünlem, okura emir ("keşfedin, kaçırmayın").

**Dokunma:** Ürünün gerçek özellikleri, fiyat, tarih, koşullar, marka adları.

**Yapay zeka izi:** Broşür dili (§2: eşsiz, benzersiz, büyüleyici), içi boş sıfat yığını, her cümlede ünlem.

**Yazım dili:** Satış çağrısı bu türde meşrudur, çıkarma. Ama boş sıfatların yerine ürünün gerçek bir özelliğini koy. Özellik metinde yoksa uydurma, yer tutucu bırak.

**Modül:** Landing page, ürün sayfası ve fiyat sayfası için bölüm bölüm izler, rakip testi ve sen/siz kararı: `references/moduller/landing-page.md`.

## Sosyal medya dili

**Tanıma:** LinkedIn, X, Instagram gönderisi. Emoji, etiket, takipçiye soru ("Peki siz?"), kısa paragraflar.

**Dokunma:** Yazarın kendi emoji ve etiket alışkanlığı, marka adları.

**Yapay zeka izi:** "Heyecan verici bir duyurumuz var!", soru sorup kendi cevaplama (§27), "X değil, Y" (§9), slogan kapanış ve her gönderinin aynı soruyla bitmesi (§30).

**Yazım dili:** Kısa, kişisel, tek fikir. Kitle karmaşıksa ekip jargonunu Türkçeleştir (bkz. `jargon.md`).

**Modül:** Platformların kesme noktası, ilk satır ve kapanış için: `references/moduller/sosyal-medya.md`.

## Duyuru ve sürüm notu dili

**Tanıma:** Bir ürünün, uygulamanın ya da projenin yenilik duyurusu: "Güncelleme:", "Yeni:", "Artık ...", sürüm numarası, değişiklik listesi. Sosyal medyada, e-postada, README'de ya da uygulama mağazasının "Yenilikler" bölümünde çıkıyor.

**Dokunma:** Sürüm numarası, tarih, sayılar, özellik ve ayar adları, kırıcı değişiklik uyarısı.

**Yapay zeka izi:** Bilgisi geciken anons ("Heyecan verici bir haberimiz var! 🚀" ve haber üç satır sonra), boş sıfat ("çok daha güçlü, daha akıllı, daha hızlı"), "deneyiminizi bir üst seviyeye taşıyoruz", "sizlerden gelen geri bildirimler doğrultusunda" girizgahı, her maddenin emoji ve kalın etiketle açılması.

**Yazım dili:** İlk cümlede ne değiştiği, ardından okurun bundan sonra neyi farklı yapacağı ya da göreceği ("türünü söylemezseniz önce 'Nasıl bir metin?' diye soruyor"). Değişikliğin kanıtı ya da sayısı kaynaktaysa onu yaz, yoksa iddiayı büyütme. Ürünün kendi sesini koru: Yazar birinci tekil konuşuyorsa ("hazırladım") duyuru da öyle konuşur. Bir şey değiştiyse önce yeni durumu, sonra eskisini yaz ("1 Eylül'den itibaren hafta sonu da açığız; şimdiye kadar yalnız hafta içi açıktık"). Değişiklik okuru etkiliyorsa kimi etkilediği, ne zaman başladığı ve okurun bir şey yapması gerekip gerekmediği duyuruda olsun; bunlardan biri kaynakta yoksa uydurma, eksik olduğunu kullanıcıya söyle. Başlık ya da ilk satır tek başına okunduğunda neyin değiştiğini anlatsın ("Çalışma saatlerimiz değişiyor" değil, "Hafta sonu da açığız"). Davranışı abartma: Bir özellik yalnız belli bir durumda çalışıyorsa ("tür belli değilse soruyor") duyuru "her seferinde" demesin, okur beklediği yerde göremeyince güveni sarsılır. İnsan duyurularında anons açılışı ancak bilgi hemen arkasından geliyorsa doğal ("📢 Mutlu edecek bir haberimiz var" ve sonraki satırda haberin kendisi; bkz. `references/moduller/sosyal-medya.md`).

## Sunum dili

**Tanıma:** Slayt başlıkları, kısa maddeler, tablo hücreleri, konuşmacı notu; çoğu satır noktasız ve yüklemsiz.

**Dokunma:** Sayılar, tarihler, kişi ve kurum adları, grafik değerleri, kaynak notları, kurumun kendi terimleri.

**Yapay zeka izi:** Çeviri fiilleri ("peşinden gidiyor", "dokunuyor"), her kelimesi büyük başlıkta bağlaç ve edatın da büyük yazılması (§25), öznesi belirsiz madde, açıklanmamış jargon. Her kelimesi büyük başlık, etiket başlık, gündem slaytı ve kurum sunumunda isim öbeği madde iz değil.

**Yazım dili:** Mesaj taşıyan başlık iyi bir seçenek. Maddeler tutarlı biçimde. Konuşmacı notu konuşma dili. Çeviri testi her satıra, hücreye ve nota uygulanır.

**Modül:** `references/moduller/sunum.md`.
