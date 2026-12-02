#!/usr/bin/env python3
"""Build a local, offline, searchable HTML catalog from SkillsHub metadata JSON."""
import json, html
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def load(name,default):
    p=ROOT/name
    try: return json.loads(p.read_text(encoding='utf-8'))
    except Exception: return default
apps=load('app_catalog.json',{})
sources=load('sources.json',{})
mcp=load('mcp_catalogs.json',{})
integrations=load('integration_matrix.json',{})
registry_catalog=load('registry_catalog.json',{})
skillcat=load('catalog.json',{})
registry_rows=[]
for key, label in [('skill_registries','Skill registry'),('mcp_registries','MCP registry'),('plugin_and_extension_directories','Plugin / extension directory'),('automation_and_tool_directories','Automation / tool directory')]:
    for row in registry_catalog.get(key,[]):
        item=dict(row); item['type']=label; item.setdefault('description', item.get('supports') or item.get('mode') or '')
        registry_rows.append(item)
seen={str(x.get('url','')).rstrip('/').casefold() for x in registry_rows}
for row in mcp.get('registries',[]):
    url=str(row.get('url','')).rstrip('/').casefold()
    if url and url not in seen:
        item=dict(row); item.setdefault('description', item.get('type',''))
        registry_rows.append(item); seen.add(url)
