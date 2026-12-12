#!/usr/bin/env python3
"""habits - tracker simple de habitos (JSON local)."""
from __future__ import annotations
import argparse, json, os, datetime as dt
from pathlib import Path
DB = Path(os.environ.get('HABITS_DB', Path.home()/'.habits.json'))

def load():
    if DB.exists():
        try: return json.loads(DB.read_text(encoding='utf-8'))
        except Exception: pass
    return {'habits': []}

def save(d): DB.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')

def today(): return dt.date.today().isoformat()

def find(data,name):
    for h in data['habits']:
        if h['name']==name: return h
    return None

def cmd_add(a):
    d=load();
    if find(d,a.name): print('Ya existe'); return
    d['habits'].append({'name':a.name,'done':[]}); save(d); print(f'Agregado: {a.name}')

def cmd_list(a):
    d=load();
    if not d['habits']: print('Sin habitos. Usa: habits.py add "Leer"'); return
    t=today()
    for h in d['habits']:
        mark='x' if t in h['done'] else ' '
        streak=0; day=dt.date.today()
        while day.isoformat() in h['done']:
            streak+=1; day-=dt.timedelta(days=1)
        print(f"[{mark}] {h['name']}  (racha: {streak}d, total: {len(h['done'])})")

def cmd_done(a):
    d=load(); h=find(d,a.name)
    if not h: print('No existe'); return
    t=today()
    if t not in h['done']: h['done'].append(t); save(d); print('Marcado hoy')
    else: print('Ya estaba marcado hoy')

def cmd_rm(a):
    d=load(); n=len(d['habits']); d['habits']=[h for h in d['habits'] if h['name']!=a.name]
    save(d); print('Eliminado' if len(d['habits'])!=n else 'No existia')

def main():
    p=argparse.ArgumentParser(prog='habits')
    s=p.add_subparsers(dest='cmd', required=True)
    a=s.add_parser('add'); a.add_argument('name'); a.set_defaults(fn=cmd_add)
    l=s.add_parser('list'); l.set_defaults(fn=cmd_list)
    d=s.add_parser('done'); d.add_argument('name'); d.set_defaults(fn=cmd_done)
    r=s.add_parser('rm'); r.add_argument('name'); r.set_defaults(fn=cmd_rm)
    args=p.parse_args(); args.fn(args)
if __name__=='__main__': main()
