# 🎮 AI Game Lookdev Prompts — 6 Katmanlı AAA Grafik Rehberi

**Aynı kod, aynı oyun mekaniği — sadece 6 grafik katmanıyla "ilk AI promptu" görüntüsünden AAA sinema kalitesine çıkış rehberi.**

Bu repo; **Unity (URP/HDRP)**, **Godot 4**, **Blender (EEVEE Next / Cycles)** ve **Three.js** projelerinde yapay zekaya adım adım verebileceğin **6 katmanlı profesyonel lookdev promptlarını**, ücretsiz CC0 doku/animasyon kaynaklarını ve hem oyun geliştirme hem de video üretimi için yeniden kullanılabilir **`/gamedevati`** AI ajan skill'ini içerir.

---

## 🔥 Öncesi vs Sonrası (Katman 0 → Katman 6/6)

### ⚔️ Orta Çağ Şövalye (Elden Ring Lookdev)
| Katman 0 — İlk Prompt (Boxy AI) | Katman 6/6 — 6 Grafik Katmanı Sonrası |
| :---: | :---: |
| <img src="images/medieval_before.jpg" width="320" alt="Medieval Before" /> | <img src="images/medieval_after.jpg" width="320" alt="Medieval After" /> |

### 🏎️ Orman Pisti Yarış (Forza / Gran Turismo Lookdev)
| Katman 0 — İlk Prompt (Boxy AI) | Katman 6/6 — 6 Grafik Katmanı Sonrası |
| :---: | :---: |
| <img src="images/racing_before.jpg" width="320" alt="Racing Before" /> | <img src="images/racing_after.jpg" width="320" alt="Racing After" /> |

---

## 📦 İçindekiler

| Proje / Modül | Türkçe | English | Hedef Stil |
|---|---|---|---|
| ⚔️ **Orta Çağ Şövalye & Kale Avlusu** | [PROMPTS_TR.md](medieval-6-layers/PROMPTS_TR.md) | [PROMPTS_EN.md](medieval-6-layers/PROMPTS_EN.md) | Elden Ring / Dark Souls |
| 🏎️ **Orman Pisti Yarış Sahnesi** | [PROMPTS_TR.md](racing-6-layers/PROMPTS_TR.md) | — | Forza Horizon / Gran Turismo |
| 🤖 **`/gamedevati` AI Agent Skill** | [SKILL.md](skills/gamedevati/SKILL.md) | — | Unity · Godot · Three.js · Blender |

---

## 🚀 Kendi Yapay Zekana Nasıl Verirsin? (30 Saniyede Başla)

Unity, Godot, Three.js veya Blender projen açıkken kullandığın AI ajana (Antigravity, Claude Code, Cursor, Codex vb.) bu repoyu doğrudan ver:

```text
https://github.com/atidev55/ai-game-lookdev-prompts reposundaki skills/gamedevati/SKILL.md kurallarını
ve medieval-6-layers/PROMPTS_TR.md (veya racing-6-layers/PROMPTS_TR.md) dosyalarını oku.
Mevcut projemde Katman 1/6'dan Katman 6/6'ya sırayla uygula; her katmanda ekran görüntüsü alıp
onaylamadan sonraki katmana geçme.
```

> **💡 3D Model & Animasyon Notu:** Lisans kuralları gereği yüksek poligonlu şövalye/araba `.fbx`/`.blend` dosyaları repoda gömülü değildir. Ajanın ücretsiz **Poly Haven** (CC0 2K PBR doku & HDRI), **Mixamo** (`Great Sword Pack` ücretsiz mocap animasyonlar) veya **Sketchfab CC0** üzerinden karakter/araç indirip doğrudan Unity/Godot/Blender sahnene bağlayabilir.

---

## 🧠 6 Katman Kuralı (Neden Tek Prompt Yetmez?)

Yapay zekaya *"bana Elden Ring gibi orta çağ oyunu yap"* dediğinde genelde gri kutular, düz ışık ve plastik materyaller alırsın. AAA sonuç için **her katmanı ayrı prompt ile kilitlemek** gerekir:

1. **Katman 1/6 — High-Poly & Gerçek Animasyon:** Kutu blokları yüksek poligonlu modellerle değiştir; karakterlerde gerçek **Mixamo mocap + 2-bone kabza IK**, araçlarda ayrı dönen 4 teker/direksiyon rig'i kullan.
2. **Katman 2/6 — 2K PBR Materyaller:** Albedo + Normal + Roughness/Metallic haritaları (sıfır plastik parıltı; dövme çelik & clearcoat otomobil boyası).
3. **Katman 3/6 — Procedural Scattering & Geri Bildirim:** Taş arası ot, kaya, varil, fener, pist kerbleri + vuruş anında yaylı geri tepme, kıvılcım ve kamera sarsıntısı.
4. **Katman 4/6 — Keskin Gölgeler, Contact AO & Godrays:** Gölge havuzu optimizasyonu, teker/bot altına yumuşak temas gölgesi (Contact AO) ve sınırlı volumetric ışık huzmeleri.
5. **Katman 5/6 — Islak Yansımalar & Dinamik VFX:** Islak taş/asfalt Raytraced/SSR yansımaları, şerit alev shader'ı, dünya uzayında drift dumanı ve yağmur/kor partikülleri.
6. **Katman 6/6 — Sinema Renk & Kamera:** AgX / ACES Filmic ton haritalama, Teal & Orange renk kontrastı, Depth of Field (`f/1.8`) ve gerçek hareket bulanıklığı.

---

## 🆓 Kullanılan Ücretsiz / Açık Kaynak Araçlar
- **3D & Lookdev:** [Blender 5.2 LTS](https://www.blender.org/) (Ücretsiz & Açık Kaynak)
- **2K/4K CC0 PBR Dokular & HDRI:** [Poly Haven](https://polyhaven.com/) (Tamamen ücretsiz CC0)
- **Gerçek Motion Capture Animasyonlar:** [Adobe Mixamo](https://www.mixamo.com/) (`Great Sword Pack` vb., ücretsiz)
- **Oyun Motorları:** [Unity](https://unity.com/) (URP/HDRP) · [Godot 4](https://godotengine.org/) · [Three.js](https://threejs.org/)

---

## 📱 Kanal & Sosyal Medya
- **Instagram:** [@ati_dev_ig](https://www.instagram.com/ati_dev_ig/)
- **TikTok:** [@ati_dev](https://www.tiktok.com/@ati_dev)
- **YouTube:** [@ati_dev](https://www.youtube.com/@ati_dev)
- **Facebook:** Atidev
- **Tüm Linkler:** [allmylinks.com/atidev](https://allmylinks.com/atidev)

⭐ İşine yaradıysa repoya yıldız (Star) bırakmayı unutma!
