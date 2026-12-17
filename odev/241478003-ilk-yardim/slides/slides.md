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
<div class="flex flex-col justify-between h-full py-2">
<div>

# Yetişkinlerde Heimlich Manevrası (Tam Tıkanma)

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Yetişkinlerde tam hava yolu tıkanıklığında hasta öne eğilip göğsü desteklenir, 5 kez sırtına süpürür tarzda vurulur
- Açılmazsa arkadan sarılarak göbek ile göğüs kemiği arasına yumrukla 5
- Kez arkaya-yukarı Heimlich karın basısı dönüşümlü uygulanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>HEIMLICH_YETISKIN_01</code> · Video ID: <code>C70aZ9zG73c</code> (0s–28s, 28 sn) · elle doğrulandı</span><span>Etiketler: heimlich, boğulma, tıkanma, yabancı cisim, yetişkin · <a href="https://www.youtube.com/watch?v=C70aZ9zG73c">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: BEBEK_TIKANMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# 0-1 Yaş Bebeklerde Tam Tıkanmada İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Bebek kol üzerine yüzüstü ve başı gövdeden aşağıda tutulur
- El bileğinin iç kısmıyla kürek kemikleri arasına 5 kez kuvvetlice vurulur
- Baş kavranarak sırtüstü çevrilir, 5 kez iki parmakla göğüs kemiği alt kısmından baskı uygulanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>BEBEK_TIKANMA_01</code> · Video ID: <code>xg3NfXVpFI4</code> (0s–59s, 59 sn) · elle doğrulandı</span><span>Etiketler: bebek, hava yolu tıkanması, boğulma, 0-1 yaş, sırt vurusu · <a href="https://www.youtube.com/watch?v=xg3NfXVpFI4">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: CPR_YETISKIN_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Yetişkinlerde Temel Yaşam Desteği (Kalp Masajı / CPR)

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Sert zemine sırtüstü yatırılıp bilinç ve 10 saniye bak-dinle-hisset solunum kontrolü yapılır
- Solunum yoksa 112 aratılır, dakikada 100-120 bası hızıyla
- Göğüs kemiği 5-6 cm çökecek şekilde 30 göğüs basısı ve 2 kurtarıcı solunum uygulanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>CPR_YETISKIN_01</code> · Video ID: <code>pXt_Rc7HOAg</code> (45s–105s, 60 sn) · elle doğrulandı</span><span>Etiketler: kalp masajı, cpr, temel yaşam desteği, solunum yok, kalp durması · <a href="https://www.youtube.com/watch?v=pXt_Rc7HOAg">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: BAYILMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Bayılmalarda İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Omuzlarından hafifçe sarsarak seslenilip bilinç kontrol edilir
- Hasta sırtüstü yatırılır, bacakları yaklaşık 30 cm yukarı kaldırılır
- Sıkan kıyafetler gevşetilir, ortam havalandırılır, yiyecek veya içecek verilmez

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>BAYILMA_01</code> · Video ID: <code>-QyeQ0DKdek</code> (0s–45s, 45 sn) · elle doğrulandı</span><span>Etiketler: bayılma, baş dönmesi, şok pozisyonu, bacak kaldırma, bilinç · <a href="https://www.youtube.com/watch?v=-QyeQ0DKdek">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: BURUN_KANAMASI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Burun Kanaması Anında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Baş öne eğilir, burun kanatları iki parmakla 5 dakika sıkılır
- Kanama durmuyorsa en yakın sağlık kuruluşuna sevki sağlanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>BURUN_KANAMASI_01</code> · Video ID: <code>7GRn5zeajkQ</code> (20s–30s, 10 sn) · elle doğrulandı</span><span>Etiketler: burun kanaması, burun, kanama, burun sıkma · <a href="https://www.youtube.com/watch?v=7GRn5zeajkQ">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: YANIK_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Yanıkta İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Yanık bölge en az 20 dakika yumuşak akan soğuk çeşme suyu altında tutulur
- Yüzük ve bilezik çıkarılır
- Su toplamış yerler patlatılmaz, merhem veya ilaç sürülmez, 112'den yardım istenir

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>YANIK_01</code> · Video ID: <code>qCg8nJUCnUA</code> (55s–91s, 36 sn) · elle doğrulandı</span><span>Etiketler: yanık, yaktım, yandı, yandım, haşlandı · <a href="https://www.youtube.com/watch?v=qCg8nJUCnUA">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: DIS_KANAMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Dış Kanama Anında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Yaralı sakinleştirilip sırtüstü yatırılır, 112 aranır
- Kanayan yara üzerine temiz bezle bastırılır
- Durmazsa ikinci bez konup bandajla basınç uygulanır, kanayan bölge yukarı kaldırılır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>DIS_KANAMA_01</code> · Video ID: <code>tUrZGH1c1Pg</code> (28s–53s, 25 sn) · elle doğrulandı</span><span>Etiketler: dış kanama, kanama, kesik, bası, bandaj · <a href="https://www.youtube.com/watch?v=tUrZGH1c1Pg">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: KIRIK_CIKIK_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Kırık ve Çıkık Anında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Kişi hareket ettirilmez, yüzük ve saat çıkarılır, sopa
- Karton veya tahta gibi sert malzemelerle alt ve üst eklemleri içine alacak şekilde sabitlenir
- Parmaklar renk ve ısı kontrolü için açık bırakılır, 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>KIRIK_CIKIK_01</code> · Video ID: <code>zPizGkqD1JI</code> (32s–65s, 33 sn) · elle doğrulandı</span><span>Etiketler: kırık, çıkık, atel, sabitleme, kemik · <a href="https://www.youtube.com/watch?v=zPizGkqD1JI">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: BURKULMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Burkulmalarda İlk Yardım ve Belirtileri

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Burkulmada eklemi tutan bağlar zorlanır veya kısmen yırtılır
- Bölgede ağrı, şişlik, morarma ve hareket kısıtlılığı görülür
- Bölge hareket ettirilmez, sabitlenir, soğuk uygulanır ve yüksekte tutulur

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>BURKULMA_01</code> · Video ID: <code>U1mT3P8snrM</code> (486s–539s, 53 sn) · elle doğrulandı</span><span>Etiketler: burkulma, ayak bileği, eklem, şişlik, incinme · <a href="https://www.youtube.com/watch?v=U1mT3P8snrM">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: SARA_NOBETI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Sara (Epilepsi) Nöbetinde İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Güvenlik önlemleri alınır, kriz kendi sürecine bırakılır
- Hasta bağlanmaz, kilitlenmiş çene açılmaya çalışılmaz
- Soğan veya kolonya gibi madde kullanılmaz, sıkan giysiler gevşetilir, 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>SARA_NOBETI_01</code> · Video ID: <code>tUrZGH1c1Pg</code> (0s–28s, 28 sn) · elle doğrulandı</span><span>Etiketler: sara, epilepsi, nöbet, kasılma, havale · <a href="https://www.youtube.com/watch?v=tUrZGH1c1Pg">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: ARI_SOKMASI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Arı Sokması Durumunda İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Yaralı bölge yıkanır, deriden görülüyorsa arının iğnesi çıkarılır, soğuk uygulama yapılır
- Ağızdan sokmuş ve solunumu güçleştiriyorsa buz emmesi sağlanır
- Boğaz içi sokmalarında ve alerji durumunda 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>ARI_SOKMASI_01</code> · Video ID: <code>hbALE9Cx6jc</code> (45s–74s, 29 sn) · elle doğrulandı</span><span>Etiketler: arı sokması, böcek sokması, iğne, alerji, buz · <a href="https://www.youtube.com/watch?v=hbALE9Cx6jc">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: KOPEK_ISIRMASI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Köpek ve Kedi Isırmasında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Kedi veya köpek ısırmasında hafif yaralanmalarda yara 5 dakika süreyle sabun ve soğuk su ile yıkanır, üzeri temiz bezle kapatılır
- Ciddi yaralanma veya kanamada temiz bezle bası uygulanır
- Kuduz ve tetanoz riski nedeniyle her ısırıkta mutlaka sağlık kuruluşuna başvurulur

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>KOPEK_ISIRMASI_01</code> · Video ID: <code>zPizGkqD1JI</code> (65s–95s, 30 sn) · elle doğrulandı</span><span>Etiketler: köpek ısırması, kedi ısırması, hayvan ısırığı, kuduz, sabunlu su · <a href="https://www.youtube.com/watch?v=zPizGkqD1JI">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: ZEHIRLENME_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Zehirlenme Anında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Ağız ve eller su ve sabunla yıkanır, özellikle yakıcı madde alındıysa hasta asla kusturulmaz
- Bilinç kaybında koma pozisyonu verilip 112 aranır
- Ulusal Zehir Danışma Merkezi 114 aranarak bilgi alınır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>ZEHIRLENME_01</code> · Video ID: <code>qCg8nJUCnUA</code> (25s–52s, 27 sn) · elle doğrulandı</span><span>Etiketler: zehirlenme, ilaç, kimyasal, kusturma, sindirim · <a href="https://www.youtube.com/watch?v=qCg8nJUCnUA">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: ELEKTRIK_CARPMASI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Elektrik Çarpmalarında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Önce ortam güvenliği sağlanır, elektrik akımı kontrol altına alınır ve sigorta devresi kapatılır
- Kazazedeye çıplak elle dokunulmaz
- Kalp veya solunum durmuşsa temel yaşam desteğine başlanır ve 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>ELEKTRIK_CARPMASI_01</code> · Video ID: <code>kM7ofYXjWg8</code> (80s–120s, 40 sn) · elle doğrulandı</span><span>Etiketler: elektrik çarpması, akım, sigorta, şalter, yalıtkan · <a href="https://www.youtube.com/watch?v=kM7ofYXjWg8">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: SUDA_BOGULMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Suda Boğulmalarda İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Sudan çıkarılan kişide önce bilinç ve solunum değerlendirilir
- Bilinç kapalı ama solunum varsa derlenme (koma) pozisyonuna getirilir, sıcak tutmak için üzeri örtülür
- Solunum yoksa 112 aranıp temel yaşam desteğine başlanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>SUDA_BOGULMA_01</code> · Video ID: <code>fLv8D6NH1oU</code> (10s–35s, 25 sn) · elle doğrulandı</span><span>Etiketler: suda boğulma, deniz, havuz, boğulma, solunum · <a href="https://www.youtube.com/watch?v=fLv8D6NH1oU">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: GUNES_CARPMASI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Güneş ve Sıcak Çarpmalarında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Kişi gölge ve serin bir ortama alınır, giysileri çıkarılır
- Islak havlu veya bezle vücut sıcaklığı düşürülür
- Bilinci yerindeyse küçük yudumlarla tuzlu su içirilir, bilinç kaybında 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>GUNES_CARPMASI_01</code> · Video ID: <code>B-SMUY-gTno</code> (128s–176s, 48 sn) · elle doğrulandı</span><span>Etiketler: güneş çarpması, sıcak çarpması, güneş, sıcak hava, bunaldı · <a href="https://www.youtube.com/watch?v=B-SMUY-gTno">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: DONMA_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Donmada İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Hasta ılık bir ortama alınarak soğukla teması kesilir, kuru giysiler giydirilir
- Bilinci yerindeyse sıcak içecekler verilir, donuk bölge ovulmaz
- Su toplamış bölgeler patlatılmaz, 112 aranır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>DONMA_01</code> · Video ID: <code>D0uA444Yvr8</code> (38s–65s, 27 sn) · elle doğrulandı</span><span>Etiketler: donma, soğuk, hipotermi, buz, ılık ortam · <a href="https://www.youtube.com/watch?v=D0uA444Yvr8">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: GOZE_CISIM_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Göze Yabancı Cisim Kaçması veya Batmasında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Toz veya kirpik için temiz nemli bezle ışığa çevirip alınmaya çalışılır, göz ovuşturulmaz
- Metal veya batan cisim varsa asla çıkarılmaz
- Her iki göz birden kapatılıp göz uzmanı olan hastaneye götürülür

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>GOZE_CISIM_01</code> · Video ID: <code>tTvRsDrkgKw</code> (15s–70s, 55 sn) · elle doğrulandı</span><span>Etiketler: göz, yabancı cisim, toz, çapak, göze cisim batması · <a href="https://www.youtube.com/watch?v=tTvRsDrkgKw">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: KALP_KRIZI_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Kalp Krizi Belirtileri ve Göğüs Ağrısında İlk Yardım

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Yaşamsal bulguları kontrol edilir, hemen dinlenmeye alınır ve sakinleştirilir
- Bilinci açık ve solunumu varsa ayakları uzatılarak oturtulur
- Kullandığı ilaçları varsa almasına yardım edilir ve 112 ile hastaneye sevki sağlanır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>KALP_KRIZI_01</code> · Video ID: <code>UvXhagk0laE</code> (62s–88s, 26 sn) · elle doğrulandı</span><span>Etiketler: kalp krizi, göğüs ağrısı, sol kol ağrısı, nefes darlığı, dinlenme · <a href="https://www.youtube.com/watch?v=UvXhagk0laE">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: KOMA_POZISYONU_01 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# Koma (Derlenme) Pozisyonu

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Bilinci kapalı ancak solunumu olan hastaya solunum yolunun açık
- Kalması için yan yatış (koma / derlenme) pozisyonu verilir

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>KOMA_POZISYONU_01</code> · Video ID: <code>XKfk4G5yoEc</code> (0s–59s, 59 sn) · elle doğrulandı</span><span>Etiketler: koma, koma pozisyonu, derlenme pozisyonu, yan yatış, bilinç kapalı · <a href="https://www.youtube.com/watch?v=XKfk4G5yoEc">Kaynak</a></span></div>
</div>
</div>