payload={'apps':apps.get('categories',[]),'repos':sources.get('repositories',[]),'indexes':sources.get('discovery_catalogs',[]),'registries':registry_rows,'integrations':integrations.get('integrations',[]),'skills':skillcat.get('skills',[])}
blob=json.dumps(payload,ensure_ascii=False).replace('</','<\\/')
page=r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SkillsHub Local Dashboard</title>
<style>
:root{font-family:Inter,Segoe UI,Arial,sans-serif;color-scheme:light dark}body{margin:0;background:Canvas;color:CanvasText}header{padding:26px max(20px,calc((100vw - 1180px)/2));background:color-mix(in srgb,CanvasText 7%,Canvas)}h1{margin:0 0 8px}main{max-width:1180px;margin:auto;padding:22px}.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}.stat,.panel,.card{border:1px solid color-mix(in srgb,CanvasText 16%,Canvas);border-radius:12px;padding:14px}.stat b{font-size:24px;display:block}.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}.tabs button,.filters input,.filters select{font:inherit;padding:10px 12px;border:1px solid color-mix(in srgb,CanvasText 20%,Canvas);border-radius:9px;background:Canvas;color:CanvasText}.tabs button.active{background:CanvasText;color:Canvas}.filters{display:flex;gap:10px;margin:14px 0}.filters input{flex:1}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:10px}.card h3{margin:0 0 7px;font-size:16px}.card p{font-size:13px;line-height:1.5;color:color-mix(in srgb,CanvasText 76%,Canvas)}.meta{font-size:11px;color:color-mix(in srgb,CanvasText 65%,Canvas);margin:8px 0}.links a{font-size:12px;margin-right:10px}.tag{font-size:11px;border:1px solid currentColor;border-radius:100px;padding:2px 7px;display:inline-block}.hidden{display:none}.empty{padding:25px;text-align:center;color:GrayText}@media(max-width:620px){.stats{grid-template-columns:repeat(2,1fr)}.filters{flex-direction:column}}
</style></head><body><header><h1>SkillsHub — Local Ecosystem Dashboard</h1><div>Offline catalog generated from your local SkillsHub JSON files. Run build_dashboard.py after syncing to refresh.</div></header><main>
<div class="stats" id="stats"></div><div class="tabs" id="tabs"></div><div class="filters"><input id="q" placeholder="Search names, descriptions, skills, tools, sources…"><select id="category"><option value="">All categories</option></select><select id="type"><option value="">All types</option></select></div><div id="results" class="grid"></div><p class="meta">Catalogs show candidate sources and products, not proof of safety, license rights, or current compatibility. Skills and MCP tools are not interchangeable.</p></main>
<script>
const DB=__DATA__;
const state={tab:'apps'};
const $=id=>document.getElementById(id);
const safe=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const A=[];for(const c of DB.apps)for(const a of c.apps)A.push({...a,group:c.label});
const T=[['apps','Apps & frameworks',A.length],['skills','Collected skills',DB.skills.length],['repos','Git repositories',DB.repos.length],['indexes','Discovery indexes',DB.indexes.length],['registries','Registries & directories',DB.registries.length],['integrations','Agent integrations',DB.integrations.length]];
$('stats').innerHTML=T.map(x=>`<div class="stat"><b>${x[2]}</b>${x[1]}</div>`).join('');
$('tabs').innerHTML=T.map(x=>`<button data-tab="${x[0]}" class="${x[0]===state.tab?'active':''}">${x[1]} (${x[2]})</button>`).join('');
$('tabs').addEventListener('click',e=>{const b=e.target.closest('button[data-tab]');if(!b)return;state.tab=b.dataset.tab;render()});
function card(title,desc,meta,links=[]){return `<article class="card"><h3>${safe(title)}</h3><p>${safe(desc||'No description provided.')}</p><div class="meta">${safe(meta||'')}</div><div class="links">${links.filter(x=>x.url).map(x=>`<a href="${safe(x.url)}" target="_blank" rel="noopener noreferrer">${safe(x.label||'Open')}</a>`).join('')}</div></article>`}
function rows(){switch(state.tab){case'apps':return A.map(a=>({title:a.name,desc:a.notes,meta:`${a.group} · ${a.kind} · ${a.integration}`,cat:a.group,type:a.kind,links:[{label:'Website',url:a.website},{label:'Docs',url:a.docs}]}));case'skills':return DB.skills.map(s=>({title:s.name,desc:s.description,meta:`${s.source_id||'local'} · ${s.hub_path||''}`,cat:s.source_id,type:'Agent Skill',links:[{label:'Source',url:s.source_url}]}));case'repos':return DB.repos.map(r=>({title:r.id,desc:r.notes,meta:`${r.enabled===false?'Disabled':'Enabled'} · ${r.source_role||'Git repository'}`,cat:r.source_role||'Repository',type:'Git source',links:[{label:'Repository',url:r.git_url}]}));case'indexes':return DB.indexes.map(x=>({title:x.name,desc:x.kind,meta:'Discovery/index only',cat:x.kind,type:'Index',links:[{label:'Open',url:x.url}]}));case'registries':return DB.registries.map(x=>({title:x.name,desc:x.description||x.supports||x.mode,meta:x.type||x.mode,cat:x.type||x.mode,type:'Registry / directory',links:[{label:'Open',url:x.url}]}));case'integrations':return DB.integrations.map(x=>({title:x.agent,desc:x.evidence,meta:`${x.mode} · ${x.setup}`,cat:x.mode,type:'Integration',links:[{label:'Official docs',url:x.docs}]}));default:return[]}}
function render(){document.querySelectorAll('[data-tab]').forEach(b=>b.classList.toggle('active',b.dataset.tab===state.tab));const data=rows();const categories=[...new Set(data.map(x=>x.cat).filter(Boolean))].sort();$('category').innerHTML='<option value="">All categories</option>'+categories.map(c=>`<option>${safe(c)}</option>`).join('');const types=[...new Set(data.map(x=>x.type).filter(Boolean))].sort();$('type').innerHTML='<option value="">All types</option>'+types.map(c=>`<option>${safe(c)}</option>`).join('');filter()}
function filter(){const q=$('q').value.toLowerCase(),c=$('category').value,t=$('type').value;const data=rows().filter(x=>(!q||[x.title,x.desc,x.meta,x.cat].join(' ').toLowerCase().includes(q))&&(!c||x.cat===c)&&(!t||x.type===t));$('results').innerHTML=data.length?data.map(x=>card(x.title,x.desc,x.meta,x.links)).join(''):'<div class="empty">No matches. Clear filters or update your SkillsHub catalog.</div>'}
$('q').addEventListener('input',filter);$('category').addEventListener('change',filter);$('type').addEventListener('change',filter);render();
</script></body></html>'''.replace('__DATA__',blob)
(ROOT/'dashboard.html').write_text(page,encoding='utf-8')
print('Built dashboard.html')
