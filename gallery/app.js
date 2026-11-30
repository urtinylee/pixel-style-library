'use strict';
const D = window.PIXEL_LIBRARY;
const G = window.PIXEL_GAMES || [];
const $ = s => document.querySelector(s);
let kind = 'scene', category = '全部', gameCategory = '全部', selected = null, game = null;
const themes = {scene:'冬日咖啡馆内，窗外下雪，一只橘猫趴在窗边，桌上有热咖啡。温暖、安宁、治愈。',sprite:'一名背着旅行包的原创小旅行者，站立姿态，主体完整入框。'};
function node(tag, cls, text) { const n=document.createElement(tag); if(cls)n.className=cls; if(text!==undefined)n.textContent=text; return n; }
function palette(id) { return D.palettes.find(x=>x.id===id); }
function swatches(p) { const wrap=node('div','swatches'); p.colors.forEach(c=>{const n=node('span');n.style.backgroundColor=c;n.title=c;wrap.append(n);});return wrap; }
function position(s) { return `${(s.cell[1]-1)*100/3}% ${(s.cell[0]-1)*100/2}%`; }
function preview(el,s,k) {
  el.classList.toggle('sprite',k==='sprite');el.replaceChildren();
  if(k==='sprite'){const im=node('img');im.src=`../assets/sprites/${s.id}/native.png`;im.alt='同一16×16角色模板的配色样张';el.append(im);el.style.backgroundPosition='0 0';}
  else el.style.backgroundPosition=position(s);
}
function render() {
  const q=$('#search').value.trim().toLowerCase();
  const list=D.styles.filter(s=>(category==='全部'||s.category===category)&&[s.id,s.name_zh,s.name_en,s.palette,...s.tags].join(' ').toLowerCase().includes(q));
  $('#grid').replaceChildren();$('#empty').hidden=!!list.length;$('#count').textContent=`${list.length} / ${D.styles.length}`;
  $('#gallery-note').textContent=kind==='scene'?'同一场景，不同视觉方向。AI 视觉参考，未核验原生网格或色数。':'同一 16×16 模板，仅对比色板；可下载网格源文件。它不是每种画风的最终角色设计。';
  list.forEach(s=>{const b=node('button','card');b.setAttribute('aria-label',`查看 ${s.id} ${s.name_zh}`);const img=node('div','preview');preview(img,s,kind);const top=node('div','card-top');top.append(node('h2','',s.name_zh),node('span','code',s.id));b.append(img,top,node('p','subline',`${s.name_en} · ${s.palette}`),swatches(palette(s.palette)));b.onclick=()=>openStyle(s,null);$('#grid').append(b);});
}
function updateKind(k) {
  kind=k;document.querySelectorAll('[data-kind]').forEach(b=>b.classList.toggle('active',b.dataset.kind===kind));render();
}
function makeGames() {
  const container=$('#games');container.replaceChildren();
  const q=$('#game-search').value.trim().toLowerCase();
  const matches=G.filter(g=>(gameCategory==='全部'||g.category===gameCategory)&&[g.id,g.name_zh,g.name_en,g.category,g.projection_zh,g.edition||'',...g.aliases].join(' ').toLowerCase().includes(q));
  $('#game-empty').hidden=!!matches.length;
  $('#game-count').textContent=`${matches.length} / ${G.length} 个参照`;
  matches.forEach(g=>{const s=D.styles.find(x=>x.id===g.base_style);const card=node('article','game-card');card.append(node('span','small',`${g.id} / ${g.category}`),node('h2','',g.name_zh),node('p','',g.name_en));if(g.edition)card.append(node('p','caption',g.edition));card.append(node('p','',g.traits_zh));const links=node('div','links');const use=node('button','','使用这个方向');use.onclick=()=>openStyle(s,g);const a=node('a','','官方资料 ↗');a.href=g.official_url;a.target='_blank';a.rel='noopener noreferrer';links.append(use,a);card.append(links);if(g.aliases.length)card.append(node('span','code','搜索别名：'+g.aliases.join(' / ')));container.append(card);});
}
function currentGame() {
  if(!game || !game.variants)return game;
  const v=game.variants.find(x=>x.id===$('#game-variant').value);
  if(!v)return game;
  return {...game,projection_zh:v.projection_zh,projection_en:v.projection_en,traits_zh:game.traits_zh+' '+v.traits_zh,traits_en:game.traits_en+' '+v.traits_en};
}
function configureVariants() {
  const options=game&&game.variants?game.variants.filter(v=>v.kind===$('#kind').value):[];
  const previous=$('#game-variant').value;
  $('#game-variant').replaceChildren();$('#variant-field').hidden=!options.length;
  options.forEach(v=>{const op=node('option','',v.name_zh);op.value=v.id;$('#game-variant').append(op);});
  if(options.some(x=>x.id===previous))$('#game-variant').value=previous;
  applyVariantSize();
}
function applyVariantSize() {
  const v=game&&game.variants?game.variants.find(v=>v.id===$('#game-variant').value):null;
  const size=v&&v.suggested_native?v.suggested_native:selected.sprite_native;
  const value=size.join('x');
  if(![...$('#size').options].some(x=>x.value===value)){const op=node('option','',value);op.value=value;$('#size').append(op);}
  $('#size').value=value;
}
function showDetails() {
  preview($('#detail-preview'),selected,$('#kind').value);
  $('#preview-caption').textContent=$('#kind').value==='scene'?(game?'左图是基础画风参考，不是该游戏截图。':'AI 视觉方向参考；实际像素网格与色数未核验。'):'可编辑 16×16 配色模板；此样张不是最终角色设计。';
  $('#detail-id').textContent=game?`${game.id} → ${selected.id}`:selected.id;
  $('#detail-name').textContent=game?game.name_zh:selected.name_zh;
  $('#detail-traits').textContent=game?game.traits_zh:selected.traits_zh;
  const specs=$('#specs');specs.replaceChildren();
  const active=currentGame();
  if(game&&game.edition)specs.append(node('dt','','参照版本'),node('dd','',game.edition));
  [['视角',active?active.projection_zh:selected.projection_zh],['场景建议',selected.scene_native.join(' × ')],['角色建议',$('#size').value.replace('x',' × ')],['抖动',selected.dither_zh]].forEach(([a,b])=>specs.append(node('dt','',a),node('dd','',b)));
  const links=$('#source-links');links.replaceChildren();
  if(game){const a=node('a','','官方资料 ↗');a.href=game.official_url;a.target='_blank';a.rel='noopener noreferrer';links.append(a);}
  else{const a=node('a','','角色网格源文件');a.href=`../assets/sprites/${selected.id}/source.json`;a.download=`${selected.id}-source.json`;links.append(a);const b=node('a','','原生角色 PNG');b.href=`../assets/sprites/${selected.id}/native.png`;b.download=`${selected.id}-native.png`;links.append(b);}
}
function openStyle(s,g) {
  selected=s;game=g;$('#copy-status').textContent='';$('#kind').value=kind;
  $('#palette').replaceChildren();D.palettes.forEach(p=>{const op=node('option','',`${p.id} · ${p.colors.length} 色`);op.value=p.id;$('#palette').append(op);});$('#palette').value=(g&&g.default_palette)||s.palette;
  $('#size').value=s.sprite_native.join('x');$('#theme').value=themes[kind];
  configureVariants();showDetails();updatePrompt();if(!$('#detail').open)$('#detail').showModal();
}
function compilePrompt(s,k,theme,p,aspect,size,noText,g) {
  let extraZh=aspect?`\n横纵比例：${aspect}。`:'',extraEn=aspect?`\nAspect ratio: ${aspect}.`:'';
  if(noText){extraZh+='\n画面不要文字。';extraEn+='\nNo text in the image.';}
  const values={...s,theme,palette:p.id,colors:(p.anchors||p.colors).join(', '),width:size[0],height:size[1],extra_zh:extraZh,extra_en:extraEn};
  if(g){values.traits_zh+='\n游戏视觉参照提炼：'+g.traits_zh;values.traits_en+='\nGame-reference visual interpretation: '+g.traits_en;values.projection_zh=g.projection_zh;values.projection_en=g.projection_en;}
  const format=t=>t.replace(/\{([a-z_]+)\}/g,(_,key)=>values[key]);
  return {zh:format(D.prompt_recipe[k+'_zh']),en:format(D.prompt_recipe[k+'_en'])};
}
window.compilePixelPrompt=compilePrompt;
function updatePrompt() {
  if(!selected)return;
  const k=$('#kind').value,p=palette($('#palette').value),size=$('#size').value.split('x').map(Number);
  $('#aspect-field').hidden=k==='sprite';$('#size-field').hidden=k==='scene';
  const w=$('#palette-swatches');w.replaceChildren(...Array.from(swatches(p).children));
  if(!$('#theme').value.trim()){$('#prompt').value='请先填写你的画面主题。';return;}
  const prompts=compilePrompt(selected,k,$('#theme').value,p,k==='scene'?$('#aspect').value:'',size,$('#no-text').checked,currentGame());
  $('#prompt').value=prompts[$('#language').value];$('#copy-status').textContent='';
}
document.querySelectorAll('[data-tab]').forEach(b=>b.onclick=()=>{const isStyles=b.dataset.tab==='styles';$('#style-section').hidden=!isStyles;$('#game-section').hidden=isStyles;document.querySelectorAll('[data-tab]').forEach(x=>x.classList.toggle('active',x===b));});
document.querySelectorAll('[data-kind]').forEach(b=>b.onclick=()=>updateKind(b.dataset.kind));
['全部',...new Set(D.styles.map(s=>s.category))].forEach(c=>{const b=node('button',c==='全部'?'active':'',c);b.onclick=()=>{category=c;$('#categories').querySelectorAll('button').forEach(x=>x.classList.toggle('active',x===b));render();};$('#categories').append(b);});
['全部',...new Set(G.map(g=>g.category))].forEach(c=>{const b=node('button',c==='全部'?'active':'',c);b.onclick=()=>{gameCategory=c;$('#game-categories').querySelectorAll('button').forEach(x=>x.classList.toggle('active',x===b));makeGames();};$('#game-categories').append(b);});
$('#search').oninput=render;$('#game-search').oninput=makeGames;$('#close').onclick=()=>$('#detail').close();$('#prompt-form').onsubmit=e=>e.preventDefault();
$('#kind').onchange=()=>{const k=$('#kind').value;$('#theme').value=themes[k];configureVariants();showDetails();updatePrompt();};
$('#game-variant').onchange=()=>{applyVariantSize();showDetails();updatePrompt();};
['palette','aspect','size','language','no-text'].forEach(id=>$('#'+id).onchange=updatePrompt);
$('#theme').oninput=()=>{themes[$('#kind').value]=$('#theme').value;updatePrompt();};
$('#copy').onclick=async()=>{if(!$('#theme').value.trim()){$('#copy-status').textContent='先填写主题';return;}try{if(navigator.clipboard&&window.isSecureContext)await navigator.clipboard.writeText($('#prompt').value);else{$('#prompt').focus();$('#prompt').select();if(!document.execCommand('copy'))throw Error('clipboard');}$('#copy-status').textContent='已复制';}catch{$('#prompt').focus();$('#prompt').select();$('#copy-status').textContent='请按 ⌘C / Ctrl+C 复制';}};
$('#download').onclick=()=>{if(!$('#theme').value.trim()){$('#copy-status').textContent='先填写主题';return;}const plan={style_id:selected.id,reference_game:game?game.id:null,game_variant:game&&game.variants?$('#game-variant').value:null,kind:$('#kind').value,palette:$('#palette').value,theme:$('#theme').value,native_canvas:$('#kind').value==='sprite'?$('#size').value.split('x').map(Number):null,aspect:$('#kind').value==='scene'?$('#aspect').value:null,no_text:$('#no-text').checked,prompt:$('#prompt').value,language:$('#language').value,verified_asset:false};const url=URL.createObjectURL(new Blob([JSON.stringify(plan,null,2)],{type:'application/json'}));const a=node('a');a.href=url;a.download=(game?game.id:selected.id)+'-brief.json';a.click();setTimeout(()=>URL.revokeObjectURL(url),2000);};
render();makeGames();
