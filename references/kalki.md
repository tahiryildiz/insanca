# Kalkı ve çeviri kokusu

> Bu dosya Ayberk Demirkanat'ın [Metinoskop](https://github.com/ayberkdt/metinoskop) skill'inden uyarlandı (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/deed.tr). Kaynak bölümler: `references/sozcuk-birlesimleri.md` (Sözcüksel kalkı, İngilizce kaynaklı sözcüksel çekirdekler, Anlamı değiştiren kalkı), `references/turkce-ritim-ve-ceviri-kokusu.md` (Yerli alternatif üretimi ve geri çeviri testi), `references/zamansal-ankraj-ve-rapor-kipi.md` (Tamamlanmış raporlama, Raporda geniş zaman, Karşı örnekler). Bu sürümde değişiklik yapıldı: metin insanca'nın sesiyle yeniden yazıldı ve kısaltıldı, yazım insanca'ya uyduruldu (şapkasız, az noktalı virgül), bir müşteri sunumundan çıkan kalkılar eklendi, bölümler insanca'nın Süreç adımlarına ve § numaralarına bağlandı.

Bu dosyayı Süreç'in 4. adımında (çeviri testi), §16'yı işaretlediğinde ve geniş zaman kararı verirken (§53, §56) oku.


## Kalkı ne demek

Cümledeki bütün kelimeler Türkçe, dil bilgisi de kusursuz, ama altta İngilizce bir kelime seçimi duruyor. Buna kalkı diyoruz.

> an improvement was achieved → iyileşme elde edildi

Kelime kelime doğru. Ama Türkçe aynı şeyi çoğu zaman doğrudan söylüyor: "hata azaldı", "performans arttı". Sorun çevirinin doğruluğu değil, ilişkinin hangi kelimelerle kurulduğu.

Kalkı tek başına yapay zeka kanıtı değil. İnsanlar da kalkı yazıyor: 2014'teki "Hayalinin peşinden git" kampanyası ve 2015'teki bir buzlu çay reklamının "... aromasından geliyor" dış sesi insan elinden. Kalkıyı doğallık için düzelt, metnin kökeni hakkında hüküm verme.

Kalkının iki ağırlığı var:
- **Doğal olmayan kalkı:** Okur doğru anlamı çıkarıyor ama cümle çeviri gibi duruyor ("iyileşme elde edildi", "bu soruya dokunuyor").
- **Anlamı değiştiren kalkı:** Okur başka bir önerme anlıyor ("Bulgular X'i önermektedir": bulgular tavsiye etmiyor, bir çıkarımı destekliyor). Bu üslup değil anlam hatası, aşağıda ayrı bölümde.


## Ana soru ve geri çeviri testi

Şüpheli her cümlede şunu sor: **Anadili Türkçe olan biri İngilizce özgün cümleyi hiç görmeseydi bu ilişkiyi bu kelimelerle mi kurardı?**

Emin değilsen geri çeviri testini dene: Cümleyi kafanda İngilizceye çevir. İskelet neredeyse bire bir çıkıyorsa kalkı ihtimali yükseliyor.

> Yöntem yüksek bir hesaplama maliyetine sahiptir. → The method has a high computational cost.
> Yöntemin hesaplama maliyeti yüksek.

Test bir sezgi, karar değil. Bazı cümlelerin iskeleti iki dilde de aynı ve Türkçede tamamen doğal: "Rapor perşembe gönderildi." İngilizceye geri çevrilebiliyor diye doğal Türkçeyi bozma.


## Üç sınıf

Şüpheli her birleşim bu üç sınıftan birine giriyor. Karar birimi tek kelime değil, kelime ile tümleci, bağlam ve tür birlikte.

- **A, kesin kalkı.** Türkçede neredeyse hiç kurulmayan birleşimler: "karar gerçekleştirmek", "cevap sağlamak", "risk sergilemek", "artış deneyimlemek", "problemi adreslemek", "iyileşme elde etmek". Yapıyı baştan kur. Alıntı, kod, resmi ad ya da tanımlı terim içindeyse dokunma.
- **B, bakılacak çekirdek.** Yasak değil, inceleme tetikleyicisi: "sağlamak", "gerçekleştirmek", "yürütmek", "sunmak", "ortaya koymak", "sergilemek", "yakalamak", "mümkün kılmak", "olanak sağlamak", "çerçeve", "kampanya", bir de çerçeve adları ("bağlamında", "kapsamında", "açısından", "noktasında", "üzerinden", "doğrultusunda"; yığılması §17). Her birinde sor: Bu kelime burada Türkçenin seçimi mi, İngilizcenin varsayılan karşılığı mı?
- **C, alan terimi.** Yerleşik terim doğal görünsün diye değişmez: "referans çerçevesi", "deney yürütmek", "risk değerlendirmesi", "kovaryans matrisi", geliştirici kitlesinde "pipeline", "deploy" (bkz. `jargon.md`).

