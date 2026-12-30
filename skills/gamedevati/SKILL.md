---
name: gamedevati
description: Ati Dev's AAA 6-Layer Game Lookdev, Real-Time 3D & Showcase Playbook for BOTH playable games (Unity URP/HDRP, Godot 4, Three.js WebGL/WebGPU, Blender .glb pipeline) AND 6-Layer Lookdev Reels (Medieval/Action-RPG, Racing/Vehicles, Cyberpunk, Sci-Fi, Boss Arenas). Trigger whenever the user invokes /gamedevati, asks to build a game or 3D scene with Ati Dev's medieval/racing quality tactics, or wants a 6-layer lookdev showcase video.
---

# `/gamedevati` — AAA 6-Layer Game Development & Lookdev Playbook (`@ati_dev_ig`)

Use this skill in **two strictly separated modes**:
- **Mode A — Real Playable Games** (Unity URP/HDRP, Godot 4, Three.js WebGL/WebGPU, Blender -> `.glb` / `.fbx` asset pipeline). **IMPORTANT:** When working in Mode A (building a game or 3D scene), **IGNORE Mode B completely** — NEVER run VoxCPM2, NEVER create video outros, subtitles, or social media overlays!
- **Mode B — 6-Layer Lookdev Showcase Reels** ("Aynı kod, sadece 6 grafik katmanı" progression videos — activated ONLY when the user explicitly asks to make a video/reel).

---

## Core Principle: Never Stop at Prompt #1 ("Greybox Syndrome")
AI coding/3D tools default to flat grey boxes, toy plastic shaders, missing shadows, and stiff procedural limbs. `/gamedevati` locks every 3D game or showcase through **6 progressive engineering & lookdev layers**, verified by mandatory close-up inspection.

---

## The 6 Universal Lookdev Layers (Apply to ANY Game Genre)

### Layer 1/6 — High-Poly Silhouettes & Real Rigging / Animation
- **Action-RPG / Characters (Medieval Tactics):**
  - NEVER animate sword swings, punches, or locomotion with stiff Python/code Euler angle guesses!
  - Use **REAL Mixamo `.fbx` motion capture** (`Great Sword Pack`, locomotion packs, etc.) retargeted cleanly onto your character armature (`hide_viewport = False` in Blender so depsgraph evaluates every bone!).
  - **2-Handed Weapon Grip IK:** Lock the secondary hand onto the lower weapon hilt via **2-bone analytical IK** (`upper -> lower -> hilt_target`), curl all finger bones tightly around the grip, and remove any clipping arm-shield islands before skinning.
  - **Flat-Planted Boot Grounding:** Project foot bones horizontally along ground travel direction and clamp lowest foot/sole vertex cleanly to `z = 0.0` (ZERO tiptoeing, ZERO sliding, ZERO floating).
- **Vehicles / Racing (Racing Tactics):**
  - Separate chassis + **4 independently rotating wheels + brake calipers + front steering pivots** (`wheel_spin = distance_traveled / wheel_radius`, `front_steer = road_curvature_angle`).
  - Never glide a static car mesh over asphalt — wheels MUST visibly spin & counter-steer into curves.
- **Closed Horizon & Framing:**
  - Always close the background horizon (outer curtain walls, keep towers, rolling hills, forest treelines, pine silhouettes) — ZERO empty void cliffs!

### Layer 2/6 — Physical 2K PBR Materials (ZERO Plastic / Toy Look)
- Source real **2K CC0 PBR textures** (Poly Haven: Albedo + Roughness + Normal OpenGL) — cobblestone, castle brick, mossy walls, tire-marked asphalt, forest terrain.
- **Weathered Metal / Dark Steel (Medieval):** `Metallic = 0.88–0.96`, `Roughness = 0.16–0.40` driven by noise/wear maps, subtle bump (`0.25`) + clearcoat (`0.30`). Oiled dark leather (`Roughness = 0.56–0.62`), dark woven cloth (`Roughness = 0.90`, Sheen). ZERO pastel/neon toy colors!
- **Automotive Paint (Racing):** `Metallic = 0.85–0.92`, `Coat Weight = 1.0`, `Coat Roughness = 0.03–0.06` clearcoat for crisp sky & tree reflections; dark tinted glass (`IOR = 1.52`, low roughness); matte rubber tires (`Roughness = 0.78–0.86`).

### Layer 3/6 — Procedural Scattering, Grounding & Tactile Hit Feedback
- **Environmental Grounding:** Scatter multi-scale grass tufts along masonry/curb seams, mossy boulders, oak barrels, lanterns, shields, guardrails, red-white track kerbs, and folded cloth banners (strictly grounded at `z = 0`, ZERO clipping into banners or playable path).
- **Combat Juice (Medieval):** At the exact impact frame (`dt = 0.0`), trigger damped spring recoil on the target (`exp(-dt*4.2) * sin(dt*22)`), bursting sparks + wood/straw splinters, glowing wound scorch, micro camera shake, and clean RPG HUD popups (`380` / `9999 KRİTİK!`) with >= 100px separation from HP bars.

