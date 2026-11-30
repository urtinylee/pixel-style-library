#!/usr/bin/env python3
"""Resolve styles and compile portable prompts. Standard library only."""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def catalog():
    return json.loads((ROOT / 'references/catalog.json').read_text(encoding='utf-8'))

def resolve(items, ident, key='id'):
    for item in items:
        names = [item[key], item.get('name_zh',''), item.get('name_en',''), *item.get('aliases',[])]
        if ident.casefold() in [n.casefold() for n in names if n]:
            return item
    raise ValueError(f'Unknown {key}: {ident}')

def parse_size(value):
    m = re.fullmatch(r'([1-9]\d{0,3})[x×]([1-9]\d{0,3})', value)
    if not m:
        raise ValueError('size must be positive WIDTHxHEIGHT, at most 9999 per edge')
    return [int(x) for x in m.groups()]

def compile_prompt(data, style, kind, theme, palette=None, aspect=None, size=None, no_text=False, game=None, variant=None):
    s = resolve(data['styles'], style)
    p = resolve(data['palettes'], palette or (game.get('default_palette') if game else None) or s['palette'])
    chosen_variant = None
    if game and game.get('variants'):
        chosen_variant = resolve(game['variants'], variant or ('overworld-map' if kind=='scene' else 'overworld-character'))
        if chosen_variant['kind'] != kind:
            raise ValueError('Game asset variant conflicts with kind')
        game = dict(game)
        game['projection_zh'] = chosen_variant['projection_zh']
        game['projection_en'] = chosen_variant['projection_en']
        game['traits_zh'] += ' ' + chosen_variant['traits_zh']
        game['traits_en'] += ' ' + chosen_variant['traits_en']
    elif variant:
        raise ValueError('This game has no named asset variants')
    if not theme.strip():
        raise ValueError('theme must not be empty')
    if aspect and not re.fullmatch(r'[1-9]\d{0,2}:[1-9]\d{0,2}', aspect):
        raise ValueError('aspect must be positive W:H')
    native = size or (chosen_variant or {}).get('suggested_native') or s[f'{kind}_native']
    if aspect and size and size[0] * int(aspect.split(':')[1]) != size[1] * int(aspect.split(':')[0]):
        raise ValueError('Explicit native size and aspect ratio conflict')
    if kind == 'sprite' and aspect and native[0] * int(aspect.split(':')[1]) != native[1] * int(aspect.split(':')[0]):
        raise ValueError('Sprite aspect conflicts with native size; supply --size explicitly')
    extra_zh = ('\n横纵比例：' + aspect + '。') if aspect else ''
    extra_en = ('\nAspect ratio: ' + aspect + '.') if aspect else ''
    if size and kind == 'scene':
        extra_zh += f'\n目标原生网格：{size[0]}×{size[1]}像素。'
        extra_en += f'\nTarget native grid: {size[0]}x{size[1]} pixels.'
    if no_text:
        extra_zh += '\n画面不要文字。'
        extra_en += '\nNo text in the image.'
    values = dict(s, theme=theme, palette=p['id'], colors=', '.join(p.get('anchors',p['colors'])), width=native[0], height=native[1], extra_zh=extra_zh, extra_en=extra_en)
    if game:
        values['traits_zh'] += '\n游戏视觉参照提炼：' + game['traits_zh']
        values['traits_en'] += '\nGame-reference visual interpretation: ' + game['traits_en']
        values['projection_zh'] = game['projection_zh']
        values['projection_en'] = game['projection_en']
    brief = {'style_id':s['id'], 'palette_id':p['id'], 'kind':kind, 'theme':theme, 'native_canvas':native if kind=='sprite' or size else None, 'suggested_scene_native':s['scene_native'] if kind=='scene' else None, 'aspect':aspect, 'no_text':no_text, 'verified_asset':False, 'reference_game':game['id'] if game else None, 'game_variant':chosen_variant['id'] if chosen_variant else None}
    return {'brief':brief, 'zh':data['prompt_recipe'][kind+'_zh'].format(**values), 'en':data['prompt_recipe'][kind+'_en'].format(**values)}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('list')
    show = sub.add_parser('show'); show.add_argument('style')
    sub.add_parser('palettes'); sub.add_parser('games')
    p = sub.add_parser('prompt')
    p.add_argument('--style', default=None); p.add_argument('--game'); p.add_argument('--variant')
    p.add_argument('--kind', choices=['scene','sprite'], default='scene')
    p.add_argument('--theme', required=True); p.add_argument('--palette')
    p.add_argument('--aspect'); p.add_argument('--size'); p.add_argument('--no-text', action='store_true')
    args = ap.parse_args(); data = catalog()
    games_path = ROOT/'references/game-references.json'
    games = json.loads(games_path.read_text())['games'] if games_path.exists() else []
    if args.cmd == 'list': result = data['styles']
    elif args.cmd == 'show': result = resolve(data['styles'], args.style)
    elif args.cmd == 'palettes': result = data['palettes']
    elif args.cmd == 'games': result = games
    else:
        game = resolve(games,args.game) if args.game else None
        style = args.style or (game['base_style'] if game else 'PX-005')
        result = compile_prompt(data,style,args.kind,args.theme,args.palette,args.aspect,parse_size(args.size) if args.size else None,args.no_text,game,args.variant)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    try: main()
    except (ValueError, OSError, KeyError) as error:
        print(json.dumps({'error':str(error)},ensure_ascii=False), file=sys.stderr)
        sys.exit(2)