Karar sırası:
1. Resmi ya da teknik bir terim mi? Evetse koru.
2. Türkçede gerçekten yerleşik bir birleşim mi ("güvenliği sağlamak", "deney yürütmek")? Evetse koru.
3. İngilizce kaynak kolayca geri kuruluyor mu? Evetse kalkı ihtimali yükseliyor.
4. Türkçe aynı ilişkiyi doğrudan bir fiille kurabiliyor mu? Evetse o biçimi değerlendir.
5. Yeni biçim anlamı ya da iddianın gücünü değiştiriyor mu? Evetse yapma.

**Tek kelime yasaklanmaz.** "Sağlamak" yanlış değil, "çerçeve" yanlış değil. Bir regex'in gördüğü her "sağla" hata sayılmaz. Betiğin çeviri kalıbı listesi bu yüzden kelimeyi değil birleşimi arıyor.


## İngilizce çekirdekler

İngilizce düşünülerek yazılmış metinlerde bazı kelimeler tek bir Türkçe karşılığa çöküyor. Tablo çeviri sözlüğü değil, karar rehberi: "Riskli karşılık" sütunu yanlış demek değil, kendiliğinden kabul edilmesin demek.

| İngilizce | Riskli karşılık | Doğal Türkçe (bağlama göre) | Korunan kullanım |
|---|---|---|---|
| provide | sağlamak | Soyut nesnede adı fiile çevir: "iyileştirme sağladı" → "iyileştirdi", "cevap sağladı" → "cevap verdi". Yönü denetle: "operatöre görünürlük sağladı" cümlesinde operatör gören taraf, "operatörün görünürlüğünü artırdı" onu görülen yapıyor. | Güvenlik, erişim, finansman, bağlantı sağlamak |
| perform | gerçekleştirmek | "Analiz gerçekleştirmek" → "analiz etmek", "ölçüm gerçekleştirmek" → "ölçmek" (bkz. §51) | "Hayalini gerçekleştirmek" |
| conduct | yürütmek | "Hesaplama yürütmek" → "hesaplamak" | Araştırma, soruşturma, denetim, deney yürütmek |
| address | adreslemek | "Sorunu adreslemek" → "ele almak", "çözmek", "gidermek", "yanıtlamak" | Bilgisayarda "belleği adreslemek" |
| capture | yakalamak | "Model davranışı yakalıyor" → kanıtın gücüne göre "temsil ediyor", "yansıtıyor", "açıklıyor", "hesaba katıyor". "Temsil ediyor" ile "açıklıyor" aynı iddia değil. | Alanın kendisi kullanıyorsa |
| drive | yönlendirmek | "Bu etki sonucu yönlendiriyor" → "belirliyor", "etkiliyor", "artırıyor". Kaynak nedensellik kurmuyorsa "neden oluyor" yazma. | Gerçek yönlendirme |
| enable | mümkün kılmak, olanak sağlamak | "X sayesinde analiz daha hızlı yapılabiliyor", "yöntem daha yüksek derecelere izin veriyor" | Yasak değil, varsayılan olmasın |
| deliver | sunmak, teslim etmek | Sonuç bildiriyorsa ölçümü öne al: "yöntem %97 doğruluğa ulaştı" | Fiziksel teslim, hizmet sunumu |
| achieve | elde etmek | "%20 iyileşme elde edildi" → "hata %20 azaldı" | Başarı, sonuç, derece elde etmek |
| exhibit | sergilemek | "Risk sergilemek" → "risk taşımak", "hassasiyet sergilemek" → "duyarlı olmak" | Sergi, alanın yerleşik kullanımı |
| experience | deneyimlemek | "Artış deneyimledi" → "arttı", "hata deneyimledi" → "hata oluştu" | İnsan öznesiyle "yaşamak": "kullanıcı gecikme yaşadı" |
| have | sahip olmak | "Maliyete sahiptir" → "maliyeti yüksek", "üç katmana sahiptir" → "üç katmanlı" (bkz. §48, §51) | Gerçek mülkiyet ("iki fabrikaya sahip"), yetki ("yönetici yetkisine sahip olmalı") |
| leverage | kaldıraçlamak, leverage etmek | "Kullanmak", "yararlanmak" | Kullanıcının şirket jargonu |
| reveal, demonstrate | ortaya koymak | "Gösteriyor", "ölçüyor", "doğruluyor", iddianın gücünü koruyarak | Gerçekten ortaya çıkarma |
| account for | (tek karşılık yok) | "Varyansın %30'unu açıklıyor", "sürüklenmeyi hesaba katıyor", "toplamın yarısını oluşturuyor": anlamı çözmeden çevirme | |
| follow | peşinden gitmek | "Bu rapor geçen haftaki toplantının peşinden gidiyor" → "Bu raporda geçen haftaki toplantıda konuşulanları ele alıyoruz" | Gerçek takip |
| touch on | dokunmak | "Üç bölüm de bu soruya dokunuyor" → "Üç bölüm de bu soruyla ilgili" | Gerçek dokunma: "eline dokundu" |
| come from | -den gelmek | "Bu rakam müşteri anketinden geliyor" türü kaynak gösterme → "anketten alındı" | Yer değiştirme: "Ankara'dan geliyor" |
| close the gap | açığı kapatmak | "Bu açığı kapatmak için" → "eksiği gidermek için", "bu yüzden ... gerekiyor" | Muhasebede "açığı kapatmak" |
| teach (a model) | öğretmek | Yazılıma talimat veriliyorsa "söylüyoruz", "tanımlıyoruz", "kuruyoruz" | İnsana öğretmek |
| as | olarak | "Kaynak olarak gösterir" → "altında ... yazar". Üçten fazla "olarak" yığılmasın. | "Örnek olarak", "sonuç olarak" yerinde olduğunda |
| meet (the new) X | X ile tanışın | "Karşınızda X", "Yepyeni X", ya da doğrudan ürünün yaptığı iş | Markanın yerleşik sesi: küresel markaların Türkçe sayfalarında da sık |
| seamless(ly) | sorunsuz bir şekilde, kusursuzca, mükemmel entegrasyon | Zarfı at, sonucu yaz: "ek ayar istemeden bağlanıyor", "tek bir kamera gibi çalışıyor" | "Kesintisiz toplantılar" gibi ölçülebilir anlam |
| (just) a tap away | bir dokunuşunuz kadar uzak | "Tek dokunuşla ulaşın" | |
| get the most out of | en iyi şekilde yararlanın | "Nasıl kullanacağınızı görün", "daha iyi yararlanın" | |
| trusted by N | N kişi tarafından güvenilen | "N işletme bize güveniyor", "N kişinin tercih ettiği" | |
| join (millions, teams) | yüzlerce kuruluşa katılın | Somut sayıyla "500 milyonun üzerinde öğrenciye katıl", ya da "katıl"ı at | Gerçek üyelik: "kulübe katıl" |
| get (the app, Premium) | uygulamayı edinin | "İndirin", "Premium'a geçin" | Uygulama mağazası Türkçesinde yerleşik, düzeltmek zorunlu değil |
| unlock | kilidini açın | Neyin açıldığını yaz: "özel ürünlere erişin", "yaratıcılığınızı ortaya çıkarın" | Gerçek kilit, oyunda "seviye açmak" |
| experience (isim) | deneyim | Kaynakta varsa kalabilir; kaynakta yoksa ekleme ("istediğiniz yolculuk deneyimi" şişirme). Fiil olarak "deneyimleyin" yerine "görün", "deneyin", "keyfini çıkarın" | Kaynakta geçen "deneyim" |

