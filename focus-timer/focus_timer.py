#!/usr/bin/env python3
"""focus_timer - temporizador Pomodoro simple en terminal (sin dependencias)."""
from __future__ import annotations
import argparse, time, sys

def countdown(label: str, minutes: int) -> None:
    total = minutes * 60
    while total >= 0:
        m, s = divmod(total, 60)
        print(f"\r{label} {m:02d}:{s:02d} ", end="", flush=True)
        time.sleep(1)
        total -= 1
    print()

def main() -> None:
    p = argparse.ArgumentParser(description="Pomodoro/focus timer")
    p.add_argument("--focus", type=int, default=25, help="minutos de enfoque")
    p.add_argument("--break", dest="brk", type=int, default=5, help="minutos de descanso")
    p.add_argument("--rounds", type=int, default=4)
    a = p.parse_args()
    print(f"Focus {a.focus}m / Break {a.brk}m x{a.rounds}")
    for i in range(1, a.rounds + 1):
        print(f"== Ronda {i}/{a.rounds} ==")
        countdown("FOCO    ", a.focus)
        if i < a.rounds:
            countdown("DESCANSO", a.brk)
    print("Listo. Buena sesión.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nCancelado.")
        sys.exit(1)
