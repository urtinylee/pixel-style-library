# Production routes

Use absolute script paths, or run these examples from the skill folder. Use a new output folder per iteration. Read actual CLI help before using an upstream option.

## Scenes / wallpapers

Separate style, palette, subject, projection, light and density. Read `vendor/pixel-art/references/composition.md`, `density.md`, and `lighting.md` as needed. User choices override generic defaults. A 16:9 scene may use a 320×180 native grid with a 6× display image; a generated 1920×1080 raster does not prove it has that logical grid.

## Editable sprite

Schema examples live in `vendor/studio/assets/templates/` and `vendor/studio/assets/examples/`. Grid sources use `version: 1`, `name`, `canvas: [w,h]`, `pivot: [x,y]`, `palette: {singleCharacter: '#RRGGBB'}`, and `frames: [{name,duration_ms,rows}]`; `.` means transparent. Rows must match the canvas exactly.

```bash
python scripts/tools.py studio render /absolute/source.json --out /absolute/new-output --scale 6
python scripts/tools.py studio inspect /absolute/new-output/atlas.png --binary-alpha
```

Outputs: atlas PNG, atlas JSON (rectangles/pivots/timing), preview. An atlas can differ from a native frame's size; check each relevant frame. Do not assert a sheet is 32×32 because its frames are.

## Character rigs, tiles and FX

```bash
python scripts/tools.py forge info --json
python scripts/tools.py forge character --help
python scripts/tools.py forge tileset --help
python scripts/tools.py forge vfx --help
python scripts/tools.py forge pack --help
```

Treat procedural archetypes as prototypes until inspected against the brief. Read `vendor/forge/references/layering_and_rigging.md`, `animation_principles.md`, `tileset_rules.md`, or `ui_elements.md` as needed. Side-view and top-down are separate contracts. Mirroring must preserve asymmetric clothing and handed equipment.

## Maps / UI

Use `vendor/studio/scripts/tilemap.py` for tile/prop assembly and `ui.py` for skins/editable UI metadata. Recipes are in `vendor/studio/assets/examples/`; read its `references/environments.md` or `ui.md`. PixelForge also includes autotiles and native Aseprite/engine export; inspect CLI help. A scenic background is not automatically a seamless tileset or collision map.

## Inspection / optional conversion

`scripts/check_asset.py` is read-only: exact size, visible colors, palette membership, binary alpha and uniform integer display blocks. It does not judge or fix art. For explicitly requested conversion, `vendor/pixel-art/scripts/quantize.py --help` exposes grid/palette controls; PixelForge `clean` offers cleanup. Follow host editing rules, preserve the source and record settings. No automated quantizer approves art.

## Validation limits

`verification.json` records checks actually run on this package. Do not describe an unlisted exporter/generator as tested. Upstream QA heuristics are diagnostic, not universal art rules; a one-pixel eye or star can be intentional. Report meaningful unresolved warnings accurately.