**"Framework" ve "campaign".** "Referans çerçevesi", "kuramsal çerçeve" Türkçede yerleşik, korunur. Ama "hataları değerlendirmek için bir çerçeve" kendiliğinden yazılmasın: kavramı çöz ve "değerlendirme yöntemi", "ölçütler", "yaklaşım" yaz. "Reklam kampanyası", "bağış kampanyası" doğal; "doğrulama kampanyası başlatıldı" ise çoğu alanda "doğrulama testleri başladı" olur. Sorun kelime değil, kavramın yanlış alana taşınması.


## Profesyonel yerelleştirmeden: fikri yeniden kurmak

Küresel markaların Türkçe sayfaları (2019-2026, yaklaşık 500 İngilizce-Türkçe çift; bkz. `references/kaynaklar.md`) iki şeyi gösteriyor. Birincisi, profesyonel çeviri de kalkı yapıyor: "X ile tanışın", "deneyim", "keşfedin", "için tasarlandı" ve "bir üst seviyeye taşıyın" 2020'den beri bu sayfalarda var. Bu yüzden kalkı doğallık sorunudur, köken kanıtı değil. İkincisi, iyi çevirmen kelimeyi değil fikri taşıyor. Kelime oyunu birebir çevrilmiyor, Türkçede yeni bir oyunla kuruluyor:

