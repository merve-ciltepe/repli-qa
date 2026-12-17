# İlk Yardım Video Klip Rehberi · `241478003-ilk-yardim`

- **Canlı Demo (Vercel):** https://ilk-yardim.vercel.app
- **İlke:** *"Üretme, Seç!"* — Sistem soru anında hiçbir metin, ses, video veya avatar üretmez; yalnızca önceden doğrulanmış `catalog.json` içinden tek bir YouTube eğitim klibini (10–60 sn) seçer ve YouTube IFrame Player API ile tam aralığında oynatır.

## Kurulum (3 Komut)
```powershell
Copy-Item .env.example .env   # GEMINI_API_KEY değerini ekleyin
python -m pytest -q tests
python src/router.py "Bebek nefes alamıyor ne yapmalıyım?"
```

## Katalog Damıtma Süreci
Katalogdaki 20 ilk yardım konusu + 1 fallback (`FALLBACK_112`) klibi Türk Kızılay, Türk Kızılay Akademi, T.C. Çalışma ve Sosyal Güvenlik Bakanlığı (AEP), T.C. İçişleri Bakanlığı Kamu Spotu, PERPA TV İlkimsin İlk Yardım ve Sağlık (`@Saglikcevaptv`) kanallarından seçildi. Başlangıç/bitiş saniye aralıkları kodlama ajanı tarafından önerildi; ardından **21 klibin 21'i öğrenci tarafından YouTube'da tek tek izlenerek doğrulandı**. İlk doğrulamada **8 klibin** aralığı düzeltildi, canlı site denemesinde ise `BURUN_KANAMASI_01` klibinin bitişi `36 → 30` olarak güncellendi. `catalog.json` içindeki `transcript` alanı klip özetidir, güncel kılavuza göre düzeltildi. BAYILMA klibinin `clip_id`'si `6d08c16`'dan beri video kimliğiydi, `odev10`'da `BAYILMA_01` olarak düzeltildi. Tüm klipler `oEmbed` onaylıdır ve YouTube videoları asla indirilmez.

## Regresyon ve TDD Yöntemi
- **Pre-commit kancası:** [hooks/pre-commit](hooks/pre-commit) her commit öncesi `python -m pytest odev/241478003-ilk-yardim/tests -q` çalıştırır; test başarısız olursa commit'i engeller.
- **Windows kurulumu:**
  ```powershell
  Copy-Item odev\241478003-ilk-yardim\hooks\pre-commit .git\hooks\pre-commit -Force
  ```
- **TDD Dürüstlük Notu ([NOTES_TDD.md](NOTES_TDD.md)):** `test_empty_input_skips_llm` testi `9225a49` commit'inde kırmızı değildi; boş girdi kontrolü Kod Morgu'dan uyarlanan `router.py`'de zaten vardı. Bu durum eski commit'lere geçip `pytest` çalıştırılarak fark edildi. Telafi olarak 500 karakter sınırı davranışı (`a015f63` kırmızı → `ca16446` yeşil) ve canlıda yakalanan bebek tıkanması hatası (`26f8dc7` kırmızı → `7056f49` yeşil) gerçek kırmızı→yeşil döngüleriyle eklendi.

## Programatik İçerik Katmanı (Slidev + Klip Kartları)
- **Ne üretiliyor:** [tools/build_slides.py](tools/build_slides.py) betiği, kapak slaytı, Mermaid ile çizilmiş JEV System One karar akış şeması, her klip için 1 slayt (21 klip) ve değerlendirme sonuç slaytından oluşan [slides/slides.md](slides/slides.md) dosyasını üretir. Slidev bu dosyadan statik web sunumunu (`slides/web/`, canlıda `/slides`), [slides/ilk-yardim-sunum.pdf](slides/ilk-yardim-sunum.pdf) belgesini ve arayüzde her klibin altında gösterilen 21 adet `slides/cards/<clip_id>.png` kartını üretir.
- **Veri kaynağı:** Tüm içerik yalnızca `catalog.json` ve `eval_report.md` dosyalarından okunur; YouTube'dan görsel veya video indirilmez.
- **Tek komutla yeniden üretim:**
  ```powershell
  npm run slides:build
  ```
- **Neden generative (üretken) değil:** Şablon + deterministik veri modeliyle çalışır; LLM kesinlikle kullanılmaz. Aynı `catalog.json` ve `eval_report.md` girdisiyle her çalıştırmada bayt düzeyinde birebir aynı çıktı üretilir (`test_build_slides_deterministic`).

## AI Ajan Beyanı

- **Nerede kullandım:** Google Antigravity'yi (Gemini) git kurulumu, SPEC.md, katalog taslağı, karar motoru, testler, eval koşucusu ve Vercel fonksiyonunu yazmak için; Claude'u ödevi anlamak, adımları planlamak ve ajanın çıktılarını kontrol etmek için kullandım. Konu seçimi, klip doğrulaması ve canlı denemeler bana ait.
- **Katalog aralıkları hatalıydı:** Ajan 21 klibi "hazır" diye sundu. Her birini YouTube'da başlangıç saniyesinden (`watch?v=ID&t=...s`) izleyerek kontrol ettim; 8 klibin aralığı yanlıştı (örneğin elektrik çarpması 30–85 önerilmişti, doğrusu 80–120). Canlı denemede burun kanaması klibinin bitişini de 36'dan 30'a çektim.
- **TDD sırası sadece görünüşte doğruydu:** Ajan test-önce sırasıyla commit attığını söyledi. `git checkout 9225a49` ve ardından `python -m pytest -q` ile eski commit'te testleri çalıştırınca boş girdi testinin hiç kırmızı olmadığını gördüm; kod zaten vardı. Bunu README'de belirttim ve telafi olarak gerçek bir kırmızı→yeşil döngüsü ekletildi.
- **"Düzelttim, testler geçti" ama site hâlâ hatalıydı:** Canlı sitede "Bebek nefes alamıyor ne yapmalıyım?" diye sorunca yetişkin Heimlich klibi geldi (katman: keyword). Ajan düzelttiğini söyledi, testler yeşildi, ama site değişmedi. `git log origin/odev9/241478003-ilk-yardim --oneline -3` ile düzeltmenin GitHub'a hiç push edilmediğini, ardından canlı API'ye `curl` ile doğrudan istek atarak canlıda hâlâ eski kodun çalıştığını gördüm. Sebep, Vercel'in Production Branch ayarının `main` kalmasıydı.

