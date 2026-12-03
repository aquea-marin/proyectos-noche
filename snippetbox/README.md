# snippetbox (Bash)

> **⚠️ BETA (2026-12-04 00:40 CET):** Proyecto experimental. Puede contener bugs. Úsalo bajo tu propio riesgo. Ver [../BETA_WARNING.md](../BETA_WARNING.md).

Guarda y busca snippets/comandos útiles desde terminal. Datos en `~/.snippetbox.tsv`.

Creado: **2026-12-04 00:40 CET**.

## Uso

```bash
./snippetbox.sh add update "sudo apt update && sudo apt upgrade -y"
./snippetbox.sh list
./snippetbox.sh search apt
./snippetbox.sh run update
./snippetbox.sh rm update
```

## Estilo
- Simple, sin dependencias pesadas.
- Archivo TSV plano, fácil de respaldar/editar.
