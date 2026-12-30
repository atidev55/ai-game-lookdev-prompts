---
name: lookdev-6layer-reel
description: Build AAA 6-Layer Game Lookdev progression videos & real-time Unity/Godot/Blender scenes ("Aynı kod, sadece 6 grafik katmanı" — Medieval, Racing, Cyberpunk, Sci-Fi, Boss Arena, etc.) with real Mixamo mocap, Poly Haven 2K PBR, natural 1.0x Turkish VoxCPM2 narration, and branded channel outro. Trigger whenever the user asks for a 6-layer lookdev game showcase video, "medival gibi yeni video yap", or "/lookdev-6layer-reel".
---

# AAA 6-Layer Game Lookdev & Reel Pipeline (`@ati_dev_ig`)

## When to Use
Use this skill whenever the user wants to create a high-impact **6-Layer AAA Game Lookdev Progression Reel** (like our Medieval Elden Ring or Racing Porsche videos) OR build the underlying real-time 3D scene for Unity/Godot/Blender.

## Core Non-Negotiable Architecture
1. **Strict 6-Layer Progression (Same Camera & Same Mechanics):**
   - **Hook (0–3.5s):** Climax Layer 6/6 action hit (`9999 KRİTİK!` / drift burst).
   - **Layer 0 (Boxy AI):** Flat greybox primitives showing what a naive first AI prompt outputs.
   - **Layer 1/6 (High-Poly & Real Mocap):** Real sculpted/high-poly hero models + **REAL Mixamo `.fbx` motion capture** (NEVER procedural stiff stick-figure arm angles!). Apply 2-bone analytical IK for two-handed weapon grips, plant boots flat on ground, remove clipping arm shields.
   - **Layer 2/6 (2K PBR Materials):** Poly Haven CC0 2K Albedo + Roughness + Normal maps; weathered hammered metal (`Metallic 0.90`, `Roughness 0.18–0.40`), oiled leather, rough stone — ZERO plastic or pastel toy colors.
   - **Layer 3/6 (Procedural Scattering & Hit Feedback):** Grounded grass/rocks/barrels/lanterns/banners (zero clipping) + spring recoil, sparks, debris, micro camera shake synced to exact impact frame.
   - **Layer 4/6 (Volumetric Lighting / Shadows):** Fix EEVEE Next shadow buffer overflow (`shadow_pool_size = "1024"`, `shadow_resolution_scale = 0.85`), add Contact AO under tires/boots, and bounded volumetric scatter (`Density 0.0075`, `Anisotropy 0.85`) for crisp godrays.
   - **Layer 5/6 (Weather, Wetness & VFX):** Wet glossy ground (`Roughness 0.03–0.24`, raytraced reflections), translucent upward-licking fire ribbons / world-space tire smoke, thin rain, tapered embers.
   - **Layer 6/6 (Cinema Grade & DoF):** Teal & Orange color contrast, `AgX - High Contrast`, subtle highlight bloom, `f/1.8` shallow Depth of Field, heroic victory pose.
2. **Natural 1.0x Voiceover Tempo (NEVER Rush/Speed-Up Voice!):**
   - Synthesize Turkish voiceover with **VoxCPM2** (`benim_sesim_8s.wav`, Eco Mode `IDLE_PRIORITY_CLASS`, `timesteps=8`, GPU `<= 62°C`).
   - **NEVER squeeze natural speech with `atempo > 1.05`!** Let the video duration expand naturally (35–55s is ideal!) by pacing idle frames smoothly around 1.0x real-time combat hits so narration breathes naturally.
   - Always end with `"Tüm promptlar ve repo adresleri açıklamada."` + user's real **`begen_kaydet_outro.wav`** (`"Videoyu beğenip kaydetmeyi unutmayın."`).
3. **Branded 4-Platform Channel Outro Card:**
   - Official authentic brand icons (Wikimedia PNGs — NEVER AI-garbled icons!) + exact handles:
     - Instagram: `@ati_dev_ig`
     - TikTok: `@ati_dev`
     - YouTube: `@ati_dev`
     - Facebook: `Atidev`
   - Feature the channel mascot (`kapakicinkarakter-removebg-preview.png` or seasonal variant like Santa Hat for New Year).
4. **Mandatory Anti-Illusion Verification & Thermal Discipline:**
   - Always run GPU tasks **strictly sequentially** (Blender -> Composite -> VoxCPM2) with `BelowNormal` / `IDLE` priority and thermal guard `<= 62°C`.
   - Before final render & before certifying, inspect **1:1 macro crops** (hands/weapon grip, tire/boot ground contact shadows) + an **8-frame consecutive motion strip** + listen to the final WAV via `read_file`.
   - Pair with `/ultra` Triple-Lens Independent Critics (`>= 9.0/10` PASS across Technical, Reference, and Micro-Detail Detective).
