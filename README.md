# 像素风格库 · Pixel Style Library

一个面向 Codex 等 Agent Skills 客户端的像素美术技能：**看图选画风 → 配色 → 输入主题 → 复制提示词或制作素材**。

- **12 类画风**：四色掌机、八位机、幻想主机、十六位冒险、奶油生活、霓虹雨夜、等距微缩屋、高细节、双色版画、点阵、街机光照、迷你积木。
- **16 套色板**：Game Boy、PICO-8、Sweetie 16、Endesga 32 等。
- **43 个游戏参照**：从《星露谷物语》《蔚蓝》《风来之国》《合金弹头3》《八方旅人》等提炼视觉方案，包含 **McPixel 一代与 McPixel 3**；`macpixel` 可作为搜索别名。另含宝可梦 GB 一代、GBC 金银、GBA 红蓝宝石三类参照，区分地图与战斗精灵。
- **两种用途**：场景插画 / 壁纸，以及角色、道具、地图、UI 等游戏素材。
- **离线图库**：搜索、色板切换、场景与角色模式、提示词复制、方案 JSON 下载。
- **可编辑样张与工具**：角色网格、atlas 元数据、原生 PNG、整数倍预览，以及检查、动画和导出工具。

![12 类像素画风的原创对照图](assets/style-board.png)

上图是本库原创生成的视觉方向板，不是游戏截图，也不是已验证的严格像素素材。色板和原生网格是制作目标；样图不保证精确色数或硬件一致性。

## 安装

在 Codex 中发送：

```text
请安装 https://github.com/urtinylee/pixel-style-library 的 pixel-style-library 技能。
从仓库根目录安装，保留 assets、gallery、references、scripts 和 vendor。
```

也可以手动安装到用户技能目录：

```bash
git clone https://github.com/urtinylee/pixel-style-library.git \
  "${CODEX_HOME:-$HOME/.codex}/skills/pixel-style-library"
```

技能可在下一轮对话中使用。若目标目录已存在，请先确认已有内容，避免覆盖自己的修改。

打开安装目录中的 **[gallery/index.html](gallery/index.html)** 即可浏览；它不需要服务器、账号、API Key 或网络请求。GitHub 页面中的 HTML 链接显示源码，下载到本地后用浏览器打开即可使用交互图库。

## 用法

不必知道编号，可以让助手推荐：

```text
用像素风格库，设计一张冬日咖啡馆插画：
窗外下雪，橘猫趴在窗边，桌上有热咖啡。
温暖治愈，横版16:9，不要文字。先推荐画风和配色，只给提示词。
```

指定游戏视觉方向：

```text
用像素风格库，参考 McPixel 一代，
设计一名原创咖啡馆店员，先给提示词。
```

制作与项目匹配的素材：

```text
用像素风格库 PX-004，制作原创旅行者角色。
原生32×32，透明背景，俯视角，固定脚底基线。
先做一张母版，确认后再扩展四方向行走。
```

只有用户请求生成时才调用客户端的图片工具；提示词模式不会自动生图。图片模型和第三方编辑器不包含在这个库中。

## 离线命令

提示词编译只需 Python 3.10+，不需要额外 Python 包：

```bash
python scripts/library.py list
python scripts/library.py games
python scripts/library.py show PX-005
python scripts/library.py prompt --style PX-005 --kind scene \
  --theme "窗边的橘猫与热咖啡" --aspect 16:9 --no-text
python scripts/library.py prompt --game macpixel --kind sprite \
  --theme "原创咖啡馆店员" --no-text
```

CLI 提供中英文结构模板，主题保持输入原文；完整语义翻译由助手完成。

图像检查和素材工具需要 Pillow，建议在虚拟环境中安装：

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python scripts/verify_library.py
python scripts/check_asset.py assets/sprites/PX-001/native.png \
  --size 16x16 --palette gameboy --binary-alpha
python scripts/tools.py forge info --json
python scripts/tools.py studio --help
```

更多编辑网格、地图、动画及导出命令见 [production.md](references/production.md)。

## 样张、检查与边界

完整名单见 [43 个游戏参照索引](references/game-index.md)。本次补齐经典平台、探索动作、日式与中文 RPG、战棋、格斗、PC 冒险，以及单列的预渲染观感。参照指定到版本；不把原版、重制版、平滑滤镜和立体续作混为一谈。宝可梦、GBA 战棋等需要不同尺度的素材可在图库选择“地图角色 / 战斗 / 头像”等类型。

角色页的 12 套样张使用同一个 **16×16 模板**对比配色，每套带 16 帧、可编辑网格、atlas、枢轴和预览。它们是模板原型，不是每种画风的最终角色设计。

`verify_library.py` 检查来源哈希、目录关系、样张尺寸、实际色板、二值透明度、整数放大、帧和枢轴，以及错误输入的处理。检查通过不能代替美术审阅，也不能证明所有上游导出器都已测试。

《八方旅人》与《死亡细胞》等混合制作方案有单独标注。游戏参照中的参数是本库对公开画面的设计分析，不是官方引擎规格；建议尺寸与色板来自本库，不声称测得游戏原始数据。库中不捆绑这些商业游戏的截图或资产，保留官方资料链接。

## 来源与许可证

本库吸收并保留了三个 MIT 项目的离线实现与参考资料：

| 项目 | 复用内容 |
|---|---|
| [sorawit-w/agent-skills · pixel-art](https://github.com/sorawit-w/agent-skills/tree/main/skills/pixel-art) | 场景提示词结构、像素密度、构图、配色与光照资料、量化工具 |
| [MingfengHong/pixel-art-studio](https://github.com/MingfengHong/pixel-art-studio) | 可编辑网格、atlas、成套素材、地图、UI、动画与实例 |
| [ervareza/agent-skill-pixel-art · PixelForge](https://github.com/ervareza/agent-skill-pixel-art) | 色板、像素检查、角色骨架、瓦片、特效和导出工具 |

原创代码使用 [MIT License](LICENSE)。第三方版权与许可证分别保留；Kenney 素材按原 CC0 声明分发。详细清单见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)，精确上游提交和文件 SHA-256 见 [sources.lock.json](references/sources.lock.json)。

本项目不代表上述项目或游戏的官方版本。

## English

Pixel Style Library is an Agent Skill with an offline visual catalog: 12 pixel-art directions, 16 palettes and 43 game-reference profiles, including McPixel and McPixel 3. It supports scene illustration and game-asset briefs, editable grid samples, read-only pixel checks, and pinned offline tools from three MIT projects.

Install the **entire repository root**, then open `gallery/index.html` locally. Prompt compilation uses Python's standard library; raster tools require Python 3.10+ and Pillow. Image generation uses your host's image tool when requested; no image model or API account is bundled. Visual previews are not certified runtime assets, and game-reference recipes are our interpretations rather than official technical specifications.
