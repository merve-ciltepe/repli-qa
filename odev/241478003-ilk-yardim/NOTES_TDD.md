test_empty_input_skips_llm testi 9225a49 commit'inde kırmızı değildi; boş girdi kontrolü Kod Morgu'dan uyarlanan router.py'de zaten vardı. Bu, eski commit'lere geçip pytest çalıştırılarak fark edildi. Telafi olarak 500 karakter sınırı davranışı gerçek bir kırmızı→yeşil döngüsüyle eklendi.
ab2f2e7 yeşil commit'inde tests/test_slides.py içindeki slayt ayırıcısı (re.split yerine md.split("\n---\n")) son klip slaytının değerlendirme slaytıyla birleşmesini önlemek için düzeltildi; assertion gevşetilmedi.

