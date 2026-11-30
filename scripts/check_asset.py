#!/usr/bin/env python3
"""Read-only constraint checks; these do not judge pixel-art craftsmanship."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]

def inspect(path, size=None, max_colors=None, palette=None, binary_alpha=False, scale=None):
    with Image.open(path) as original: im = original.convert('RGBA')
    colors = Counter(p[:3] for p in im.getdata() if p[3] > 0)
    partial = sum(0 < p[3] < 255 for p in im.getdata())
    checks = {}; details = {'size':list(im.size),'visible_colors':len(colors),'partial_alpha_pixels':partial}
    if size: checks['size'] = list(im.size) == list(size)
    if max_colors is not None: checks['max_colors'] = len(colors) <= max_colors
    if binary_alpha: checks['binary_alpha'] = partial == 0
    if palette:
        p = Path(palette)
        if not p.is_file(): p = ROOT/'vendor/forge/palettes'/f'{palette}.json'
        raw = json.loads(p.read_text()); raw = raw['colors'] if isinstance(raw,dict) else raw
        allowed = {tuple(int(h.lstrip('#')[i:i+2],16) for i in (0,2,4)) for h in raw}
        off = sorted(set(colors)-allowed)
        checks['palette'] = not off
        details['off_palette_colors'] = ['#%02X%02X%02X'%x for x in off[:32]]
    if scale is not None:
        if scale < 1: raise ValueError('scale must be a positive integer')
        aligned = im.width%scale == 0 and im.height%scale == 0
        bad = 0
        if aligned:
            px = im.load()
            def visible(p): return p if p[3] else (0,0,0,0)
            for y in range(0,im.height,scale):
                for x in range(0,im.width,scale):
                    first = visible(px[x,y])
                    bad += any(visible(px[xx,yy]) != first for yy in range(y,y+scale) for xx in range(x,x+scale))
        checks['uniform_display_blocks'] = aligned and bad == 0
        details.update(display_scale=scale, nonuniform_blocks=bad if aligned else None)
    return {'file':str(Path(path).resolve()),'status':'pass' if checks and all(checks.values()) else ('fail' if checks else 'observed'), 'checks':checks, 'observed':details,'art_review':'not assessed'}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('image'); ap.add_argument('--size'); ap.add_argument('--max-colors',type=int)
    ap.add_argument('--palette'); ap.add_argument('--binary-alpha',action='store_true'); ap.add_argument('--scale',type=int)
    args=ap.parse_args()
    from library import parse_size
    if args.max_colors is not None and args.max_colors < 1: raise ValueError('max-colors must be positive')
    result=inspect(args.image,parse_size(args.size) if args.size else None,args.max_colors,args.palette,args.binary_alpha,args.scale)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 1 if result['status']=='fail' else 0

if __name__ == '__main__':
    try: sys.exit(main())
    except (OSError,ValueError,KeyError) as error:
        print(json.dumps({'status':'error','message':str(error)}),file=sys.stderr); sys.exit(2)
