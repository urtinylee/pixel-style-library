# Sources and licenses

This package combines an original 12-direction catalog, AI-generated contact-sheet art, gallery, prompt compiler and read-only checker with offline resources from three MIT projects. It is not an official upstream distribution.

| Upstream | Pinned commit | Included / absorbed |
|---|---|---|
| [sorawit-w/agent-skills](https://github.com/sorawit-w/agent-skills/tree/374c983ac13ab3c0c4197bd636e8c84121664240/skills/pixel-art) | `374c983ac13ab3c0c4197bd636e8c84121664240` | Prompt blocks, palette/density/lighting/composition references, quantizer and templates: `vendor/pixel-art`. |
| [MingfengHong/pixel-art-studio](https://github.com/MingfengHong/pixel-art-studio/tree/f5e5099f20eed1d13065e3900bcf2d1511e4eb44) | `f5e5099f20eed1d13065e3900bcf2d1511e4eb44` | Editable grids, atlas metadata, scene/character/UI/animation workflows, offline scripts/examples: `vendor/studio`. PixelLab client omitted. |
| [ervareza/agent-skill-pixel-art](https://github.com/ervareza/agent-skill-pixel-art/tree/c56b62004923c2b36a50447bdb608a722c0449d3) | `c56b62004923c2b36a50447bdb608a722c0449d3` | PixelForge engine, 16 palettes, audit, rigs, tiles/FX tools/exporters: `vendor/forge`. |

Each vendor retains its original `LICENSE`; copyright remains with upstream authors. Studio includes Kenney CC0 artwork with original per-pack attribution; see `vendor/studio/THIRD_PARTY_NOTICES.md` and `vendor/studio/assets/kenney/ATTRIBUTION.md`. The software MIT license does not replace artwork notices.

`references/sources.lock.json` records upstream commits and SHA-256 of every imported file. Vendor files are unmodified. The unified entrypoint replaces upstream SKILL.md files and unrelated routing/approval policies. No credentials, external service client or automatic dependency installer is imported.

`assets/style-board.png` is original art generated with the host image tool on 2026-11-30, not copied upstream art. It is a visual direction board ordered PX-001…PX-012, not asserted to obey exact palette counts or native grids. Swatches are target recipe colors, not colors sampled from previews. Historical-console labels describe visual direction, not hardware-accurate emulation.
