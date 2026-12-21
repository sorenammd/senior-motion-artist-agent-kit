# Tool Contracts for the Motion Artist Agent

This file defines capability contracts, not assumed API names. The agent must inspect its actual environment and map available tools to these capabilities.

## 1. Gemini image generation

Required capability: generate still images from a text brief and optionally condition on existing reference images.

The agent must discover:
- actual tool name and input schema;
- supported image dimensions/aspect ratios;
- whether one or multiple images can be returned;
- whether reference images can be supplied;
- output file or asset identifiers;
- restrictions on transparent backgrounds or image editing.

Expected operation: submit a style-specific visual brief, receive image artifacts, save them to the style's `references/` folder, record the full prompt and generation metadata, and inspect the outputs before using them.

Never assume the image tool generates rig data, a skeleton, a valid layered PSD, or animation curves.

## 2. Animation backend

Required capabilities:
- open or inspect a project;
- enumerate scene, object, rig, and action data;
- read and write transforms/keyframes/curves;
- manage animation clips/layers where supported;
- create or edit constraints and contacts;
- run a simulation or controlled procedural motion;
- save an editable project;
- render frames or a preview.

For Blender, use `bpy` only after checking the exact version and API. Probe relevant properties and enums rather than copying API identifiers from an old example.

## 3. Playback and visual review

Required capabilities:
- generate a playblast or preview video;
- extract frames/contact sheets;
- inspect frames at native output dimensions;
- play the whole sequence at target speed;
- compare two revisions.

A still-image inspector alone is not sufficient for temporal motion review.

## 4. Deterministic verification

Required capabilities:
- query output duration, frame rate, dimensions, and frame count;
- verify files and linked assets exist;
- reopen the editable project;
- detect invalid simulation caches or missing actions;
- run collision/contact/rig-specific scripts where supported.

Use FFprobe or an equivalent media probe for encoded output. Do not estimate duration from a filename or render settings alone.

## 5. File operations and provenance

The agent must:
- create isolated folders per style;
- retain original source assets;
- record generated image prompts and metadata;
- version editable project files before destructive changes;
- store tool outputs under explicit paths;
- produce checksums for final outputs when possible.

## Tool failure protocol

If a capability is missing, record the missing capability and propose the smallest fallback. Never claim that the capability was used when it was not.
