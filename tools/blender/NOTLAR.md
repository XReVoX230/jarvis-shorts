
## 2026-12-22 Berat geri bildirimi
- Mincemeat: kamera sarsıntısı (shake 0.03) yüzünden sabit ekran yazıları kayıyormuş gibi algılandı.
- Sonraki videolarda: shake <= 0.015, hareketi arka plan nesnelerinden (motes, kuşlar, yürüyen karakterler) al; stext pop-in zıplamasını yumuşat.

## 2026-12-22 claude-animated-shorts (mromidev, MIT) incelemesi - Blender'a taşınacak teknikler
- Kod temiz: ağ/anahtar yok, sadece ffmpeg. Remotion+three.js; kurmuyoruz, teknikleri alıyoruz. Kanalın görünümünü KOPYALAMA.
- Kamera: elde sallanma YOK. 18-40 karelik yumuşak süzülme; her sabit planda %0.15-0.35/kare yavaş yaklaşma. Sarsıntı sadece çarpma anında, 7 karede söner.
- Derinlik: yakın/orta planlarda arka plan bulanık (sürenin ~1/3'ü), genel planlar net. Sis rengi = ufuk rengi.
- Işık: gündüz sıcak ışık + soğuk gölge; gün batımı alçak arka ışık + mor-mavi gölge. Duvar/zemin renkleri soluk, karakter canlı.
- Karakter: göz kırpma 0.5-2.3 sn'de bir, 4 kare. Ayak altında temas gölgesi. Görsel tepki kelimeden 0-3 kare önce.
- Çekimlerin ~1/3'ünde kameraya yakın ön plan nesnesi.

## 2026-12-22 Goal Lore izleyici tutma (vidIQ)
- Christmas Enemies (42 sn): 8,4 sn %100 -> 11,3 sn %66. Sonra 38. sn'ye kadar sadece %47'ye iniyor (benzer uzunluktakilerden iyi).
- Dog/World Cup (47 sn, az örnek): 8,9 sn %80 -> 12,7 sn %44.
- Ortak nokta: düşüş, kancadan sonraki "tarih + yer" cümlesine denk geliyor (varsayım). 2. cümle tarihle BAŞLAMASIN, 10. saniyeden önce yeni olay olsun, kanca sonu söylemesin.

## Bartram (v2 karakterler)
- ts2_plus.py: V2() karakter, fog(), soft(); renkler sRGB. QA 17.8. Tam render ~36 dk (BLENDED sis yavaş). Altyazı --max=2 + 118pt. Son adım ts2_grade.py.
- Berat onayı: hazır kit karakterleri yok, benzer kalitede kendi karakterlerimiz.

## Pudding (Lorebyte, am_puck)
- QA 21.9, render ~12 dk. Lorebyte sesi artık am_puck. PC açıkken CS2/FACEIT çalışıyorsa Blender ve bilgisayar kontrolüne DOKUNMA.

## Barbados (Goal Lore)
- QA 21.7, render ~9 dk (cull + seyirci birleştirme). Kalabalık sahnede finalize sonrası cull(SHOTS) çağır; ortak futbol parçaları ts2_football.py.

## Uzun video (16:9) — "What If You Were Born as..." serisi
- Örnek: Born in Lore (oyun karakterleri, 7-15 dk, "sen" anlatımı). Biz gerçek, ölmüş tarihî kişilerle yapıyoruz.
- ts2_long.py: yatay ayar, hero/patch/nohand/sign/bang/aeroplane, split_wide, yan yazı (stext x=). Bölümler ts2_uk1.py, uk2...
- tools/ts2_hud.py: can barı + yıl/yaş katmanı + yatay altyazı (ci/uk_hudN.json).
- Zamanlama: bölüm sonlarında 0.75 sn, diğer satırlarda 0.28 sn boşluk. Bölüm 1 = satır 0-10 = kare 1-1864.
- Yere düşen karakterde lie(t) çağır (yoksa kameraya yan döner, çizgi gibi görünür).
- Uzun bölümde (>3000 obje) render_parts.py kullan: sahneleri harf önekine göre bölüp gereksiz objeleri siler.
- _poly/PL/C/R objeleri 90° dönük: bunlara çocuk BAĞLAMA (çizgi gibi görünür). Çocuklar için EM ya da onhand() kullan.
- Berat'ın uzun video notları (uygulandı, sonrakilerde baştan yap): koltukta karakter GERÇEKTEN otursun (armchair + sit), araçta sadece kafa görünsün, "içeride" olan sahne içeride görünsün (tünel/kale: ön katman + arka plan), kurtarma/çekme gibi fiilleri göster, yazan kalem iz bıraksın (scribble), vurulan karakter hücumda vurulsun. Deniz kumsalda yatay çokgen olmalı (dik dalga kumun altından çıkıyor).

## 24 Aralık: 149 Own Goals (ts2_emyrne.py)
- stext y en fazla ±0.47 (üstü kesiliyor); hızlı sayaçta show yerine span(o, f0, f1).
- Plan: uzun videodan (unkillable) 2-3 dikey Short, sonunda "Full story on the channel". Sahneler dikey yeniden çekilir, kırpılmaz.
- Goal Lore uzun video adayı: "What If You Were Born as the Goalkeeper Who Broke His Neck?" (Trautmann). Kapak B tarzı (Lorebyte) ileride denenecek.

## Uzun videodan dikey Short (ts2_tunnel.py, örnek)
- Uzun bölümün kaynağı dilimlenip exec edilir, stext kapatılır, dikey kamera + SEG listesi; aynı kareler iki açıdan gerekirse PASS 1/2. render_segs(100, 16, "full", only=(...)) sadece bozuk parçaları yeniler. Parçalar concat edilir.
- 16:9'dan gelen sakin sahneler dikeyde testi geçmez: zıplama, kamera itişi ve parça başına 2 çekim ekle. Ek kod bloğunda X'i yeniden ata.

## 24 Aralık: prens (ts2_prince.py), ayı (ts2_bear.py), profil/banner (ts2_avatar.py, ts2_banner.py)
- İlk kare kuralı: ses kapalıyken tuhaflık 1. karede görünmeli (yazı f0=-12, ifadeler f=1; ex negatif kare kabul etmiyor).
- Bear sınıfı: ifade değiştirirken children_recursive gizlenmeli (konturlar ayrı obje). prince(): elbise + örtü.
- Profil: L2 (kaşif + hayalet) ve G3 (kafasında top). Uzun video sesi Goal Lore için bm_fable (Berat'ın tercihi).
- Goal Lore sesi 24 Aralık'tan itibaren bm_fable (Berat seçti). Ses değişince görüntü bozulmasın: her cümle atempo ile eski süresine çekilir, words.json oranlanır.

## 26 Aralık 2026
- KANAL SESLERİ KİLİTLİ (Berat seçti, en az 20 video değişmez): Goal Lore = bm_fable (aksiyonlu, 1.06-1.2 hız), Lorebyte = bm_lewis (26 Aralık Berat kesin karar: yankısız, hızlı).
- Senaryo json: speeds / pitches / gaps / voices listeleri cümle bazında çalışır.
- Bozuk sahne: tüm video yerine sadece kare aralığını render et (seg_a.mp4), ffmpeg trim+concat ile tak.
- Karakter düşürme: ts2_kaiser.py pivot()/fallover(). Güvercin: ts2_pigeon.py class Pig.
- Hook dersleri: ilk cümle "sen + tehlike", cevap son 10 saniyede, "gerçek oldu" 1-2 sn. Hedef izlemeye kalan %70.
- HIZ (Berat 26 Aralık): Lewis yankısız, yavaş değil. Hedef 210-225 kelime/dk, 35-40 sn (rakipler 200-243). speeds ~1.12-1.28, tempo 1.1, gaps en fazla .06.
- Ses değişince yeniden render yok: tools/ts2_warp.py cümle cümle zaman oturtur.
- YouTube transkripti kredi yemeden: /watch?v=ID sayfasında "Transkripti göster" (her videoda düğme çıkmıyor).
- 30 Aralıktan itibaren her Shorta bir komik/saçma an ("arkadaşına atar mısın?" testi). 5 video denenecek, hiçbiri 3.000 geçmezse tarz/konu değişir.

## 3D tarz (ts3_kit.py, 27 Aralık)
- Guy sınıfı: IK kollu/bacaklı 3D karakter; hareketler `set(hl=..., mouth=...)` izleriyle, `bake()` ile işlenir. grip=(1,1) yumruk.
- 1080p kare yaklaşık 1 sn; 45 sn'lik video 20-25 dk. Raytracing açık kalsın.
- $33M yazısı kamera uzaklaşmadan önce kenardan taşıyor: tam videoda kamera önce açılacak.
- Instagram araştırması: küçük hesaplarda 3D tuhaf tarih hikâyeleri patlıyor (domuzlu tuvalet 11,9M, kafasız tavuk 4,3M, yarasa bombası 647K).
- Rakip kare incelemesi (domuz 27 sn, tavuk 43 sn, yarasa 29 sn, dede 56 sn, palamut 69 sn): ilk karede olay; baş rol tuhaf nesne, yüz geri planda; 1-3 sn'de bir görüntü değişimi; çok yakın çekim ve kesit; yığın hissi; küçük beyaz altyazı.
- ts3_soda_hook.py: 6,4 sn'de 5 çekim. Kesmelerde cutfix() şart (hareket bulanıklığı sızar). Toz küresi kullanma, debris() kullan. Alevin rengi AgX'te pembeleşiyor, emisyonu düşük tut.
- Blok karakter: ts3_karakter.py blok(). Berat'ın örneği @worldsfromrusty (Roblox hikâyesi, 177 sn, sinema ışığı, bölümlü kurgu). Kendi blok tasarımımız kullanılır, Roblox avatarı/logosu değil.

## "In this town..." serisi (Instagram, 27 Aralık)
- Uydurma kasaba + kendi blok kadromuz: ts3_kasaba.py cast('kid','mom','dad','sis','gary','mayor'), tower()/grow() ile kat ekleme, street().
- 1. bölüm: ci/ts3_lie.json (her yalanda ev bir kat uzar). Karakter başına ayrı ses: çocuk/anlatıcı am_puck, baba am_michael, abla af_nova, anne af_heart.
- YouTube Lorebyte gerçek hikâyede kalır (sırada 3D Pepsi jeti).

## 28 Aralık: Shorts eğri analizi (Studio, 8 video)
- Ortak hata: 5-13. sn'de 24-44 puan kayıp. En az kaybeden Barbados (24) ve 149 gol (30): olayın içinde kalıyor. En çok: ayı, tünel (44): kancadan sonra geçmişe dönüyor.
- KURAL: 2. cümle tarih/geçmiş ile başlamaz, olay devam eder. Tarih sona yakın tek kelime. "Sen şusun, kaybedersin, neden?" kalıbı her videoda kullanılmaz. Son: soru yerine ilk cümleye bağlanan cevap/vuruş.
- İzlemeye devam: 149 gol %70, tünel 66, puding 64, Barbados 63, prens 62, Bartram 57, kutu 55, ayı 50.
- Eğri okuma: /video/ID/analytics/hub_engagement, line-series path'i yüzdeye çevrilir.
