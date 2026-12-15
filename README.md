> **Şablon kopya.** Bu depo KOMUTA'nın temiz bir kopyasıdır: kişisel kanal listesi, anahtarlar, videolar ve kişiye özel modüller çıkarıldı.
> Kendi hesabına "Use this template" ya da fork ile al, `config/channels.example.json` dosyasını `config/channels.json` olarak kopyalayıp kendi kanallarını yaz,
> `.env.example` içindeki değişkenleri Railway'de kendi anahtarlarınla doldur. `GITHUB_OWNER` değişkenine kendi GitHub kullanıcı adını yaz.

# ⚡ KOMUTA

Telefondan tek tuşa basılı tutarsın → bütün YouTube kanallarında aynı anda video üretimi başlar →
her video hazır olunca telefonuna bildirim gelir: **"Paylaşılsın mı?"** → Paylaş / Zamanla / Yeniden üret / Reddet.

Sen onaylamadan **hiçbir şey yayınlanmaz.**

```
 Telefon (panel)  ──►  KOMUTA sunucusu (bulutta, 7/24 açık)  ──►  YouTube
                          │   ├─ Claude: senaryo, başlık, açıklama, etiket
                          │   ├─ Gemini: seslendirme, görsel, video klip (Veo)
                          │   └─ ffmpeg: montaj + altyazı + kapak
                          ▼
                 Bilgisayar ajanı (isteğe bağlı) — PC açıksa klasördeki
                 hazır videoları ya da kendi programını kullanır
```

## Kanal türleri (`config/channels.json`)

| `pipeline` | Ne yapar |
|---|---|
| `claude` | Claude senaryoyu yazar, Gemini seslendirir ve görselleri üretir, video birleştirilir. Gemini anahtarın yoksa `"visuals": "svg"` ile görselleri de Claude çizer. |
| `gemini` | Claude sahneleri tarif eder, **Gemini (Veo) videoyu üretir**, Claude başlığı yazıp paylaşır. |
| `upload` | **Sadece paylaşır.** Videoyu telefondan yüklersin ya da bilgisayar ajanı klasörden alır; Claude başlık/açıklama yazar. |

`format`: `short` (dikey Shorts) ya da `long` (yatay). Uzun videolarda `minutes` ile süre verilir.
Her kanal için `topic` (konu) ve `style` (üslup) ne kadar net olursa videolar o kadar iyi olur.
`config/channels.example.json` dosyasını `config/channels.json` olarak kopyala, 7-8 kanalını yaz.

## Hızlı deneme (anahtar gerekmez)

```bash
npm install
npm run demo        # http://localhost:8080  şifre: demo
```
Sahte videolarla bütün akışı görürsün, YouTube'a hiçbir şey gitmez.

## Gerçek kurulum

### 1) Anahtarlar
- **Claude:** console.anthropic.com → API Keys
- **Gemini:** aistudio.google.com → Get API key (Veo ve Imagen için faturalandırma açık olmalı)
- **YouTube:** console.cloud.google.com → yeni proje → *YouTube Data API v3*'ü etkinleştir →
  *OAuth consent screen* (External, kendini test kullanıcısı olarak ekle) →
  *Credentials → OAuth client ID → Web application* →
  Authorized redirect URI: `https://SUNUCU-ADRESIN/oauth/callback`

`.env.example` → `.env` olarak kopyala ve doldur.

### 2) Sunucuyu bulutta çalıştır (bilgisayar kapalıyken de çalışsın diye)
Herhangi bir Docker destekli yer olur: Railway, Render, Fly.io, Hetzner/DigitalOcean VPS.
```bash
docker build -t komuta .
docker run -d --name komuta -p 8080:8080 --env-file .env -v komuta-data:/app/data --restart unless-stopped komuta
```
`data` klasörü kalıcı olmalı (YouTube bağlantıları ve geçmiş orada).
HTTPS gerekir — Railway/Render/Fly bunu kendisi verir.

### 3) Telefona kur
- Telefonda `https://SUNUCU-ADRESIN` aç → şifreyi gir
- iPhone: Paylaş → **Ana Ekrana Ekle** · Android: ⋮ → **Uygulamayı yükle**
- Her kanalda **YouTube bağla**'ya bas, o kanalın Google hesabını/marka hesabını seç.

### 4) Bildirimler
Telefona **ntfy** uygulamasını kur → `.env`'deki `NTFY_TOPIC` adına abone ol.
Video hazır olunca bildirim gelir, dokununca doğrudan o videonun onay ekranı açılır.

### 5) Bilgisayar ajanı (isteğe bağlı)
PC'deki klasörlerden ya da kendi programından video gelecekse:
```bash
cp agent/agent.config.example.json agent/agent.config.json   # doldur
node agent/pc-agent.js
```
- `folder`: klasördeki en eski videoyu alır, gönderdikten sonra `gonderildi`'ye taşır.
  Videonun yanına aynı isimde `.txt` koyarsan Claude başlığı yazarken o notu kullanır.
- `command`: kendi programını çalıştırır (ör. `python uret.py`), çıkan videoyu gönderir.
- Bu kanallarda `channels.json` içinde `"pipeline": "upload", "source": "pc"` olmalı.
- PC kapalıysa iş "Bilgisayar bekleniyor" olarak kalır, PC açılınca kendiliğinden devam eder.
- Windows açılışında çalışsın: `npm i -g pm2 pm2-windows-startup` → `pm2 start agent/pc-agent.js --name komuta` → `pm2 save`.
- PC'yi uzaktan açmak için BIOS'ta Wake-on-LAN'ı aç, router uygulamandan ya da akıllı prizle (BIOS'ta "AC gelince aç") tetikle.

## Ek özellikler
- `AUTO_GENERATE_AT=09:00` → her gün o saatte bütün kanallarda kendiliğinden üretir (paylaşmadan önce yine sorar).
- `MAX_PARALLEL=3` → aynı anda kaç kanal üretilsin (API limitleri için).
- Panelde "Bu seferlik not" → ör. *"Cumhuriyet Bayramı temalı"* yazarsan o turdaki tüm videolar ona göre yazılır.
- Claude son 30 başlığı görür, aynı konuyu tekrarlamaz.
- Yüklenen her videoda YouTube'un "yapay zekâ ile üretilmiş içerik" beyanı otomatik işaretlenir.

## Maliyet ve limitler (kabaca)
- YouTube API günlük kotası 10.000 birim; bir yükleme ~100 birim tutar → günde rahat 50+ video.
  Yeni projelerde Google ilk başta yüklenen videoları özel tutabilir; kanal doğrulaması/denetim gerekebilir.
- En pahalı kısım Veo (Gemini video). `gemini` kanallarında `maxClips` ile klip sayısını sınırla.

## Klasörler
```
server/        sunucu, üretim hatları, YouTube, bildirim
public/        telefon paneli (PWA)
agent/         bilgisayar ajanı
config/        kanal listesi
data/          çalışma verisi (git'e koyma)
```