### Layer 4/6 — High-Contrast Shadows, Contact AO & Volumetric Lighting
- **Shadow Buffer Discipline (Blender EEVEE Next / Unity URP):**
  - Dense foliage or large worlds overflow default shadow tile pools! In Blender EEVEE Next set `ee.shadow_pool_size = "1024"`, `shadow_resolution_scale = 0.85`; in Unity URP use 4-cascade shadow maps (`2048+`) with tight shadow distance (`45–65m`).
  - **Dual-Strength World Lighting:** Separate `Camera / Glossy Ray` sky brightness (`1.18–1.22`) from `Diffuse / Shadow Ambient` (`0.34–0.36`) so skies stay bright & clearcoat reflects crisply while cast sun shadows stay deep and dramatic!
  - **Seamless Contact AO Decals:** Place soft radial Contact AO planes under every car/character (`MapRange` clamped `0.25..0.85 -> 0.0` well inside plane borders so ZERO rectangular edges show!).
- **Crepuscular Volumetric Godrays:** Use a **bounded local volumetric scatter domain** (`Density = 0.006–0.008`, `Anisotropy = 0.84–0.86`) sliced by an iron portcullis or forest canopy with a sharp high-energy spotlight (NEVER milky global fog!).

### Layer 5/6 — Weather, Wet Surfaces & Dynamic VFX
- **Wet Surface Reflections:** Drop stone/asphalt roughness to `0.03–0.24` and enable Raytraced/SSR reflections so fire, taillights, and sky gleam across the ground.
- **Licking Fire Ribbons (Medieval):** Build intersecting curved transparent+emission flame ribbons along the blade with upward-scrolling distorted noise (crimson -> molten orange -> gold core, NEVER a solid white marshmallow capsule!) + attached flickering dynamic orange Point Light.
- **World-Space Drift Smoke (Racing):** Spawn volumetric drift plumes in **world space** from the exact rear tire ground contact points during high lateral slip, drifting backward & dissipating cleanly with distance.
- **Atmosphere:** Thin translucent rain streaks + velocity-stretched tapered embers + translucent molten slash crescent on strike.

### Layer 6/6 — Cinema Color Grade, Camera & Post-Processing
- **Color Contrast:** Warm-vs-Cool (`Teal & Orange`) figure-ground separation + cool steel Rim Light so dark hero silhouettes pop cleanly against night/twilight backdrops.
- **Tone Mapping & Post:** `AgX - High Contrast` (Blender) or `ACES Filmic` (Unity/Godot/Three.js), selective threshold highlight Bloom (`Threshold >= 1.5`), shallow Depth of Field (`f/1.8–f/2.0`) focused on the hero, and real shutter Motion Blur for high-speed vehicles.

---

## Engine Transfer Guide (Unity / Godot 4 / Three.js)
- **Unity (URP/HDRP) & Godot 4:** Export Blender heroes/props as `.glb` or `.fbx` (with embedded 2K PBR textures) + Mixamo `.fbx` Humanoid clips; map Layers 4–6 directly to URP/HDRP Shadow Cascades, Volumetric Fog, VFX Graph / GPUParticles3D, and ACES Post-Processing Volume.
- **Three.js (WebGL2 / WebGPU):** Compress `.glb` via `gltf-transform` (Draco + KTX2/WebP), use PMREM HDRI IBL + `ACESFilmicToneMapping` + `UnrealBloomPass`, bake soft Contact AO & lightmaps in Blender, and approximate volumetric godrays with additive soft-alpha light-shaft cones for smooth 60fps in browser!

---

## Mode B — Showcase Video & Voice Rules (When Making Reels)
1. **Natural 1.00x Smooth Voiceover Recipe (NEVER Rush or Hard-Cut!):**
   - NEVER squeeze voice with `atempo > 1.05`! Let video duration expand naturally (35–55s) by pacing idle frames smoothly around crisp **1.00x real-time** action hits.
   - **Exact Approved VoxCPM2 Settings:** `inference_timesteps=10`, `cfg_value=1.85`, generous `max_len=max(240, min(420, int(len(txt)*3.2)))`, Eco Mode (`IDLE_PRIORITY_CLASS`, GPU `<= 62°C`).
   - **NEVER use `silenceremove=stop_periods=-1`!** Trim only dead silence below `-50dB` (`>0.0032`) preserving `45ms` onset pad + **`140ms` natural breath tail**, then apply **`22ms` cosine fade-in + `85ms` cosine fade-out** per block, `0.26s` breath gaps, RMS `0.145`, and `-15 LUFS` loudnorm mastering. Always listen to the full WAV and surgically mute any 150ms onset stutter if present.
   - End with `"Tüm promptlar ve repo adresleri açıklamada."` + user's real `begen_kaydet_outro.wav` (`"Videoyu beğenip kaydetmeyi unutmayın."`).
2. **Clean Branded 4-Platform Outro (NO Raw URLs in Video!):**
   - NEVER print raw GitHub URLs inside the video frame — say "açıklamada" and keep the visual frame clean!
   - Use **authentic official brand PNG logos** (Wikimedia) + exact handles: Instagram `@ati_dev_ig`, TikTok `@ati_dev`, YouTube `@ati_dev`, Facebook `Atidev`, paired with the channel mascot (`kapakicinkarakter-removebg-preview.png` or seasonal real-PNG hat variant).
3. **Mandatory Anti-Illusion QA & Eco Thermal Guard:**
   - Strictly sequential GPU tasks (`BelowNormal` / `IDLE_PRIORITY_CLASS`, GPU `<= 62°C`).
   - Always inspect **1:1 macro crops** (hands/grip, wheel/boot shadows) + **8-frame live motion strip** + listen to full audio WAV before certifying (`>= 9.0/10` with `/ultra` Triple-Lens Critics).
