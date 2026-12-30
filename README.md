# 🎮 AI Game Lookdev Prompts — 6 Katmanlı AAA Grafik Rehberi

**Aynı kod, aynı oyun mekaniği — sadece 6 grafik katmanıyla "ilk AI promptu" görüntüsünden AAA sinema kalitesine çıkış rehberi.**

Bu repo; **Unity (URP/HDRP)**, **Godot 4**, **Blender (EEVEE Next / Cycles)** ve **Three.js** projelerinde yapay zekaya (Claude, Gemini, Codex, Cursor, Antigravity) adım adım kopyala-yapıştır verebileceğin **6 katmanlı profesyonel lookdev promptlarını**, ücretsiz CC0 doku/animasyon kaynaklarını ve yeniden kullanılabilir AI ajan skill'ini içerir.

---

## 📦 İçindekiler

| Proje | Türkçe Promptlar | English Prompts | Hedef Stil |
|---|---|---|---|
| ⚔️ **Orta Çağ Şövalye & Kale Avlusu** | [PROMPTS_TR.md](medieval-6-layers/PROMPTS_TR.md) | [PROMPTS_EN.md](medieval-6-layers/PROMPTS_EN.md) | Elden Ring / Dark Souls |
| 🏎️ **Orman Pisti Yarış Sahnesi** | [PROMPTS_TR.md](racing-6-layers/PROMPTS_TR.md) | — | Forza Horizon / Gran Turismo |
| 🤖 **Yeniden Kullanılabilir AI Skill** | [SKILL.md](skills/lookdev-6layer-reel/SKILL.md) | — | Antigravity / Claude Code / Codex |

---

## 🧠 6 Katman Kuralı (Neden Tek Prompt Yetmez?)

Yapay zekaya *"bana Elden Ring gibi orta çağ oyunu yap"* dediğinde genelde gri kutular, düz ışık ve plastik materyaller alırsın. AAA sonuç için **her katmanı ayrı prompt ile kilitlemek** gerekir:

1. **Katman 1/6 — High-Poly & Silüet:** Kutu blokları gerçek anatomili yüksek poligonlu modeller ve mocap animasyonla değiştir.
2. **Katman 2/6 — 2K PBR Materyaller:** Albedo + Normal + Roughness/Metallic haritaları (sıfır plastik parıltı).
3. **Katman 3/6 — Procedural Scattering:** Zemin/duvar birleşimlerine ot, taş, varil, fener gibi çevre detayları ekle.
4. **Katman 4/6 — Işık & Hacimsel Derinlik:** Gölge havuzu, Contact AO ve kemer/ağaç aralarından süzülen volumetric godray'ler.
5. **Katman 5/6 — Dinamik VFX & Islaklık:** Islak yüzey yansımaları, alevli kılıç / drift dumanı, kıvılcım ve partiküller.
6. **Katman 6/6 — Sinema Renk & Kamera:** AgX / ACES Filmic ton haritalama, Teals & Oranges renk dengesi, Depth of Field (`f/1.8`) ve hareket bulanıklığı.

---

## 🆓 Kullanılan Ücretsiz / Açık Kaynak Araçlar
- **3D & Lookdev:** [Blender 5.2 LTS](https://www.blender.org/) (Ücretsiz & Açık Kaynak)
- **2K/4K CC0 PBR Dokular & HDRI:** [Poly Haven](https://polyhaven.com/) (Tamamen ücretsiz CC0)
- **Gerçek Motion Capture Animasyonlar:** [Adobe Mixamo](https://www.mixamo.com/) (`Great Sword Pack` vb., ücretsiz)
- **Oyun Motorları:** [Unity](https://unity.com/) (URP/HDRP) / [Godot 4](https://godotengine.org/) / [Three.js](https://threejs.org/)

---

## 📱 Kanal & Sosyal Medya
- **Instagram:** [@ati_dev_ig](https://www.instagram.com/ati_dev_ig/)
- **TikTok:** [@ati_dev](https://www.tiktok.com/@ati_dev)
- **YouTube:** [@ati_dev](https://www.youtube.com/@ati_dev)
- **Facebook:** [Atidev](https://www.facebook.com/)
- **Tüm Linkler:** [allmylinks.com/atidev](https://allmylinks.com/atidev)

⭐ İşine yaradıysa repoya yıldız (Star) bırakmayı unutma!
