# ⚔️ Orta Çağ Şövalye — 6 Katmanlı AAA Lookdev Prompt Seti (Türkçe)

Aşağıdaki 6 promptu sırayla **Unity (URP/HDRP)**, **Godot 4**, **Three.js** veya **Blender** projen üzerinde kullandığın yapay zeka kodlama ajanına (Antigravity, Claude Code, Cursor, Codex vb.) ver. **Her katmandan sonra ekran görüntüsü alıp onaylamadan bir sonraki katmana geçme.**

---

## 🧱 Katman 0 — Başlangıç (İlk Promptun Ham Hali)
> Basit oyun mekaniğini önce kaba küp/kapsül (greybox) objelerle çalıştır: şövalye hareketi, saldırı tuşu, eğitim kuklası can barı (`HP`) ve hasar sayacı (`380` / `9999 KRİTİK!`).

---

## 1️⃣ Katman 1/6 — High-Poly Sculpting & Gerçek Mocap Animasyon
```text
Greybox küp şövalyeyi, eğitim kuklasını ve düz zemini yüksek poligonlu gerçek orta çağ modelleriyle değiştir:
- Şövalye için gerçek zırh silüetli humanoid rig kullan; prosedürel kodla kol döndürmek yerine Mixamo 'Great Sword Pack' (idle, slash, power up) mocap animasyonlarını retarget et.
- İki elle kabza tutuşu için sol eli alt kabzaya 2-bone IK ile kilitle; bot tabanlarını zemine düz basacak şekilde hizala (havada süzülme veya kayma olmasın).
- Eğitim kuklasına gerçekçi çuval gövde, ahşap çapraz direk, saman demetleri ve metal Salet miğfer ekle.
- Arka plana kemerli gotik taş kale avlusu, demir portcullis parmaklıkları ve uzak kule/vadi ufku kur (arka planda boş uçurum kalmasın).
- İlk aşamada tüm sahneye nötr mat kil (Clay) materyali ve tek yönlü sert güneş ışığı uygula ki silüet, oranlar ve gölge açıları net kontrol edilebilsin.
```

---

## 2️⃣ Katman 2/6 — PBR Dark Steel & 2K Kale Taşı
```text
Kil (clay) materyali kaldır ve tüm sahneyi fiziksel tabanlı 2K PBR dokularla (Poly Haven CC0) giydir:
- Zemin: 2K Arnavut kaldırımı (cobblestone) Albedo + Roughness (0.38–0.88) + Normal map (güçlü mikro kabartma).
- Kale kemeri ve duvarlar: 2K yıpranmış kale tuğlası ve yosunlu taş duvar dokuları.
- Şövalye zırhı: Oyuncak/plastik görünümü kesinlikle kaldır; dövme koyu gunmetal çelik (Metallic: 0.90, Roughness: 0.18–0.40, hafif bump + clearcoat), yağlı siyah deri eldivenler ve yıpranmış koyu pelerin kullan.
- Büyük kılıç: İşlemeli Şam çeliği namlu (Metallic: 0.96, Roughness: 0.16) ve deri sarılı kabza.
- Eğitim kuklası: Dokulu çuval bezi (burlap weave), eskimiş meşe ahşabı ve aşınmış kırmızı hedef tahtası.
```

---

## 3️⃣ Katman 3/6 — Procedural Scattering & Canlı Vuruş Tepkisi
```text
Sahnedeki steril "boş zemin" hissini kırmak için prosedürel çevre dağıtımı ve fiziksel vuruş tepkisi ekle:
- Taş aralıklarına ve duvar diplerine farklı ölçek ve açılarda ot kümeleri, yosunlu kayalar ve yere oturan çalılar yerleştir (sancaklara veya karakter yoluna taşmasın).
- Avlu yanlarına meşe variller, pirinç fenerler, yaslanmış orta çağ kalkanı ve kemer yanlarına kumaş kıvrımlı koyu kırmızı kale sancakları ekle.
- Kılıç kuklanın göğüs hedefine tam temas ettiği karede: kuklaya sönümlenen yaylı geri tepme (spring recoil), uçuşan saman parçaları, hafif kamera sarsıntısı (camera shake) ve '380' / '9999 KRİTİK!' hasar tepkisi bağla.
```

