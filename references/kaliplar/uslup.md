# Üslup kalıpları (§22-§32)

Bu dosya SKILL.md'deki Kalıp Dizini'nin ayrıntısıdır. Kalıp numaraları SKILL.md ile aynıdır; "bkz. §n" göndermeleri bu numaralara gider. "Sonra" örneklerindeki rakam, kurum ve sahneler gösterim içindir; gerçek işte kaynakta yoksa uydurma (SKILL.md, Görevin, madde 5).


### 22. Uzun Tire (—): Tamamen Kaldır

**Kural:** Nihai metinde uzun tire (—) ve orta tire (–) bulunmaz. Türkçe yazım geleneğinde uzun tire zaten neredeyse hiç kullanılmadığı için İngilizceden de güçlü bir yapay zeka imzasıdır; bunu tercih değil, kesin kural olarak uygula. Her birini sırasıyla şunlardan biriyle değiştir: nokta (yeni cümle), virgül (kısa ara), iki nokta (açıklama), parantez (gerçek bir ara söz) veya cümleyi yeniden kur. Boşluklu tireleri (` — `) ve çift kısa çizgiyi (` -- `) de yakala.

**Tek istisna: konuşma çizgisi.** Öykü, roman ve anıda satır başına alınmış konuşmayı gösteren çizgi TDK'nin tanımladığı bir işarettir, yapay zeka izi değildir. Ona dokunma, diyaloğu tırnağa da çevirme. Kural yalnız düzyazının içindeki, ara söz ya da vurgu için kullanılan tireye uygulanır. `scripts/olcum.py` satır başı konuşma çizgisini saymaz, ayrıca "konuşma satırı" olarak raporlar.

> — Yine mi geç kaldın? diye sordu annesi. ← kalır
> Kapıyı açtı — içerisi karanlıktı. ← düzelir: "Kapıyı açtı, içerisi karanlıktı."

**Önemli:** Tireyi kaldırırken cümlenin iki vuruşlu ritmini de boz. Tirenin yerine noktalı virgül koyup aynı "iddia — dramatik ek" kalıbını korumak teli gizlemez, taşır. Noktalı virgül bolluğu da başlı başına şüphe çeker.

**Önce:**
> Uygulama ücretsiz — en azından şimdilik. Kullanıcılar — özellikle yeni başlayanlar — bu modeli seviyor.

**Sonra:**
> Uygulama ücretsiz, en azından şimdilik. Bu modeli en çok yeni başlayanlar seviyor.

Nihai metni teslim etmeden önce `—` ve `–` için tara. Satır başı konuşma çizgisi dışında tek bir tane bile varsa taslak bitmemiştir.


### 23. Kalın Vurgu Bolluğu

**Sorun:** Yapay zeka mekanik biçimde ifade kalınlaştırır; vurgu enflasyona uğrar ve hiçbir şey vurgulu kalmaz.

**Önce:**
> Sistem **OKR (Hedefler ve Anahtar Sonuçlar)**, **KPI (Anahtar Performans Göstergeleri)** ve **İş Modeli Kanvası** gibi araçları bir araya getirir.

**Sonra:**
> Sistem OKR, KPI ve İş Modeli Kanvası gibi araçları bir araya getirir.


### 24. Gereksiz Maddeleme ve Kalın Başlık + İki Nokta Listeleri

**Sorun:** İki biçimi var. (a) Her maddesi kalın bir etiketle açılıp iki noktayla devam eden listeler. (b) Düz yazı olarak anlatılması gereken bir fikrin ortada hiçbir sıralama yokken madde işaretlerine bölünmesi. Türkçe okur toplulukları yapay zeka metnini "liste halinde internet bilgi derlemesi" görünümünden tanıyor. Liste, gerçekten sıralanabilir öğeler için; akıl yürütme için değil.

**Önce:**
> - **Kullanıcı Deneyimi:** Kullanıcı deneyimi yeni arayüzle önemli ölçüde iyileştirildi.
> - **Performans:** Performans, optimize edilen algoritmalarla artırıldı.
> - **Güvenlik:** Güvenlik, uçtan uca şifrelemeyle güçlendirildi.

**Sonra:**
> Güncellemeyle arayüz yenilendi, sayfalar daha hızlı açılıyor ve mesajlaşma artık uçtan uca şifreli.


### 25. Başlıkta Bağlaç ve Edatın Büyük Yazılması

**Sorun:** Her kelimesi büyük başlığın kendisi iz değil: TDK alt başlıkta kelimelerin ilk harfinin büyük yazılmasına izin veriyor; Türk reklamlarında kampanya adlarının çoğu, slogan ve başlıkların üçte biri, kurum ve konferans sunumlarının neredeyse hepsi böyle yazılıyor (bkz. `references/kaynaklar.md`, korpus ölçümü). İnsanlar bu düzende bağlaç ve edatı küçük bırakıyor: "Herkes için Devops", "Gelir ve Kar Üzerinden Alınan Vergiler". Yapay zeka İngilizce title case alışkanlığıyla "ve", "ile", "için", "de", "mi" sözcüklerini de büyütüyor. İkinci iz aynı metinde iki düzenin karışması: bir başlık cümle düzeninde, öbürü her kelimesi büyük. Düzyazı başlığında (blog, makale ara başlığı) cümle düzeni daha doğal; ama yazarın tutarlı tercihine dokunma.

