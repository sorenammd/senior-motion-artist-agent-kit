# Blender 5.x Backend Compatibility Notes

These independently authored notes capture general compatibility checks for driving Blender 5.x from scripts and agents. Always inspect the exact installed Blender build (`blender --version`) and RNA API before running production code.

## Engine & API discovery checklist

1. **Render engine enum:** Probe `bpy.types.Scene.bl_rna.properties["render"].fixed_type.properties["engine"].enum_items` (or `hasattr(bpy.types, "CYCLES")`). Some builds expose `BLENDER_EEVEE` only without Cycles.
2. **Slotted Actions:** In Blender 5.x, creating an `Action` programmatically requires assigning an explicit Action Slot (`id_type='OBJECT'`, `name=obj.name`) to `obj.animation_data.action_slot`. Inspect `Action.layers -> strips -> channelbag(slot).fcurves` when setting keyframe interpolation or tangent handles. Note that `ActionSlot` exposes `name_display` and `identifier` rather than `.name`.
3. **Bone Collections:** Enumerate and assign rig controls through `armature.collections` instead of deprecated layer bitmasks.
4. **Transparency and emissive halos:** `ShaderNodeEmission` ignores input alpha. For soft translucent glows or contact-shadow discs, mix or add `ShaderNodeBsdfTransparent` with `ShaderNodeEmission`.
5. **Headless reopen verification:** Save every `.blend` with packed external plates (`bpy.ops.file.pack_all()`) when portability is required, then reopen in a fresh `blender --background` process and assert frame range, target objects, and `animation_data.action_slot`.

## Rig discovery and IK/FK hygiene

- Prefer `CTRL` / mechanism targets over direct `DEF` bone editing.
- Record bone rest axes explicitly before writing analytical IK or FK angles; upward-pointing spine bones and downward-pointing limb bones can have opposite local Z rotation signs.
- Avoid uniform zero-length rest poses on two-bone chains; ensure slight pre-bend or an explicit pole vector.
- Keep local character layer ordering separate from world camera depth.
- Measure physical contact distances using evaluated depsgraph world positions normalized by character height (`ch`), never raw world meters alone.
