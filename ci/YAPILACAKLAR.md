# JARVIS yapılacaklar (Pazartesi 21 Aralık, token yenilenince)

1. ✅ **WhisperX eklendi (21 Ara)** — `tools/ts2_align.py`, cfg'de `"tempo":1.07` → kırpma+hızlandırma workflow'da; altyazı: `ts2_subs.py ... --words=words.json`; Blender: `load_words()` + `wf(beat,'kelime')`. Eski not: (m-bain/whisperX, BSD) — kelime bazlı altyazı senkronu
   - `.github/workflows/ts2-ses.yml`: Kokoro'dan sonra `pip install whisperx`, CPU + `compute_type=int8`, model `base`/`small`
   - Her `bN.wav` için kelime zamanları → `words.json` (release'e ekle)
   - `tools/ts2_subs.py`: words.json varsa gerçek kelime zamanlarını kullan, yoksa eski tahmin
   - Karakter ifade/ağız değişimlerini kelime zamanlarına bağla (ts2_story)
2. **Hafta sonu kontrolü:** 20 Ara Lorebyte + 21 Ara Goal Lore boşlukları, izlenmeler (dil/kategori düzeltmesinin etkisi), 2D videoların performansı
3. **Otomatik üretim kuralları:** aynı konu tekrarı engeli (ör. "Goalkeeper With 131 Goals" tekrar üretildi), aynı format en fazla 2 gün üst üste, hook ≥62 + motion_qa zorunlu
4. Lorebyte günlük Short'un 14 ve 17 Aralık'ta neden atlandığını araştır
5. Otomatik üretim: motion_qa'dan geçmeyen videoyu gönderme; "A TRUE STORY" etiketi sadece gerçek hikayelerde (18 Ara korku Short'u: durgun %90, 'A TRUE STORY?' yazıyordu) ✅ (21 Ara: kapı + konu tekrarı kapısı eklendi)