---

## 4️⃣ Katman 4/6 — Volumetric Crepuscular Godrays (Hacimsel Işık)
```text
Ortam ışığını kısarak dramatik ışık-gölge kontrastı ve kemer parmaklıklarından süzülen altın ışık huzmeleri (godrays) ekle:
- Sadece avlu hacmini kapsayan sınırlı bir Volumetric Scatter alanı ekle (Density: 0.0075, yüksek ileri saçılım Anisotropy: 0.85 — sahneyi gri sise boğmasın).
- Kale kemeri ve demir portcullis parmaklıklarının arkasından çapraz aşağı bakan keskin bir altın spot/güneş ışığı yerleştirerek taş zemine uzanan net ışık şeritleri oluştur.
- HDRI çevre parlaklığını ~0.42 seviyesine çekerek ışık huzmelerinin ve parmaklık gölgelerinin ön plana çıkmasını sağla.
```

---

## 5️⃣ Katman 5/6 — Storm, Wet Stone & Blazing Sword VFX
```text
Sahneyi fırtınalı alacakaranlık atmosferine ve gerçek zamanlı ateş/ıslaklık efektlerine yükselt:
- Islak zemin: Arnavut kaldırımı Roughness aralığını 0.03–0.24'e düşür ve gerçek zamanlı yansımaları (Raytracing / SSR) aç ki ateş ve meşaleler ıslak taşlarda parlasın.
- Alevli büyük kılıç: Beyaz kapsül gibi görünmeyen, yarı saydam yukarı yalayan ateş şeritleri (koyu kızıl → erimiş turuncu → altın çekirdek) + kılıç ortasına bağlı titreyen dinamik turuncu Point Light ekle.
- Kemer yanındaki demir mangallara canlı alev ve dinamik ışık bağla; sahneye ince yarı saydam yağmur çizgileri, süzülen kor parçacıkları ve kılıç vuruşunda erimiş hilal izi (molten slash arc) + kıvılcım patlaması ekle.
```

---

## 6️⃣ Katman 6/6 — Elden Ring Cinema Grade & Alan Derinliği
```text
Son sinematik cilayı (Post-Processing & Kamera) uygula:
- Renk Dengesi (Teal & Orange): Gökyüzü ve arka ay ışığını derin gece mavisi/çivit tonuna çek; kılıç, mangal ve kıvılcım ateşlerini sıcak turuncu bırakarak sıcak-soğuk kontrastı maksimize et.
- Şövalyenin koyu çelik zırh kenarlarının karanlıkta kaybolmaması için soğuk mavi-gümüş bir Rim Light ekle.
- Tone Mapping: AgX (High Contrast) veya ACES Filmic; ateş ve kıvılcımlar için yumuşak optik highlight bloom uygula.
- Kamera: 34mm lens üzerinde f/1.8 alan derinliği (Depth of Field — odak şövalye ve kuklada, uzak kale kemeri yumuşak bokeh) ve vuruş anlarında mikro kamera sarsıntısı ekle.
```

---

## ✅ Kalite Kontrol (Kendini Kandırma Testi)
Her render veya oyun build'i sonrası mutlaka şu **3 yakın çekim kontrolünü** yap:
1. **1:1 El/Kabza Yakın Çekimi:** Bilek ters dönük mü? Parmaklar kabzayı sarıyor mu? Kalkan/zırh kılıca giriyor mu?
2. **8 Karelik Ardışık Hareket Şeridi:** Ayaklar yerde kayıyor mu, yoksa diz büküp ağırlık aktararak mı savuruyor?
3. **Zemin Teması:** Karakter ve objeler havada yüzüyor mu, altlarında temas gölgesi (Contact AO) var mı?
