#!/usr/bin/env python3
"""tasklite - gestor de tareas minimalista en CLI.
Creado: 2026-12-04 00:40 CET
Uso:
  tasklite.py add "Comprar leche" --tag casa
  tasklite.py list
  tasklite.py done 1
  tasklite.py rm 1
"""
from __future__ import annotations
import argparse, json, os, sys, datetime as dt
from pathlib import Path

DB = Path(os.environ.get("TASKLITE_DB", Path.home()/".tasklite.json"))

def load():
    if DB.exists():
        try: return json.loads(DB.read_text(encoding="utf-8"))
        except Exception: return {"tasks": []}
    return {"tasks": []}

def save(data):
    DB.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

def next_id(tasks):
    return max([t["id"] for t in tasks], default=0) + 1

def cmd_add(args):
    data = load()
    task = {
        "id": next_id(data["tasks"]),
        "text": args.text,
        "done": False,
        "tag": args.tag or "",
        "created": dt.datetime.now().isoformat(timespec="seconds"),
    }
    data["tasks"].append(task)
    save(data)
    print(f"Agregada #{task['id']}: {task['text']}")

def cmd_list(args):
    data = load(); tasks = data["tasks"]
    if args.all is False:
        tasks = [t for t in tasks if not t["done"]]
    if args.tag:
        tasks = [t for t in tasks if t.get("tag") == args.tag]
    if not tasks:
        print("No hay tareas."); return
    for t in tasks:
        mark = "x" if t["done"] else " "
        tag = f" @{t['tag']}" if t.get("tag") else ""
        print(f"[{mark}] {t['id']:>3}  {t['text']}{tag}")

def find(tasks, tid):
    for t in tasks:
        if t["id"] == tid: return t
    return None

def cmd_done(args):
    data = load(); t = find(data["tasks"], args.id)
    if not t: print("No existe esa tarea."); sys.exit(1)
    t["done"] = True; save(data); print(f"Completada #{t['id']}")

def cmd_rm(args):
    data = load(); before = len(data["tasks"])
    data["tasks"] = [t for t in data["tasks"] if t["id"] != args.id]
    if len(data["tasks"]) == before: print("No existe esa tarea."); sys.exit(1)
    save(data); print(f"Eliminada #{args.id}")

def cmd_clear(args):
    data = load(); data["tasks"] = [t for t in data["tasks"] if not t["done"]]
    save(data); print("Tareas completadas limpiadas.")

def main():
    p = argparse.ArgumentParser(prog="tasklite", description="Gestor de tareas minimalista")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("text"); a.add_argument("--tag", "-t"); a.set_defaults(fn=cmd_add)
    l = sub.add_parser("list"); l.add_argument("--all","-a", action="store_true"); l.add_argument("--tag","-t"); l.set_defaults(fn=cmd_list)
    d = sub.add_parser("done"); d.add_argument("id", type=int); d.set_defaults(fn=cmd_done)
    r = sub.add_parser("rm"); r.add_argument("id", type=int); r.set_defaults(fn=cmd_rm)
    c = sub.add_parser("clear"); c.set_defaults(fn=cmd_clear)
    args = p.parse_args(); args.fn(args)

if __name__ == "__main__":
    main()
