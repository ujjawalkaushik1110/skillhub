#!/usr/bin/env python3
"""Promote one selected skills.sh text snapshot from quarantine into active SkillsHub skills."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil, os
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
INCOMING=ROOT/'incoming'/'skills-sh'
SKILLS=ROOT/'skills'

def frontmatter(path):
    text=path.read_text(encoding='utf-8',errors='replace')
    m=re.match(r'\A\ufeff?---\s*\r?\n(.*?)\r?\n---(?:\s*\r?\n|$)',text,re.S)
    if not m: raise ValueError('SKILL.md has no valid YAML frontmatter block')
    meta={}
    for key in ('name','description','license','compatibility'):
        x=re.search(r'(?m)^\s*'+re.escape(key)+r'\s*:\s*(.*?)\s*$',m.group(1))
        if x: meta[key]=x.group(1).strip().strip('"\'')
    name=meta.get('name','')
    desc=meta.get('description','')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name) or len(name)>64: raise ValueError('Skill name must be lowercase letters/numbers/hyphens and <=64 chars')
    if not desc or len(desc)>1024: raise ValueError('Skill description missing or >1024 chars')
    return meta

def main():
    p=argparse.ArgumentParser(description='Promote a reviewed incoming skills.sh snapshot')
    p.add_argument('folder',help='exact folder name under incoming/skills-sh')
    p.add_argument('--apply',action='store_true',help='copy into active skills folder; default is a dry run')
    args=p.parse_args()
    source=(INCOMING/args.folder)
    if not source.is_dir() or source.resolve().parent != INCOMING.resolve():
        print('Folder not found directly under incoming/skills-sh.'); return 2
    incoming_meta=source/'SKILLSHUB_INCOMING.json'
    if not incoming_meta.is_file(): print('Missing quarantine metadata marker; refusing.'); return 2
    meta=json.loads(incoming_meta.read_text(encoding='utf-8'))
    sf=list(source.rglob('SKILL.md'))
    if len(sf)!=1: print(f'Expected exactly one SKILL.md; found {len(sf)}.'); return 2
    skill_root=sf[0].parent
    fm=frontmatter(sf[0])
    dest_name=fm['name']
    dest=SKILLS/dest_name
    if dest.exists(): print(f'Active skill already exists: {dest}. Resolve conflict manually; nothing overwritten.'); return 2
    print(f"Source registry ID: {meta.get('id')}")
    print(f"Skill name:         {dest_name}")
    print(f"License field:      {fm.get('license','not stated in frontmatter; check upstream license files')}")
    print(f"Destination:        {dest}")
    print('No skill scripts are executed. This only copies files.')
    if not args.apply: print('\nDry run. Review files and license, run SkillsHub audit, then re-run with --apply.'); return 0
    SKILLS.mkdir(exist_ok=True)
    shutil.copytree(skill_root,dest,symlinks=False,ignore=shutil.ignore_patterns('.git','node_modules','__pycache__','.venv','venv'))
    digest=hashlib.sha256((dest/'SKILL.md').read_bytes()).hexdigest()
    provenance={'managed_by':'SkillsHub','source_type':'skills.sh-api-snapshot','source_id':meta.get('id'),'upstream_source':meta.get('source'),'registry_hash':meta.get('hash'),'skill_sha256':digest,'promoted_at':meta.get('synced_at'),'license_field':fm.get('license'),'status':'user-promoted-from-quarantine'}
    (dest/'.skillshub-managed.json').write_text(json.dumps(provenance,indent=2),encoding='utf-8')
    (dest/'PROVENANCE.md').write_text('# Provenance\n\nImported from a published skills.sh API file snapshot. Verify the upstream repository, package license, bundled scripts and current integrity before use.\n',encoding='utf-8')
    print('Promoted successfully. Run `py -3 scripts/skillshub.py audit` and install only after manual review.')
    return 0
if __name__=='__main__': raise SystemExit(main())