| İngilizce | Türkçe yerelleştirme | Yapılan |
|---|---|---|
| Significant others. | Bir elmanın iki yarısı. | Deyimle yeniden kurulmuş |
| Turbo chargeable. | Şak diye şarj edin. | Yansımayla hız |
| High tech meets low light. | Işık mı az? Çok iyi. | "X meets Y" soru-cevaba dönmüş |
| Your inbox, in a nutshell | Gelen kutunuz, az ve öz | Deyim karşılığı |
| Change of plans? Not a problem. | Planlarınız mı değişti? Sorun değil. | Birebir doğal, olduğu gibi kalmış |
| Request now | Hemen çağır | Bağlamın fiili (taksi çağırmak) |

Yeniden yazarken aynı yolu izle: İngilizce oyunu taşımaya çalışma, Türkçede kendi oyununu kur ya da oyunu bırakıp düz söyle. Çevirmenin iddia ekleyip çıkarabildiğini de unutma ("all-new" → "dünyanın ilk", "Get started" → "Ücretsiz test edin"); bu olgu kilidine takılır.


## Anlamı değiştiren kalkılar

Bu kalkılar okura başka bir önerme veriyor. Bu yüzden **müdahale düzeyinden bağımsız düzelt**: hafif dokunuşta da, yalnız "dolguyu at" dendiğinde de. Aşağıdaki kelimelerin hepsinin doğru bir kullanımı da var, o kullanım korunur.

| Kalkı | Okurun anladığı | Kastedilen | Düzeltme | Doğru kullanım |
|---|---|---|---|---|
| "Bulgular X'in Y olduğunu önermektedir" (suggest) | Bulgular bir şey tavsiye ediyor | Bulgular bir çıkarımı destekliyor | "düşündürüyor", "Y olabileceğine işaret ediyor" | "Yazarlar yeni bir yöntem öneriyor" |
| "Yazarlar X'in Y olduğunu tartışıyor" (argue) | Konu tartışılıyor, fikir ayrılığı var | Yazarlar bir iddiayı savunuyor | "savunuyor", "öne sürüyor" | "Sonuçlar beşinci bölümde tartışıldı" |
| "Deney laboratuvarda yer aldı" (take place) | Deney bir şeyin içinde bulunuyor | Deney yapıldı | "yapıldı", "düzenlendi" | "Tabloda üç değişken yer alıyor", "çalışmada 40 gönüllü yer aldı" |
| "aktüel değerler" (actual) | Güncel değerler | Gerçekleşen değerler | "gerçek değerler", "gerçekleşen maliyet" | "aktüel konular" (güncel konular) |
| p değeri olan karşılaştırmada "önemli fark" (significant) | Büyük ya da önemli fark | İstatistiksel olarak anlamlı fark | "istatistiksel olarak anlamlı fark" | Test yoksa "önemli" bir değerlendirme, "anlamlı" yapılmaz |
| Tıp dışında "tedavi grubu" (treatment group) | Tedavi gören grup | Müdahale uygulanan grup | "deney grubu", "uygulama grubu" | Klinik çalışmada terim |
| "500 Hz örnekleme oranı" (sampling rate) | Örneklenen kesrin büyüklüğü | Saniyedeki örnek sayısı | "örnekleme frekansı" | "Nüfusun %5'i seçildi, örnekleme oranı %5" |
| "3 faktörü ile azalttı" (by a factor of 3) | Anlaşılmıyor ya da "üç etken" | Üçte birine indirdi | "üçte birine indirdi" | "risk faktörü" |

**Belirsizse seçme.** Hangi anlamın kastedildiği kaynaktan çıkmıyorsa kendin seçme, koru ya da sor. "Kuraklığın göçü artırdığı tartışılıyor" ya literatürde öne sürülmüş bir iddia ya da gündemdeki bir tartışma. "Bulgular ... önermektedir" ise belirsiz değil: bulgular tavsiye edemez.

**Düzeltirken iddianın gücünü koru.** "Suggest" bir çıkarım, "düşündürüyor" olur, "gösteriyor" olmaz. "3 faktörü ile azalttı" → "üçte birine indirdi" aynı niceliği söylüyor, "%67 azalttı" yazmak yeni sayı türetmek (olgu kilidi).


