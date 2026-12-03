#!/usr/bin/env bash
# snippetbox - guarda y busca snippets/comandos desde terminal
# Creado: 2026-12-04 00:40 CET
set -euo pipefail
DB="${SNIPPETBOX_DB:-$HOME/.snippetbox.tsv}"
touch "$DB"

usage() {
  cat <<EOF
Uso: snippetbox <comando> [args]
  add <nombre> <comando...>   Agrega snippet
  list                        Lista snippets
  search <texto>              Busca por nombre/comando
  run <nombre>                Muestra y ejecuta snippet
  rm <nombre>                 Elimina snippet
EOF
}

cmd="${1:-}"; shift || true
case "$cmd" in
  add)
    name="${1:-}"; shift || true
    [[ -z "$name" || $# -lt 1 ]] && { usage; exit 1; }
    snippet="$*"
    # remove existing with same name
    tmp="$(mktemp)"; grep -v -P "^$(printf '%s' "$name" | sed 's/[][\\.^$*+?(){}|]/\\&/g')\t" "$DB" > "$tmp" || true
    mv "$tmp" "$DB"
    printf "%s\t%s\n" "$name" "$snippet" >> "$DB"
    echo "Guardado: $name"
    ;;
  list)
    if [[ ! -s "$DB" ]]; then echo "(vacío)"; exit 0; fi
    awk -F'\t' '{printf "%-20s %s\n", $1, $2}' "$DB"
    ;;
  search)
    q="${1:-}"; [[ -z "$q" ]] && { usage; exit 1; }
    grep -i -- "$q" "$DB" | awk -F'\t' '{printf "%-20s %s\n", $1, $2}' || echo "Sin resultados."
    ;;
  run)
    name="${1:-}"; [[ -z "$name" ]] && { usage; exit 1; }
    line="$(grep -P "^$(printf '%s' "$name" | sed 's/[][\\.^$*+?(){}|]/\\&/g')\t" "$DB" | head -n1 || true)"
    [[ -z "$line" ]] && { echo "No encontrado: $name"; exit 1; }
    cmdline="${line#*$'\t'}"
    echo "> $cmdline"
    read -r -p "Ejecutar? [y/N] " ans
    [[ "$ans" =~ ^[Yy]$ ]] && bash -lc "$cmdline"
    ;;
  rm)
    name="${1:-}"; [[ -z "$name" ]] && { usage; exit 1; }
    tmp="$(mktemp)"; grep -v -P "^$(printf '%s' "$name" | sed 's/[][\\.^$*+?(){}|]/\\&/g')\t" "$DB" > "$tmp" || true
    mv "$tmp" "$DB"; echo "Eliminado: $name"
    ;;
  ""|-h|--help|help) usage ;;
  *) usage; exit 1 ;;
esac
