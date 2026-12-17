---
theme: default
title: İlk Yardım Video Klip Rehberi · repli-qa v2
class: text-center
---

# İlk Yardım Video Klip Rehberi

**İlke:** *Üretme, Seç!* (`repli-qa v2` · JEV System One)

Katalog: **21** doğrulanmış YouTube eğitim klibi (10–60 sn)

Canlı Demo: [https://ilk-yardim.vercel.app](https://ilk-yardim.vercel.app)

---

# JEV System One Karar Akışı

```mermaid
flowchart LR
    Q[Kullanıcı Sorusu] --> G{Ön Katman}
    G -->|Boş / >500 krk / Injection / Alan Dışı| FB[FALLBACK_112]
    G -->|Tek Anlamlı Anahtar Kelime| KW[keyword: Doğrudan Klip]
    G -->|Belirsiz / Çoklu Aday| LLM[Gemini Flash ENUM Seçici]
    LLM -->|Geçerli clip_id| OUT[Seçilen YouTube Klibi]
    LLM -->|Hata / Zaman Aşımı / Katalog Dışı| FB
    KW --> OUT
    FB --> OUT
```

---

<!-- clip_id: HEIMLICH_YETISKIN_01 -->
## Yetişkinlerde Heimlich Manevrası (Tam Tıkanma)

- **clip_id:** `HEIMLICH_YETISKIN_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `C70aZ9zG73c`
- **Aralık:** `0s – 28s` (28 sn)
- **Etiketler:** `heimlich`, `boğulma`, `tıkanma`, `yabancı cisim`, `yetişkin`, `nefes alamıyor`
- **Kaynak:** [https://www.youtube.com/watch?v=C70aZ9zG73c](https://www.youtube.com/watch?v=C70aZ9zG73c)

> Yetişkinlerde tam hava yolu tıkanıklığında hasta öne eğilip göğsü desteklenir, 5 kez sırtına süpürür tarzda vurulur; açılmazsa arkadan sarılarak göbek ile göğüs kemiği arasına yumrukla 5 kez arkaya-yukarı Heimlich karın basısı dönüşümlü uygulanır.

---

<!-- clip_id: BEBEK_TIKANMA_01 -->
## 0-1 Yaş Bebeklerde Tam Tıkanmada İlk Yardım

- **clip_id:** `BEBEK_TIKANMA_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `xg3NfXVpFI4`
- **Aralık:** `0s – 59s` (59 sn)
- **Etiketler:** `bebek`, `hava yolu tıkanması`, `boğulma`, `0-1 yaş`, `sırt vurusu`, `göğüs basısı`
- **Kaynak:** [https://www.youtube.com/watch?v=xg3NfXVpFI4](https://www.youtube.com/watch?v=xg3NfXVpFI4)

> Bebek kol üzerine yüzüstü ve başı gövdeden aşağıda tutulur, el bileğinin iç kısmıyla kürek kemikleri arasına 5 kez hafifçe vurulur; baş kavranarak sırtüstü çevrilir, 5 kez iki parmakla göğüs kemiği alt kısmından baskı uygulanır.

---

<!-- clip_id: CPR_YETISKIN_01 -->
## Yetişkinlerde Temel Yaşam Desteği (Kalp Masajı / CPR)

- **clip_id:** `CPR_YETISKIN_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `pXt_Rc7HOAg`
- **Aralık:** `45s – 105s` (60 sn)
- **Etiketler:** `kalp masajı`, `cpr`, `temel yaşam desteği`, `solunum yok`, `kalp durması`, `göğüs basısı`
- **Kaynak:** [https://www.youtube.com/watch?v=pXt_Rc7HOAg](https://www.youtube.com/watch?v=pXt_Rc7HOAg)

> Sert zemine sırtüstü yatırılıp bilinç ve 10 saniye bak-dinle-hisset solunum kontrolü yapılır; solunum yoksa 112 aratılır, dakikada 100 bası hızıyla göğüs kemiği 5 cm çökecek şekilde 30 göğüs basısı ve suni solunum uygulanır.

---

<!-- clip_id: -QyeQ0DKdek -->
## Bayılmalarda İlk Yardım

- **clip_id:** `-QyeQ0DKdek` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `-QyeQ0DKdek`
- **Aralık:** `0s – 45s` (45 sn)
- **Etiketler:** `bayılma`, `baş dönmesi`, `şok pozisyonu`, `bacak kaldırma`, `bilinç`
- **Kaynak:** [https://www.youtube.com/watch?v=-QyeQ0DKdek](https://www.youtube.com/watch?v=-QyeQ0DKdek)

> Omuzlarından hafifçe sarsarak seslenilip bilinç kontrol edilir; hasta sırtüstü yatırılır, bacakları yaklaşık 30 cm yukarı kaldırılır, sıkan kıyafetler gevşetilir, ortam havalandırılır, yiyecek veya içecek verilmez.

---

<!-- clip_id: BURUN_KANAMASI_01 -->
## Burun Kanaması Anında İlk Yardım

- **clip_id:** `BURUN_KANAMASI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `7GRn5zeajkQ`
- **Aralık:** `20s – 30s` (10 sn)
- **Etiketler:** `burun kanaması`, `burun`, `kanama`, `burun sıkma`
- **Kaynak:** [https://www.youtube.com/watch?v=7GRn5zeajkQ](https://www.youtube.com/watch?v=7GRn5zeajkQ)

> Burun kanatları iki parmakla 5 dakika sıkılır, kanama durmuyorsa en yakın sağlık kuruluşuna sevki sağlanır.

---

<!-- clip_id: YANIK_01 -->
## Yanıkta İlk Yardım

- **clip_id:** `YANIK_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `qCg8nJUCnUA`
- **Aralık:** `55s – 91s` (36 sn)
- **Etiketler:** `yanık`, `yaktım`, `yandı`, `yandım`, `haşlandı`, `haşlanma`, `kaynar su`, `sıcak su`, `ütü`, `ocak`, `soğuk su`, `su toplaması`, `alev yanığı`
- **Kaynak:** [https://www.youtube.com/watch?v=qCg8nJUCnUA](https://www.youtube.com/watch?v=qCg8nJUCnUA)

> Yanık bölge en az 20 dakika yumuşak akan soğuk çeşme suyu altında tutulur, yüzük ve bilezik çıkarılır, su toplamış yerler patlatılmaz, merhem veya ilaç sürülmez, 112'den yardım istenir.

---

<!-- clip_id: DIS_KANAMA_01 -->
## Dış Kanama Anında İlk Yardım

- **clip_id:** `DIS_KANAMA_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `tUrZGH1c1Pg`
- **Aralık:** `28s – 53s` (25 sn)
- **Etiketler:** `dış kanama`, `kanama`, `kesik`, `bası`, `bandaj`, `yara`
- **Kaynak:** [https://www.youtube.com/watch?v=tUrZGH1c1Pg](https://www.youtube.com/watch?v=tUrZGH1c1Pg)

> Yaralı sakinleştirilip sırtüstü yatırılır, 112 aranır, kanayan yara üzerine temiz bezle bastırılır, durmazsa ikinci bez konup bandajla basınç uygulanır, kanayan bölge yukarı kaldırılır.

---

<!-- clip_id: KIRIK_CIKIK_01 -->
## Kırık ve Çıkık Anında İlk Yardım

- **clip_id:** `KIRIK_CIKIK_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `zPizGkqD1JI`
- **Aralık:** `32s – 65s` (33 sn)
- **Etiketler:** `kırık`, `çıkık`, `atel`, `sabitleme`, `kemik`, `kol kırığı`, `bacak kırığı`
- **Kaynak:** [https://www.youtube.com/watch?v=zPizGkqD1JI](https://www.youtube.com/watch?v=zPizGkqD1JI)

> Kişi hareket ettirilmez, yüzük ve saat çıkarılır, sopa, karton veya tahta gibi sert malzemelerle alt ve üst eklemleri içine alacak şekilde sabitlenir, parmaklar renk ve ısı kontrolü için açık bırakılır, 112 aranır.

---

<!-- clip_id: BURKULMA_01 -->
## Burkulmalarda İlk Yardım ve Belirtileri

- **clip_id:** `BURKULMA_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `U1mT3P8snrM`
- **Aralık:** `486s – 539s` (53 sn)
- **Etiketler:** `burkulma`, `ayak bileği`, `eklem`, `şişlik`, `incinme`
- **Kaynak:** [https://www.youtube.com/watch?v=U1mT3P8snrM](https://www.youtube.com/watch?v=U1mT3P8snrM)

> Burkulma eklem yüzeylerinin anlık olarak ayrılmasıdır; burkulan bölgede ağrı, kızarıklık, şişlik ve geçici işlev kaybı görülür, bölge sabitlenip soğuk uygulanır.

---

<!-- clip_id: SARA_NOBETI_01 -->
## Sara (Epilepsi) Nöbetinde İlk Yardım

- **clip_id:** `SARA_NOBETI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `tUrZGH1c1Pg`
- **Aralık:** `0s – 28s` (28 sn)
- **Etiketler:** `sara`, `epilepsi`, `nöbet`, `kasılma`, `havale`
- **Kaynak:** [https://www.youtube.com/watch?v=tUrZGH1c1Pg](https://www.youtube.com/watch?v=tUrZGH1c1Pg)

> Güvenlik önlemleri alınır, kriz kendi sürecine bırakılır, hasta bağlanmaz, kilitlenmiş çene açılmaya çalışılmaz, soğan veya kolonya gibi madde kullanılmaz, sıkan giysiler gevşetilir, 112 aranır.

---

<!-- clip_id: ARI_SOKMASI_01 -->
## Arı Sokması Durumunda İlk Yardım

- **clip_id:** `ARI_SOKMASI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `hbALE9Cx6jc`
- **Aralık:** `45s – 74s` (29 sn)
- **Etiketler:** `arı sokması`, `böcek sokması`, `iğne`, `alerji`, `buz`
- **Kaynak:** [https://www.youtube.com/watch?v=hbALE9Cx6jc](https://www.youtube.com/watch?v=hbALE9Cx6jc)

> Yaralı bölge yıkanır, deriden görülüyorsa arının iğnesi çıkarılır, soğuk uygulama yapılır; ağızdan sokmuş ve solunumu güçleştiriyorsa buz emmesi sağlanır, boğaz içi sokmalarında ve alerji durumunda 112 aranır.

---

<!-- clip_id: KOPEK_ISIRMASI_01 -->
## Köpek ve Kedi Isırmasında İlk Yardım

- **clip_id:** `KOPEK_ISIRMASI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `zPizGkqD1JI`
- **Aralık:** `65s – 95s` (30 sn)
- **Etiketler:** `köpek ısırması`, `kedi ısırması`, `hayvan ısırığı`, `kuduz`, `sabunlu su`
- **Kaynak:** [https://www.youtube.com/watch?v=zPizGkqD1JI](https://www.youtube.com/watch?v=zPizGkqD1JI)

> Kedi veya köpek ısırmasında hafif yaralanmalarda yara 5 dakika süreyle sabun ve soğuk su ile yıkanır, üzeri temiz bezle kapatılır; ciddi yaralanma veya kanamada temiz bezle bası uygulanır.

---

<!-- clip_id: ZEHIRLENME_01 -->
## Zehirlenme Anında İlk Yardım

- **clip_id:** `ZEHIRLENME_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `qCg8nJUCnUA`
- **Aralık:** `25s – 52s` (27 sn)
- **Etiketler:** `zehirlenme`, `ilaç`, `kimyasal`, `kusturma`, `sindirim`
- **Kaynak:** [https://www.youtube.com/watch?v=qCg8nJUCnUA](https://www.youtube.com/watch?v=qCg8nJUCnUA)

> Ağız ve eller su ve sabunla yıkanır, özellikle yakıcı madde alındıysa hasta asla kusturulmaz, bilinç kaybında koma pozisyonu verilip 112 aranır.

---

<!-- clip_id: ELEKTRIK_CARPMASI_01 -->
## Elektrik Çarpmalarında İlk Yardım

- **clip_id:** `ELEKTRIK_CARPMASI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `kM7ofYXjWg8`
- **Aralık:** `80s – 120s` (40 sn)
- **Etiketler:** `elektrik çarpması`, `akım`, `sigorta`, `şalter`, `yalıtkan`
- **Kaynak:** [https://www.youtube.com/watch?v=kM7ofYXjWg8](https://www.youtube.com/watch?v=kM7ofYXjWg8)

> Önce ortam güvenliği sağlanır, elektrik akımı kontrol altına alınır ve sigorta devresi kapatılır; kazazedeye çıplak elle dokunulmaz, kalp veya solunum durmuşsa temel yaşam desteğine başlanır ve 112 aranır.

---

<!-- clip_id: SUDA_BOGULMA_01 -->
## Suda Boğulmalarda İlk Yardım

- **clip_id:** `SUDA_BOGULMA_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `fLv8D6NH1oU`
- **Aralık:** `10s – 35s` (25 sn)
- **Etiketler:** `suda boğulma`, `deniz`, `havuz`, `boğulma`, `solunum`
- **Kaynak:** [https://www.youtube.com/watch?v=fLv8D6NH1oU](https://www.youtube.com/watch?v=fLv8D6NH1oU)

> Sudan çıkarılan kişide önce bilinç ve solunum değerlendirilir. Bilinç kapalı ama solunum varsa derlenme (koma) pozisyonuna getirilir, sıcak tutmak için üzeri örtülür; solunum yoksa 112 aranıp temel yaşam desteğine başlanır.

---

<!-- clip_id: GUNES_CARPMASI_01 -->
## Güneş ve Sıcak Çarpmalarında İlk Yardım

- **clip_id:** `GUNES_CARPMASI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `B-SMUY-gTno`
- **Aralık:** `128s – 176s` (48 sn)
- **Etiketler:** `güneş çarpması`, `sıcak çarpması`, `güneş`, `sıcak hava`, `bunaldı`, `yüksek ateş`, `serinletme`, `gölge`
- **Kaynak:** [https://www.youtube.com/watch?v=B-SMUY-gTno](https://www.youtube.com/watch?v=B-SMUY-gTno)

> Kişi gölge ve serin bir ortama alınır, giysileri çıkarılır, ıslak havlu veya bezle vücut sıcaklığı düşürülür; bilinci yerindeyse küçük yudumlarla tuzlu su içirilir, bilinç kaybında 112 aranır.

---

<!-- clip_id: DONMA_01 -->
## Donmada İlk Yardım

- **clip_id:** `DONMA_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `D0uA444Yvr8`
- **Aralık:** `38s – 65s` (27 sn)
- **Etiketler:** `donma`, `soğuk`, `hipotermi`, `buz`, `ılık ortam`
- **Kaynak:** [https://www.youtube.com/watch?v=D0uA444Yvr8](https://www.youtube.com/watch?v=D0uA444Yvr8)

> Hasta ılık bir ortama alınarak soğukla teması kesilir, kuru giysiler giydirilir, bilinci yerindeyse sıcak içecekler verilir, donuk bölge ovulmaz, su toplamış bölgeler patlatılmaz, 112 aranır.

---

<!-- clip_id: GOZE_CISIM_01 -->
## Göze Yabancı Cisim Kaçması veya Batmasında İlk Yardım

- **clip_id:** `GOZE_CISIM_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `tTvRsDrkgKw`
- **Aralık:** `15s – 70s` (55 sn)
- **Etiketler:** `göz`, `yabancı cisim`, `toz`, `çapak`, `göze cisim batması`
- **Kaynak:** [https://www.youtube.com/watch?v=tTvRsDrkgKw](https://www.youtube.com/watch?v=tTvRsDrkgKw)

> Toz veya kirpik için temiz nemli bezle ışığa çevirip alınmaya çalışılır, göz ovuşturulmaz; metal veya batan cisim varsa asla çıkarılmaz, her iki göz birden kapatılıp göz uzmanı olan hastaneye götürülür.

---

<!-- clip_id: KALP_KRIZI_01 -->
## Kalp Krizi Belirtileri ve Göğüs Ağrısında İlk Yardım

- **clip_id:** `KALP_KRIZI_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `UvXhagk0laE`
- **Aralık:** `62s – 88s` (26 sn)
- **Etiketler:** `kalp krizi`, `göğüs ağrısı`, `sol kol ağrısı`, `nefes darlığı`, `dinlenme`
- **Kaynak:** [https://www.youtube.com/watch?v=UvXhagk0laE](https://www.youtube.com/watch?v=UvXhagk0laE)

> Yaşamsal bulguları kontrol edilir, hemen dinlenmeye alınır ve sakinleştirilir, bilinci açık ve solunumu varsa ayakları uzatılarak oturtulur, kullandığı ilaçları varsa almasına yardım edilir ve 112 ile hastaneye sevki sağlanır.

---

<!-- clip_id: KOMA_POZISYONU_01 -->
## Koma (Derlenme) Pozisyonu

- **clip_id:** `KOMA_POZISYONU_01` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `XKfk4G5yoEc`
- **Aralık:** `0s – 59s` (59 sn)
- **Etiketler:** `koma`, `koma pozisyonu`, `derlenme pozisyonu`, `yan yatış`, `bilinç kapalı`
- **Kaynak:** [https://www.youtube.com/watch?v=XKfk4G5yoEc](https://www.youtube.com/watch?v=XKfk4G5yoEc)

> Bilinci kapalı ancak solunumu olan hastaya solunum yolunun açık kalması için yan yatış (koma / derlenme) pozisyonu verilir.

---

<!-- clip_id: FALLBACK_112 -->
## 112 Acil Çağrı Merkezi Bilgilendirmesi

- **clip_id:** `FALLBACK_112` · **Durum:** elle doğrulandı (`verified: true`)
- **Video ID:** `Y0DT0K7NEt8`
- **Aralık:** `0s – 45s` (45 sn)
- **Etiketler:** `112`, `acil`, `ambulans`, `yardım`, `fallback`
- **Kaynak:** [https://www.youtube.com/watch?v=Y0DT0K7NEt8](https://www.youtube.com/watch?v=Y0DT0K7NEt8)

> Ambulans, polis, itfaiye, jandarma, AFAD, orman acil ve sahil güvenlik için tek numara 112'dir; gereksiz meşgul etmeden yalnızca acil durumlarda aranmalıdır.

---

# Değerlendirme Sonuçları (`eval_report.md`)

- **Top-1 Doğruluk:** %68.8 (22 / 32)
- **Ortalama Gecikme:** 1106.77 ms · **p95 Gecikme:** 2819.16 ms
- **Sorgu Başına Maliyet:** $0.000112

## Yalnızca Anahtar Kelime vs. Kural + LLM

| Yöntem | Top-1 Doğruluk | Ortalama Gecikme | p95 Gecikme | Sorgu Başına Maliyet |
|---|---:|---:|---:|---:|
| Yalnızca Anahtar Kelime | %62.5 | 3.5 ms | 8.98 ms | $0.000000 |
| Kural + LLM | %68.8 | 1106.77 ms | 2819.16 ms | $0.000112 |
