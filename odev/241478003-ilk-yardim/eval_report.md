# Eval Raporu — `241478003-ilk-yardim`

- **Tarih:** 2026-12-17
- **Altın Test Seti:** 32 soru (`tests/golden_eval.json`)
- **Top-1 Doğruluk:** %71.9 (23 / 32)
- **Geçersiz `clip_id` Oranı:** %0.0
- **Fallback Oranı:** %40.6 (13 / 32)
- **Katman Dağılımı:** `fallback`: %40.6, `keyword`: %43.8, `llm`: %15.6
- **Ortalama Gecikme:** 1255.61 ms · **p95 Gecikme:** 3438.3 ms
- **Sorgu Başına Ortalama Token:** 277.3 giriş / 18.8 çıkış
- **Sorgu Başına Ortalama Maliyet:** \$0.000130 (Kaynak: Google AI Studio `gemini-3.5-flash-lite` liste fiyatı — giriş \$0.30/1M, çıkış \$2.50/1M token)

## Bonus: Yalnızca Anahtar Kelime vs. Kural + LLM Kıyaslaması

| Yöntem | Top-1 Doğruluk | Ortalama Gecikme | p95 Gecikme | Sorgu Başına Maliyet |
|---|---:|---:|---:|---:|
| Yalnızca Anahtar Kelime | %62.5 | 3.53 ms | 6.97 ms | \$0.000000 |
| Kural + LLM (`gemini-3.5-flash-lite`) | %71.9 | 1255.61 ms | 3438.3 ms | \$0.000130 |

## Yanlış Seçilen Sorular

- **Q01** (`normal`): "Yemek yerken boğazına bir şey kaçan yetişkine Heimlich manevrası nasıl yapılır?" → Beklenen: `HEIMLICH_YETISKIN_01`, Seçilen: `FALLBACK_112` (`fallback` — İlk yardım alanı dışı soru; güvenli 112 fallback.)
- **Q05** (`normal`): "Çocuğumun burnu aniden kanamaya başladı, başını öne mi eğeyim?" → Beklenen: `BURUN_KANAMASI_01`, Seçilen: `DIS_KANAMA_01` (`keyword` — LLM başarısız (TimeoutError); zayıf kural adayı seçildi (DIS_KANAMA_01).)
- **Q11** (`normal`): "Piknikte arı soktu, iğnesi deride kalmış nasıl çıkarılır?" → Beklenen: `ARI_SOKMASI_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q12** (`normal`): "Sokak köpeği bacağımı ısırdı, yarayı nasıl temizlemeliyim?" → Beklenen: `KOPEK_ISIRMASI_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q18** (`boundary`): "gözüme demir çapağı kaçtı" → Beklenen: `GOZE_CISIM_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q25** (`variant`): "bayilmis gibi ama nefesi var yan mi yatirayim" → Beklenen: `KOMA_POZISYONU_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q28** (`variant`): "bebeğim boğuluyor" → Beklenen: `BEBEK_TIKANMA_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q29** (`variant`): "bebegin bogazina bir sey kacti" → Beklenen: `BEBEK_TIKANMA_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)
- **Q30** (`boundary`): "1 yaşındaki çocuk nefes alamıyor" → Beklenen: `BEBEK_TIKANMA_01`, Seçilen: `FALLBACK_112` (`fallback` — LLM başarısız (TimeoutError); güvenli 112 fallback.)

> **Not:** Türkçe ek kuralları golden eval'deki hatalı sorular incelenerek eklendi; bu yüzden aşağıdaki held-out sette ayrıca ölçüldü.

## Held-out set (golden eval'den bağımsız, sonradan yazıldı)

- **Koşu 1:** Top-1 **%25.0 (3 / 12)** · p95 **1867.7 ms** · Katmanlar: `fallback` %91.7, `keyword` %8.3 (`llm` %0.0 — 9 `TimeoutError`, 1 `HTTP 503`)
  - Yanlışlar: `H01` (`BURKULMA_01` / `FALLBACK_112` / `fallback`), `H02` (`KALP_KRIZI_01` / `FALLBACK_112` / `fallback`), `H03` (`ZEHIRLENME_01` / `FALLBACK_112` / `fallback`), `H04` (`ARI_SOKMASI_01` / `FALLBACK_112` / `fallback`), `H06` (`SARA_NOBETI_01` / `FALLBACK_112` / `fallback`), `H07` (`KOPEK_ISIRMASI_01` / `FALLBACK_112` / `fallback`), `H08` (`DONMA_01` / `FALLBACK_112` / `fallback`), `H09` (`DIS_KANAMA_01` / `FALLBACK_112` / `fallback`), `H10` (`CPR_YETISKIN_01` / `FALLBACK_112` / `fallback`).
- **Koşu 2:** Top-1 **%58.3 (7 / 12)** · p95 **1866.02 ms** · Katmanlar: `llm` %33.3, `fallback` %58.3, `keyword` %8.3 (4 başarılı LLM, 3 `TimeoutError`, 2 `HTTP 429`)
  - Yanlışlar: `H03` (`ZEHIRLENME_01` / `FALLBACK_112` / `fallback`), `H06` (`SARA_NOBETI_01` / `FALLBACK_112` / `fallback`), `H08` (`DONMA_01` / `FALLBACK_112` / `fallback`), `H09` (`DIS_KANAMA_01` / `FALLBACK_112` / `fallback`), `H10` (`CPR_YETISKIN_01` / `FALLBACK_112` / `fallback`).

