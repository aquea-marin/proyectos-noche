# Dev Setup - Instalador de apps para programar

> **⚠️ BETA (2026-12-04 00:40 CET):** Proyecto experimental. Puede contener bugs. Úsalo bajo tu propio riesgo. Ver [../BETA_WARNING.md](../BETA_WARNING.md).

Script para instalar herramientas que cubren la mayoría de lenguajes populares en Pop!_OS/Ubuntu/Debian.

Creado: **2026-12-04 00:40 CET**.

## Incluye

- Base: build-essential, git, curl, wget, pkg-config
- Python: python3, pip, venv
- C/C++: gcc, g++, make, cmake, gdb, clang
- Node.js/JS: Node LTS + npm
- Java: default-jdk
- Go: golang-go
- Rust: rustup
- Ruby: ruby-full
- PHP: php-cli
- Lua: lua5.4
- DB/util: sqlite3, jq, ripgrep, fd, fzf, tmux, neovim
- Opcional: Docker

## Uso

```bash
chmod +x install-dev-apps.sh
./install-dev-apps.sh --dry-run   # ver acciones
./install-dev-apps.sh             # instalar (pide sudo)
```

> Revisa el script antes de ejecutarlo. Usa `sudo` y descarga instaladores remotos para Node/Rust.
