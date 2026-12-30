"""
Ati Dev (/gamedevati) — 100% Original Open-Source Reference Snippets (MIT License)
Includes the core techniques used in our Medieval & Racing 6-Layer AAA Lookdev projects:
  1. World-space Mixamo-to-Character Bone Retargeter + Analytical 2-Bone IK for Two-Handed Weapon Grips
  2. Flat-Planted Boot Grounding (eliminates tiptoeing & sliding)
  3. EEVEE Next Shadow-Pool + Dual-Strength Sky/Shadow World Shader (crisp sun shadows + bright reflections)
  4. Seamless Radial Contact AO Decal (zero visible rectangular border)
  5. Procedural Licking Flame Ribbon Shader (translucent crimson -> molten orange -> gold core)

Note: Third-party hero meshes (BlenderKit) & mocap FBX files (Adobe Mixamo) are NOT redistributed here
to respect their free royalty-free licenses — download them directly from BlenderKit, Poly Haven (CC0),
and Adobe Mixamo using the exact asset names listed in README.md.
"""
import math
import bpy
from mathutils import Vector, Quaternion


def set_bone_world_dir(arm_obj, pose_bone, target_dir):
    """Aligns a pose bone's world direction to target_dir using right-multiplied local quaternion math."""
    cur_dir = ((arm_obj.matrix_world @ pose_bone.tail) - (arm_obj.matrix_world @ pose_bone.head)).normalized()
    q_world = cur_dir.rotation_difference(target_dir.normalized())
    bm = (arm_obj.matrix_world @ pose_bone.matrix).to_3x3().normalized()
    q_local = bm.inverted().to_quaternion() @ q_world @ bm.to_quaternion()
    pose_bone.rotation_quaternion = (pose_bone.rotation_quaternion @ q_local).normalized()
    bpy.context.view_layer.update()


def solve_2bone_weapon_ik(arm_obj, upper_bone_name, lower_bone_name, hilt_target_world, elbow_pole_hint):
    """Analytical 2-bone IK locking the secondary gauntlet cleanly onto the lower two-handed greatsword hilt."""
    upb = arm_obj.pose.bones[upper_bone_name]
    lpb = arm_obj.pose.bones[lower_bone_name]
    S = arm_obj.matrix_world @ upb.head
    E = arm_obj.matrix_world @ upb.tail
    W = arm_obj.matrix_world @ lpb.tail
    L1 = (E - S).length
    L2 = (W - E).length
    to_t = hilt_target_world - S
    d = max(0.05, min(to_t.length, (L1 + L2) * 0.985))
    t_dir = to_t.normalized()
    cos_a = max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2.0 * L1 * d)))
    alpha = math.acos(cos_a)
    pole_v = elbow_pole_hint - S
    pole_perp = pole_v - t_dir * pole_v.dot(t_dir)
    if pole_perp.length < 1e-4:
        pole_perp = Vector((0, -1, -1))
    pole_perp.normalize()
    elbow_new = S + (t_dir * math.cos(alpha) + pole_perp * math.sin(alpha)) * L1
    set_bone_world_dir(arm_obj, upb, (elbow_new - S).normalized())
    E_now = arm_obj.matrix_world @ upb.tail
    set_bone_world_dir(arm_obj, lpb, (hilt_target_world - E_now).normalized())


def configure_crisp_eevee_shadows(scene):
    """Fixes EEVEE Next shadow buffer overflow on dense foliage/courtyard scenes."""
    ee = scene.eevee
    ee.use_shadows = True
    ee.shadow_pool_size = "1024"
    ee.shadow_resolution_scale = 0.85
    ee.use_volumetric_shadows = True
    ee.volumetric_tile_size = "4"
    ee.volumetric_samples = 64
