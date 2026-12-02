#!/usr/bin/env python3
"""Create a safe shared ~/.agents/skills link to the canonical SkillsHub skills folder.

Dry-run by default. On Windows uses a directory junction (no Developer Mode/admin required in
normal local Windows setups); on POSIX uses a symlink. Existing folders are never overwritten.
"""
from __future__ import annotations
import argparse, os, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=(ROOT/'skills').resolve()
TARGET=Path.home()/'.agents'/'skills'

def main():
    p=argparse.ArgumentParser(description='Link Codex/Qwen and compatible agents to one shared SkillsHub folder')
    p.add_argument('--apply',action='store_true',help='actually create the link; default only prints the plan')
    args=p.parse_args()
    SOURCE.mkdir(parents=True,exist_ok=True)
    print(f'Canonical SkillsHub skills: {SOURCE}')
    print(f'Shared agent skills path:    {TARGET}')
    print('This shared path is documented for OpenAI Codex and Qwen Code. Other agents may use different paths/adapters.')
    if TARGET.exists() or TARGET.is_symlink():
        if TARGET.is_symlink() or (os.name=='nt' and TARGET.is_dir()):
            try:
                resolved=TARGET.resolve()
                if resolved==SOURCE:
                    print('Already linked correctly. No changes needed.'); return 0
            except OSError: pass
        print('Refusing to replace existing path. Back it up and inspect it manually, or keep using Skills CLI adapters.')
        return 2
    if not args.apply:
        print('\nDry run only. Re-run with --apply to create the link.')
        return 0
    TARGET.parent.mkdir(parents=True,exist_ok=True)
    if os.name=='nt':
        # mklink /J creates a junction and usually avoids symlink privilege requirements.
        cmd=['cmd','/c','mklink','/J',str(TARGET),str(SOURCE)]
        r=subprocess.run(cmd,text=True,capture_output=True)
        if r.returncode:
            print(r.stdout); print(r.stderr,file=sys.stderr); return r.returncode
        print(r.stdout.strip() or 'Directory junction created.')
    else:
        TARGET.symlink_to(SOURCE,target_is_directory=True)
        print('Directory symlink created.')
    print('Restart supported agents and verify skill discovery with a small test task.')
    return 0
if __name__=='__main__': raise SystemExit(main())