**Önce:**
> ## Dijital Pazarlamada Yapay Zekanın Yükselişi Ve Geleceği

**Sonra:**
> ## Dijital pazarlamada yapay zekanın yükselişi

Ya da her kelimesi büyük düzen korunacaksa: "Dijital Pazarlamada Yapay Zekanın Yükselişi ve Geleceği".


### 26. Emoji

**Sorun:** Başlıkları ve maddeleri süsleyen emojiler.

**Önce:**
> 🚀 **Lansman:** Ürün eylülde çıkıyor
> 💡 **İçgörü:** Kullanıcılar sadeliği tercih ediyor
> ✅ **Sonraki adım:** Takip toplantısı planla

**Sonra:**
> Ürün eylülde çıkıyor. Kullanıcı araştırması sade arayüzün tercih edildiğini gösterdi. Sıradaki iş, takip toplantısını planlamak.


### 27. Retorik Soru-Cevap Kalıbı

**Dikkat edilecek ifadeler:** Peki bu ne anlama geliyor?, Peki neden?, Cevap basit:, Peki ya siz?, Hiç merak ettiniz mi?, Sonuç mu?

**Sorun:** Model kendine soru sorup kendi cevaplar; her paragrafta tekrarlanınca sunum senaryosu gibi okunur. Tek tük retorik soru doğaldır, kalıplaşmış soru-cevap ritmi değildir.

**Önce:**
> Peki bu ne anlama geliyor? Cevap basit: Daha az maliyet, daha çok verim. Peki ya dezavantajları? Elbette var. Peki buna değer mi? Kesinlikle.

**Sonra:**
> Pratikte bu, aynı işin yarı maliyetle dönmesi demek. Kurulum eziyetli, orası ayrı; ama iki ayda kendini amorti ediyor.


### 28. Yol Gösterme ve Anons Cümleleri

**Dikkat edilecek ifadeler:** Gelin birlikte inceleyelim, ...ye yakından bakalım, ...nin derinliklerine dalalım, derinlemesine inceleyelim, işte bilmeniz gereken her şey, şimdi ...ye geçelim, lafı uzatmadan

**Sorun:** Model yapacağı şeyi anons eder, yapmaz. Bu üst-anlatı metni yavaşlatır ve eğitim videosu tonu verir. ("Derinlemesine dalalım", İngilizcenin bir numaralı yapay zeka kelimesi "delve"in Türkçe kılığıdır.)

**Önce:**
> Gelin, Next.js'te önbelleğe almanın nasıl çalıştığına birlikte yakından bakalım. İşte bilmeniz gereken her şey.

**Sonra:**
> Next.js veriyi birkaç katmanda önbelleğe alır: istek düzeyinde, veri katmanında ve yönlendiricide.


### 29. Klişe Girizgahlar

**Dikkat edilecek ifadeler:** Günümüzde, Günümüz dünyasında, Teknolojinin hızla geliştiği çağımızda, Dijitalleşen dünyada, Hepimizin bildiği gibi, İçinde bulunduğumuz dijital çağda, ...hayatımızın vazgeçilmez bir parçası haline geldi, Son yıllarda ... giderek önem kazanmaktadır

**Sorun:** Metin, konuya girmeden önce herkesin zaten bildiği bir genellemeyle ısınma turu atar. Türkçe içerik çevrelerinde "Günümüzde..." açılışı tek başına damga haline gelmiş durumda. İlk cümle asıl bilgiyle başlamalıdır.

**Önce:**
> Günümüzde teknolojinin hızla gelişmesiyle birlikte yapay zeka, hayatımızın her alanında giderek daha önemli bir rol oynamaktadır. Bu bağlamda işletmeler de bu dönüşüme ayak uydurmak zorundadır.

**Sonra:**
> Geçen ay üç müşterimiz de aynı soruyla geldi: Destek ekibini büyütmeden talep artışını nasıl karşılarız?


### 30. Jenerik Kapanışlar ve Özet Takıntısı

**Dikkat edilecek ifadeler:** Sonuç olarak, Özetle, Uzun lafın kısası, Velhasıl kelam, Kısacası (son paragraf başında); gelecek parlak görünüyor, heyecan verici gelişmeler bizi bekliyor, doğru adımlarla başarı kaçınılmaz, unutmayın ki..., siz de bu dönüşümün bir parçası olun; "Peki siz ...?" / "Peki ya siz?" sorusuyla bitirme (etkileşim tuzağı kapanışı); "Belki de ..." ile açılan spekülatif-şiirsel son cümle ("Belki de asıl mesele hiç ... olmamıştı.")

**Sorun:** İki bileşen var: (a) son paragrafın kalıp bir özet işaretiyle açılması, (b) metnin zaten söylediklerinin sonda bir kez daha özetlenmesi ve somut hiçbir şey söylemeyen iyimser bir cümleyle kapanması. Kısa ve orta boy metinler özet paragrafı gerektirmez. İyi bir kapanış ya yeni ve somut bir bilgi verir ya da hiç olmaz.

