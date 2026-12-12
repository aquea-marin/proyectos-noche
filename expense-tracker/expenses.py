#!/usr/bin/env python3
"""expenses - registro simple de gastos (CSV local)."""
from __future__ import annotations
import argparse, csv, os, datetime as dt
from pathlib import Path

DB = Path(os.environ.get('EXPENSES_DB', Path.home()/'.expenses.csv'))
FIELDS = ['date','amount','category','note']

def ensure():
    if not DB.exists():
        with DB.open('w', newline='', encoding='utf-8') as f:
            csv.DictWriter(f, fieldnames=FIELDS).writeheader()

def load():
    ensure()
    with DB.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def cmd_add(a):
    ensure()
    row = {'date': a.date or dt.date.today().isoformat(), 'amount': f"{float(a.amount):.2f}",
           'category': a.category, 'note': a.note or ''}
    with DB.open('a', newline='', encoding='utf-8') as f:
        csv.DictWriter(f, fieldnames=FIELDS).writerow(row)
    print(f"Agregado: {row['date']} {row['amount']} {row['category']} {row['note']}")

def cmd_list(a):
    rows = load()
    if a.category: rows=[r for r in rows if r['category']==a.category]
    if not rows: print('Sin gastos.'); return
    total=0.0
    for r in rows[-a.limit:]:
        total+=float(r['amount'])
        print(f"{r['date']}  {float(r['amount']):>8.2f}  {r['category']:<12} {r['note']}")
    print(f"--- total mostrado: {total:.2f} ---")

def cmd_summary(a):
    rows=load()
    by={}
    for r in rows: by[r['category']]=by.get(r['category'],0.0)+float(r['amount'])
    if not by: print('Sin gastos.'); return
    for k,v in sorted(by.items(), key=lambda x:-x[1]):
        print(f"{k:<15} {v:>10.2f}")
    print(f"{'TOTAL':<15} {sum(by.values()):>10.2f}")

def main():
    p=argparse.ArgumentParser(prog='expenses')
    s=p.add_subparsers(dest='cmd', required=True)
    a=s.add_parser('add'); a.add_argument('amount', type=float); a.add_argument('category'); a.add_argument('--note'); a.add_argument('--date'); a.set_defaults(fn=cmd_add)
    l=s.add_parser('list'); l.add_argument('--category'); l.add_argument('--limit', type=int, default=20); l.set_defaults(fn=cmd_list)
    sm=s.add_parser('summary'); sm.set_defaults(fn=cmd_summary)
    args=p.parse_args(); args.fn(args)

if __name__=='__main__': main()
