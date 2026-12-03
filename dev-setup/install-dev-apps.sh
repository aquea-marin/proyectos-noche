#!/usr/bin/env bash
# install-dev-apps.sh - Instala herramientas para programar en muchos lenguajes
# Creado: 2026-12-04 00:40 CET
# Probado objetivo: Pop!_OS / Ubuntu / Debian. Usar con revisión previa.

set -euo pipefail

DRY_RUN=false
for a in "$@"; do [[ "$a" == "--dry-run" ]] && DRY_RUN=true; done
run() { if $DRY_RUN; then echo "[dry-run] $*"; else eval "$@"; fi; }
has() { command -v "$1" >/dev/null 2>&1; }
log() { printf '\033[1;32m[+]\033[0m %s\n' "$*"; }
warn() { printf '\033[1;33m[!]\033[0m %s\n' "$*"; }

if [[ ${EUID:-$(id -u)} -eq 0 ]]; then warn "No se recomienda root; usa un usuario con sudo."; fi
if ! has sudo; then warn "sudo no disponible. Ejecuta como root o instala sudo."; exit 1; fi

log "Actualizando índices apt..."
run "sudo apt-get update"

log "Base de compilación y herramientas comunes..."
run "sudo apt-get install -y build-essential git curl wget unzip zip pkg-config ca-certificates software-properties-common"

log "Python..."
run "sudo apt-get install -y python3 python3-pip python3-venv python3-dev"

log "C/C++..."
run "sudo apt-get install -y gcc g++ make cmake gdb clang clang-format"

log "JavaScript/Node..."
if ! has node; then
  run "curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -"
  run "sudo apt-get install -y nodejs"
else
  log "node ya instalado: $(node -v)"
fi

log "Java..."
run "sudo apt-get install -y default-jdk"

log "Go..."
run "sudo apt-get install -y golang-go"

log "Rust (rustup, usuario)..."
if ! has rustc; then
  run "curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y"
  warn "Carga Rust: source ~/.cargo/env"
else
  log "rustc ya instalado"
fi

log "Ruby..."
run "sudo apt-get install -y ruby-full"

log "PHP..."
run "sudo apt-get install -y php php-cli php-mbstring php-xml"

log "Lua..."
run "sudo apt-get install -y lua5.4"

log "SQLite / DB tools..."
run "sudo apt-get install -y sqlite3"

log "Utilidades dev..."
run "sudo apt-get install -y jq tree ripgrep fd-find fzf tmux neovim httpie || true"

log "Docker (opcional, puede fallar en algunos entornos)..."
run "sudo apt-get install -y docker.io docker-compose-v2 || warn 'Docker no instalado'"

log "Resumen"
for cmd in python3 pip3 gcc g++ make node npm java javac go rustc ruby php lua sqlite3 git docker; do
  if has "$cmd"; then printf "  OK  %s\n" "$cmd"; else printf "  --  %s\n" "$cmd"; fi
done

log "Listo. Abre nueva terminal para PATH actualizado (rustup)."
