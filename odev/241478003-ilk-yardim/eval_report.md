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