## İki yapısal alternatif kur

Çeviri kokusu bulduğunda kelime değiştirmekle yetinme. Yapısı farklı en az iki Türkçe seçenek kur, sonra anlamı, vurguyu ve türü en iyi koruyanı seç. Eş anlamlı kelimeyle değiştirmek alternatif sayılmıyor.

> Kaynak: Bu durum, sistemin performansı üzerinde önemli bir etkiye sahiptir.
> A: Bu durum sistem performansını etkiliyor.
> B: Sistem performansı bu koşulda değişiyor.

A "bu durum"u özne tutuyor, B performansı konu yapıyor. Kaynaktaki "önemli" dayanaksızsa ikisi de onu taşımıyor. Kaynak etkiyi ölçmüşse ölçümü yaz.


## Dört uyarı

- **Kalkıyı kaldırırken yeni kalkı üretme.** "Hata oranında iyileşme elde edildi" cümlesi "hata oranı iyileşti" ile değil "hata oranı azaldı" ile çözülüyor: hata oranı iyileşmez, azalır. Yeni birleşimi de aynı testten geçir.
- **Daha doğal fiil, daha güçlü iddia olmasın.** Kaynak desteklemiyorsa "ilişkili" → "etkiliyor", "düşündürüyor" → "gösteriyor", "destekliyor" → "kanıtlıyor" dönüşümleri yasak. Bu olgu kilidinin kelime düzeyindeki hali.
- **Yerleşik Türkçeyi kalkı sanma.** Bazı İngilizce kökenli kullanımlar Türkçeye yerleşti ve okura doğru önermeyi iletiyor: "sonuçlar tartışıldı", "hipotezi desteklemek", "rol oynamak", "yaş kontrol edildiğinde". Ölçüt köken değil, okurun cümleden hangi önermeyi çıkardığı.
- **Eşdizim düzeltmesini önem şişirmesiyle karıştırma.** "Proje bütçeye 40 bin TL katkı sağladı" doğal bir eşdizim. "Çalışma literatüre önemli katkı sağlamaktadır" cümlesinin sorunu eşdizim değil, dayanaksız önem (§1).


## Geniş zamanın sınırı (§53, §56)

Geniş zaman bir şeyin genel, tipik ya da kalıcı olduğunu söylüyor. Bitmiş, tek seferlik bir işi geniş zamanla anlatınca onu genel bir özellik gibi gösteriyorsun.

> Bu çalışma üç veri kümesini inceler. Ardından modelleri karşılaştırır.
> Çalışmada üç veri kümesi incelendi, ardından modeller karşılaştırıldı.

İki test:
- **Kılavuz testi.** Bu cümle bir kullanım kılavuzuna ya da ürün belgesine konsa yerinde durur mu? Duruyorsa ve metin aslında bitmiş bir işi anlatıyorsa buna kılavuz kokusu de, geçmişe al.
- **Bitmiş iş testi.** Olay gerçekten oldu mu, metin o oluşu mu anlatıyor, cümle bu çalışmaya, bu teste, bu döneme mi bağlı? Üçü de evetse geçmiş zaman daha doğru.

Şunlar geniş zamanla kalıyor, geçmişe çevirme:
- Algoritma ve ürünün kendi davranışı: "Filtre önce tahmini üretir, ölçüm gelince durumu günceller." "Denetleyici geçersiz komutu `E-41` koduyla reddeder."
- Genel bilimsel ilişki: "Sıcaklık arttıkça direnç artar."
- Tekrar kullanılan prosedür: "Bakımdan önce şalter kapatılır."
- Normatif kural: "Yönetmelik verilerin izinsiz aktarılmasını yasaklar."
- Yinelenen takvim: "Başvurular her yıl 15 Ekim'de kapanır." Açık tarih tek başına geçmiş zaman gerektirmiyor.
- Belge göndermesi: "Bölüm 3 yöntemi tanımlar."
- Slogan, reklam başlığı ve kampanya adı: "Kalebodur, seramik budur", "Opet'se fark eder". Sloganın omurgası geniş zaman.

Tersi de geçerli: Paragraf bir algoritmayı tanımlıyorsa "Algoritma matrisi güncelledi" cümlesi "günceller"den daha iyi değil, daha kötü.

§56'nın kof "olur"u bunlardan ayrı bir dert: Okura dönük bir açıklamada özneyi ve eylemi silen genel doğru pozu ("Pro'da ücretsiz olur"). Yukarıdaki korunan kullanımların hiçbiri o kalıba girmiyor.