---

<!-- clip_id: FALLBACK_112 -->
<div class="flex flex-col justify-between h-full py-2">
<div>

# 112 Acil Çağrı Merkezi Bilgilendirmesi

<div class="text-xl leading-relaxed mt-6 space-y-3">

- Ambulans, polis, itfaiye, jandarma, AFAD
- Orman acil ve sahil güvenlik için tek numara 112'dir
- Gereksiz meşgul etmeden yalnızca acil durumlarda aranmalıdır

</div>
</div>
<div>
<div class="bg-red-600 text-white font-semibold text-center py-2.5 px-4 rounded-lg mb-3">Ciddi durumda 112'yi ara</div>
<div class="text-xs text-gray-500 flex flex-wrap justify-between gap-2 border-t border-gray-200 pt-2"><span><code>FALLBACK_112</code> · Video ID: <code>Y0DT0K7NEt8</code> (0s–45s, 45 sn) · elle doğrulandı</span><span>Etiketler: 112, acil, ambulans, yardım, fallback · <a href="https://www.youtube.com/watch?v=Y0DT0K7NEt8">Kaynak</a></span></div>
</div>
</div>

---

# Değerlendirme Sonuçları (`eval_report.md`)

- **Top-1 Doğruluk:** %71.9 (23 / 32)
- **Ortalama Gecikme:** 1255.61 ms · **p95 Gecikme:** 3438.3 ms
- **Sorgu Başına Maliyet:** $0.000130

## Yalnızca Anahtar Kelime vs. Kural + LLM

| Yöntem | Top-1 Doğruluk | Ortalama Gecikme | p95 Gecikme | Sorgu Başına Maliyet |
|---|---:|---:|---:|---:|
| Yalnızca Anahtar Kelime | %62.5 | 3.53 ms | 6.97 ms | $0.000000 |
| Kural + LLM | %71.9 | 1255.61 ms | 3438.3 ms | $0.000130 |
