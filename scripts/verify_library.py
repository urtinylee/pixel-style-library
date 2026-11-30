#!/usr/bin/env python3
"""Verify catalog, source provenance and real sample output constraints."""
import hashlib
import json
from pathlib import Path
import tempfile
from PIL import Image
from library import ROOT, catalog, compile_prompt, resolve
from check_asset import inspect

def main():
    data=catalog(); checks=[]
    assert len({s['id'] for s in data['styles']})==len(data['styles'])==12
    assert len({p['id'] for p in data['palettes']})==len(data['palettes'])==16
    for source in json.loads((ROOT/'references/sources.lock.json').read_text()):
        for file,sha in source['files'].items():
            assert hashlib.sha256((ROOT/'vendor'/source['name']/file).read_bytes()).hexdigest()==sha,file
    checks.append('All imported source SHA-256 hashes match pinned manifest')
    for s in data['styles']:
        resolve(data['palettes'],s['palette'])
        path=ROOT/'assets/sprites'/s['id']
        r=inspect(path/'native.png',[16,16],palette=s['palette'],binary_alpha=True,scale=1)
        assert r['status']=='pass',r
        assert inspect(path/'zoom.png',[128,128],palette=s['palette'],binary_alpha=True,scale=8)['status']=='pass'
        source=json.loads((path/'source.json').read_text())
        atlas=json.loads((path/'atlas.json').read_text())
        assert len(source['frames'])==len(atlas['frames'])==16
        assert len({tuple(f['pivot']) for f in atlas['frames']})==1
        for kind in ['scene','sprite']:
            p=compile_prompt(data,s['id'],kind,'窗边的猫 {literal} -- 雪',no_text=True)
            assert '窗边的猫 {literal} -- 雪' in p['zh'] and 'No text' in p['en']
            assert s['id'] not in p['zh'] and 'verified_asset' in p['brief']
    checks.append('12 native 16x16 samples + 128x128 uniform 8x previews: exact palette, binary alpha, dimensions pass')
    checks.append('12 editable sample sources: 16 atlas frames and stable pivots each')
    games=json.loads((ROOT/'references/game-references.json').read_text())['games']
    assert json.loads((ROOT/'gallery/games.js').read_text().removeprefix('window.PIXEL_GAMES = ').rstrip().removesuffix(';'))==games
    assert json.loads((ROOT/'gallery/data.js').read_text().removeprefix('window.PIXEL_LIBRARY = ').rstrip().removesuffix(';'))==data
    assert len(games)==43
    assert len({g['id'] for g in games})==len(games)
    assert resolve(games,'macpixel')['id']=='GR-017'
    assert resolve(games,'McPixel 3')['id']=='GR-018'
    for g in games:
        resolve(data['styles'],g['base_style'])
        assert g['sources'] and g['official_url'].startswith('https://')
        compile_prompt(data,g['base_style'],'scene','原创小镇',game=g)
        for v in g.get('variants',[]):
            result=compile_prompt(data,g['base_style'],v['kind'],'原创素材',game=g,variant=v['id'])
            assert result['brief']['game_variant']==v['id']
            assert v['projection_zh'] in result['zh']
    for ident in ['GR-019','GR-020','GR-021']:
        g=resolve(games,ident)
        for variant in ['overworld-character','battle-front','battle-back']:
            p=compile_prompt(data,g['base_style'],'sprite','原创生物',game=g,variant=variant)
            assert p['brief']['game_variant']==variant
            assert p['brief']['native_canvas']==([64,64] if variant.startswith('battle') else ([16,32] if ident=='GR-021' else [16,16]))
        try:compile_prompt(data,g['base_style'],'scene','x',game=g,variant='battle-front')
        except ValueError:pass
        else:raise AssertionError('Conflicting game variant accepted')
    checks.append('43 game profiles compile with unique IDs; all asset variants route correctly; McPixel aliases and three Pokemon generations resolve')
    for args in [('PX-999','scene','x'),('PX-001','scene','')]:
        try:compile_prompt(data,*args)
        except ValueError:pass
        else:raise AssertionError('Invalid inputs accepted')
    try:compile_prompt(data,'PX-005','scene','x',size=[32,32],aspect='16:9')
    except ValueError:pass
    else:raise AssertionError('Conflicting aspect/native size accepted')
    with tempfile.TemporaryDirectory(prefix='pixel-library-check-') as temp:
        temp=Path(temp)
        im=Image.new('RGBA',(4,4),'#0F380F');im.putpixel((1,1),(255,0,0,128));im.save(temp/'bad.png')
        r=inspect(temp/'bad.png',palette='gameboy',binary_alpha=True,scale=2)
        assert not r['checks']['palette'] and not r['checks']['binary_alpha'] and not r['checks']['uniform_display_blocks']
        im=Image.new('RGBA',(2,2));im.putpixel((0,0),(255,1,1,0));im.save(temp/'invisible.png')
        assert inspect(temp/'invisible.png',palette='gameboy',binary_alpha=True)['status']=='pass'
    checks.append('Negative fixtures reject off-palette color, partial alpha, nonuniform zoom and contradictory size/aspect; invisible RGB ignored')
    result={'checked_at':'2026-11-30','status':'pass','checks':checks,'limits':['AI scene-board grid and palette counts not validated','Sample sprites are palette/template prototypes, not user-approved final art','Bundled game exporters/generators not exhaustively tested','English prompt template preserves supplied subject language; semantic translation is agent-assisted']}
    (ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
