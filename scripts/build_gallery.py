#!/usr/bin/env python3
"""Rebuild offline gallery data and the game-reference index from authoritative JSON."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]

def main():
    catalog=json.loads((ROOT/'references/catalog.json').read_text(encoding='utf-8'))
    games=json.loads((ROOT/'references/game-references.json').read_text(encoding='utf-8'))['games']
    assert len({g['id'] for g in games})==len(games),'Duplicate game IDs'
    (ROOT/'gallery/data.js').write_text('window.PIXEL_LIBRARY = '+json.dumps(catalog,ensure_ascii=False)+';\n',encoding='utf-8')
    (ROOT/'gallery/games.js').write_text('window.PIXEL_GAMES = '+json.dumps(games,ensure_ascii=False)+';\n',encoding='utf-8')
    lines=['# Game reference index / 游戏参照索引','',f'{len(games)} 个参照。下列视觉方案为本库分析；建议尺寸与色板不是从原游戏测得的规格。商业游戏素材不随库分发。','', '| 编号 | 参照 | 类型 | 版本 / 说明 | 官方资料 |','|---|---|---|---|---|']
    for g in games:
        edition=g.get('edition','以该作品的像素视觉为参照；具体技术规格未测量')
        lines.append('| '+ ' | '.join([g['id'],g['name_zh']+' / '+g['name_en'],g['category'],edition,'[官方入口]('+g['official_url']+')'])+' |')
    lines+=['','地图与战斗需分开时，在图库选择素材类型，或使用 CLI 的 `--variant`。例如：','', '```bash','python scripts/library.py prompt --game GR-021 --kind sprite --variant battle-back --theme "原创树精" --no-text','python scripts/library.py prompt --game GR-031 --kind sprite --variant battle-side --theme "原创长枪骑士" --no-text','```','']
    (ROOT/'references/game-index.md').write_text('\n'.join(lines),encoding='utf-8')
    print(json.dumps({'styles':len(catalog['styles']),'palettes':len(catalog['palettes']),'game_references':len(games)}))

if __name__=='__main__':main()
