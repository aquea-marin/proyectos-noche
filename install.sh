#!/usr/bin/env bash
set -u
# Instalador simple de herramientas de proyectos-noche (BETA)

RED=$'\033[1;31m'; GRN=$'\033[1;32m'; YEL=$'\033[1;33m'; CYA=$'\033[1;36m'; RST=$'\033[0m'
ok(){ echo "${GRN}[ok]${RST} $*"; }
warn(){ echo "${YEL}[!]${RST} $*"; }
bad(){ echo "${RED}[x]${RST} $*"; }
info(){ echo "${CYA}[*]${RST} $*"; }
have(){ command -v "$1" >/dev/null 2>&1; }

detect_pm() {
  if have pacman; then echo pacman; return; fi
  if have apt-get; then echo apt; return; fi
  if have dnf; then echo dnf; return; fi
  echo unknown
}

missing=()
have python3 || missing+=("python3")
have git || missing+=("git")

echo "${CYA}== Proyectos Noche - setup (BETA) ==${RST}"
echo "Requisitos básicos: python3, git (bash para scripts)"
echo

if [ ${#missing[@]} -eq 0 ]; then
  ok "Tienes lo básico."
else
  bad "Te faltan ${#missing[@]} cosas: ${missing[*]}"
  read -rp "Te faltó ${missing[*]}. ¿Te las instalo? [Y/n]: " ans
  ans=${ans:-Y}
  case "$ans" in
    y|Y|s|S|si|SI)
      pm=$(detect_pm)
      case "$pm" in
        pacman) sudo pacman -S --needed python git ;;
        apt) sudo apt-get update && sudo apt-get install -y python3 git ;;
        dnf) sudo dnf install -y python3 git ;;
        *) bad "No detecté gestor de paquetes. Instala manualmente: ${missing[*]}"; exit 1 ;;
      esac
      ;;
    *) warn "Ok, no instalo nada. Instala manualmente: ${missing[*]}"; exit 1 ;;
  esac
fi

chmod +x snippetbox/snip.sh dungeon-c/build.sh 2>/dev/null || true
ok "Listo."
echo "Prueba:"
echo "  python3 tasklite/tasklite.py list"
echo "  python3 habits/habits.py list"
echo "  python3 focus-timer/focus_timer.py --focus 25 --break 5 --rounds 1"
echo "  python3 expense-tracker/expenses.py summary"
