#!/usr/bin/env python3
"""Build explicit 16x16 palette-comparison samples from the MIT Studio grid template.
These are template/prototype samples, not separate hand-approved styles.
"""
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'vendor/studio/scripts'))
import character
import pixel_art

def nearest(color, palette):
    rgb=pixel_art.rgba(color)[:3]
    return min(palette,key=lambda h:sum((a-b)**2 for a,b in zip(rgb,pixel_art.rgba(h)[:3])))

def main():
    data=json.loads((ROOT/'references/catalog.json').read_text())
    template=json.loads((ROOT/'vendor/studio/assets/templates/character.json').read_text())
    pals={p['id']:p['colors'] for p in data['palettes']}
    summaries=[]
    for s in data['styles']:
        out=ROOT/'assets/sprites'/s['id'];out.mkdir(parents=True,exist_ok=True)
        colors={k:nearest(v,pals[s['palette']]) for k,v in template['colors'].items()}
        recipe={'name':s['id']+'-palette-sample','parts':['coat'],'colors':colors,'directions':4}
        source,clips=character.build_source(recipe,template)
        path=out/'source.json';path.write_text(json.dumps(source,ensure_ascii=False,indent=2)+'\n')
        (out/'recipe.json').write_text(json.dumps(recipe,indent=2)+'\n')
        pixel_art.render(path,out,scale=4,columns=4)
        _,images,_=pixel_art.load_sprite(path)
        images[0].save(out/'native.png')
        images[0].resize((images[0].width*8,images[0].height*8),resample=0).save(out/'zoom.png')
        (out/'animations.json').write_text(json.dumps(clips,indent=2)+'\n')
        summaries.append({'style':s['id'],'native_size':list(images[0].size),'frames':len(images),'source':'MIT Pixel Art Studio character grid; palette remapped recipe','status':'prototype palette comparison, not approved artwork'})
    (ROOT/'references/sprite-samples.json').write_text(json.dumps(summaries,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'samples':len(summaries),'frames_per_sample':summaries[0]['frames'],'native_size':summaries[0]['native_size']}))

if __name__=='__main__':main()