**Kapanış tekdüzeliği uyarısı:** Jenerik özeti kaldırırken yerine her seferinde aynı alternatifi koymak da kalıptır; okura soru sorup "merak ediyorum" ile bitirmek üst üste birkaç metinde tekrarlanırsa etkileşim tuzağına döner. Kapanışı metnin türüne ve o metne göre seç ve seçenekleri dönüşümlü kullan: yeni somut bir bilgi veya plan, kişisel bir karar ("bundan sonra şöyle yapacağım"), bir sahne veya görüntüyle bitirme, ileriye dönük tek cümlelik tahmin, yarım bırakılmış bir düşünce, ya da gerçekten merak edilen bir soru. Aynı yazarın ardışık metinleri aynı kapanış hamlesiyle bitmemeli.

**Önce:**
> Sonuç olarak, e-ticaret sektörü büyük bir dönüşümün eşiğinde. Yukarıda ele aldığımız gibi doğru stratejilerle hareket eden markaları parlak bir gelecek bekliyor. Siz de bu heyecan verici yolculukta yerinizi alın!

**Sonra:**
> Şirket önümüzdeki yıl iki yeni depo açmayı planlıyor; ilki martta Gebze'de devreye giriyor.


### 31. Parantez İçi Açıklama Takıntısı

**Sorun:** Model, geçen her terimin yanına parantez içinde daha genel veya "bilimsel" adını iliştirir: kısaltma açılımları, İngilizce karşılıklar, tür adları. Tek tük gerçekten gerekli olabilir; her terime uygulanınca metin ders kitabı dipnotuna döner. Okurun bildiği varsayılabilecek açıklamaları sil.

**Önce:**
> Şirket halka arz (IPO) sürecini tamamladı. Hisseler artık borsada (Borsa İstanbul) işlem görüyor. Yatırımcılar temettü (kâr payı) beklentisi içinde.

**Sonra:**
> Şirket halka arzı tamamladı; hisseler artık Borsa İstanbul'da işlem görüyor. Yatırımcıların beklentisi temettüde.


### 32. Noktalama Tuhaflıkları ve Şapkalı Harfler

**Sorun:** Türkçe yapay zeka metinlerinde tekrarlayan mekanik hatalar ve tikler:
- Gereksiz virgül: özneden veya "sayesinde" gibi edat öbeklerinden sonra İngilizce alışkanlığıyla atılan virgüller.
- Noktalı virgül bolluğu: Türkçede seyrek kullanılan noktalı virgülün her iki cümlede bir belirmesi (çoğu zaman kaldırılan uzun tirenin kılık değiştirmiş hali).
- Şapkalı harfler: model "hâlâ", "zekâ", "kâr" gibi şapkalı yazımları sever ve çoğu zaman aynı metinde tutarsız kullanır. Gündelik ve dijital Türkçede şapka artık yaygın değil; yeniden yazımda şapkalı harf kullanma ("hala", "zeka", "imkan" yaz). Anlamın gerçekten karışacağı nadir yerlerde kelimeyi değiştir ya da bağlamı netleştir. (Yazarın kendi örneği şapkalıysa ses kalibrasyonu kazanır: onun tercihine uy.) Marka metninde, başlıkta ya da sloganda anlam ayıran şapkayı koru: "Kârlı bir yatırım" başlığını "Karlı"ya çevirmek anlamı değiştiriyor.
- Bağlaç olan "de/da"nın bitişik yazılması veya tersi; bunu her zaman düzelt.
- Kıvrık tırnak (“ ” ‘ ’): İngilizce tipografi kalıntısı; Türkçe dedektör rehberleri de ayrı bir işaret olarak sayıyor. Düz tırnak kullan ve metin boyunca tutarlı ol.
- Rakam ve saat: Ondalık virgülle (%42,5), binlik noktayla (10.000), yüzde işareti önde (%25), saat noktayla (14.30) yazılır. Arayüz, log ve kod metnindeki 14:30'a dokunma.
- Bağlaç virgülü: "ve, veya, ya da" ile "hem... hem", "ne... ne" öncesine virgül konmaz; zarf-fiilden sonra da genelde gerekmez ("Veriyi çekip, işledik" değil, "Veriyi çekip işledik"). "Ama/fakat" öncesindeki virgül TDK'de yasak değildir; ona dokunma.
- Sık bitişik/ayrı yazım hataları (birçok, herhangi bir, her şey, art arda, iş birliği, fark etmek / kaydetmek, ki) ve yabancı terime gelen ekler için `references/yazim-ve-terim.md`.

**Önce:**
> Uygulamanın sunduğu özellikler sayesinde, kullanıcılar zaman kazanıyor; üstelik zekâ gerektiren işler de otomatikleşiyor; bu sayede ekipler asıl işlerine odaklanabiliyor.

**Sonra:**
> Uygulama kullanıcıya zaman kazandırıyor, zeka gerektiren işlerin bir kısmı da otomatikleşince ekipler asıl işlerine dönebiliyor.
