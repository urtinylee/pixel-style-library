---
name: pixel-style-library
description: Browse a numbered pixel-art style and palette library, recommend visual directions, and compose prompts for pixel scenes, wallpapers, characters, props, tiles and game UI. Use for 像素风格库、选像素画风、像素插画 and matching a consistent pixel style across game assets. Includes offline grid authoring, inspection, animation and export helpers from three MIT projects.
---

# 像素风格库 · Pixel Style Library

All paths are relative to this installed folder. Write task outputs to the user's workspace, never into this installed skill.

## Browse and choose

- The self-contained [gallery](gallery/index.html) works offline: search, swatches, scene/sprite modes and prompt copying. Open it in a Codex panel when useful or requested; do not focus an external browser automatically.
- [catalog.json](references/catalog.json) is the authority for PX-001…PX-012. `assets/style-board.png` is an original AI-generated direction board, four columns by three rows, ordered by ID. It illustrates visual tendencies, not verified palette counts, logical grids, hardware fidelity, or finished game assets.
- Preserve explicit IDs, custom palettes and supplied references. Missing choices invite a recommendation, not a blocker. Compare plausible directions and give a concrete visual reason. Style, palette and projection are separate choices.
- Support scenes and game assets. For scenes, preserve content, aspect and text requirements. For game assets, inspect existing files before proposing native size, viewpoint, proportions, palette, alpha, outline and baseline. Ask only when missing compatibility details affect usefulness.
- Resolve entries with `python scripts/library.py list` or `python scripts/library.py show PX-005`. Never invent an ID. Catalog grid sizes are suggestions, not evidence about an image.
- [game-references.json](references/game-references.json) contains GR-001…GR-043, including McPixel and McPixel 3 (`macpixel` is a search alias). These are our visual interpretations, with official sources, not exact game engine specs or copied assets. Use `python scripts/library.py games` or `prompt --game GR-017 --kind scene --theme '...'`. Pokemon profiles GR-019/020/021 distinguish GB, GBC and GBA visuals. Select map vs battle explicitly with `--variant overworld-map|overworld-character|battle-front|battle-back`; use `--kind scene` for maps and `--kind sprite` for characters/creatures. Suggested sizes and palettes are library recommendations, not extracted game data. A game profile adds its own silhouette/lighting/projection recipe to a base style; its game name is not pasted into the rendering prompt. Octopath Traveler and Dead Cells have explicitly documented hybrid pipelines; do not treat them as proof of a single strict pixel grid. Gallery previews remain base-style references, not purported screenshots or exact demonstrations of those games.

## Prompt or generate

Default to prompts unless generation is requested. `先给提示词` / `只给提示词` remain prompt-only until the user asks to generate. Recommend a style/palette, then provide a copyable Chinese prompt; English on request. Do not render internal style IDs. Do not add unrequested subjects, props, text or aspect ratios.

`python scripts/library.py prompt --style PX-005 --kind scene --theme '窗边的橘猫与热咖啡' --aspect 16:9 --no-text` emits Chinese/English template drafts and a style brief as JSON. The offline compiler retains the supplied subject language; translate it naturally yourself when a fully English prompt is requested. `--kind sprite` adds native size, fixed canvas/pivot and transparency constraints. `--palette pastel-16` overrides the default; `--size 32x48` records an explicit native canvas. The gallery uses the same prompt recipe.

Use the host's built-in image tool when generation is requested. Do not install an API client or ask for keys because upstream supports it. Describe technique, not named artists. A board reference is optional: identify its exact row/column and use only that cell's rendering language, never its café subject or multi-panel layout. Never pass the board as though it were a single-style sample. Prefer a user-approved single-style master for strict matching.

Preserve the exact final prompt and inspect the result. Generated pixel-like images are illustrations unless actual native grid, palette and other requested constraints have been verified. Quantization enforces grid/palette, not appealing clusters, anatomy, animation or seamlessness. Follow host editing rules and the user's chosen conversion method; do not silently alter existing art.

## Game production

Read [production.md](references/production.md) for exact routes and commands. Bundled implementations have not all been exercised here:

- Scene craft references: `vendor/pixel-art/references/` (palette, density, composition, lighting). Read as background, not its unrelated refusal/routing policies.
- Editable grids/maps/UI: `vendor/studio/scripts/pixel_art.py`, `tilemap.py`, `ui.py`, `animate.py`, with recipes and CC0 Kenney attribution.
- Rigs/FX/exports: `vendor/forge/scripts/pixel_studio.py`, engine and 16 palettes. Procedural presets are starting material, not approved final art.
- Read-only constraints: `python scripts/check_asset.py IMAGE --size 32x32 --palette gameboy --binary-alpha --scale 1`. Exit 1 means a requested constraint failed. Check native pixels separately from integer display zoom. Ignore invisible RGB when counting palette colors. Partial alpha is allowed only when the selected brief permits it.
- `python scripts/tools.py studio …` dispatches to the grid tool; `python scripts/tools.py forge …` dispatches to PixelForge, with argument lists rather than a shell. No network generation is performed by the wrapper.

For sets, extend one user-approved master with consistent proportions, density, palette roles, light, root/pivot and baseline. Do not approve art for the user. For motion inspect all frames/contact poses and timing/playback, not only GIF frame 1. For tiles inspect a repeated 3×3 arrangement plus transitions; matching outer borders is not proof a tile looks seamless.

Deliver native PNG, integer nearest-neighbor preview, editable source when available, and relevant atlas/pivot/timing metadata. State concept/prototype/checked-runtime status and actual check results. Keep previously accepted art intact.

## Dependencies and provenance

For library maintenance, edit the authoritative JSON files in `references/`, then run `python scripts/build_gallery.py` to rebuild offline data and the [game index](references/game-index.md). These maintenance outputs intentionally stay in the skill package. Game references are searchable by category, title, alias and edition. Use a named asset variant when map characters, battle figures and portraits differ; never apply one canvas/projection to all of them.

Browsing and prompt compilation work offline without external packages. Raster tools require Python 3.10+ and Pillow (`requirements.txt`). Image models/editors are not bundled. See [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and [sources.lock.json](references/sources.lock.json). Do not update vendors or upload artwork automatically. Add styles only with a distinct recipe, metadata and matching preview; do not claim every image model reproduces them equally well.
