# marksite (Python)

> **⚠️ BETA (2026-12-04 00:40 CET):** Proyecto experimental. Puede contener bugs. Úsalo bajo tu propio riesgo. Ver [../BETA_WARNING.md](../BETA_WARNING.md).

Generador estático simple: convierte archivos Markdown a HTML.

Creado: **2026-12-04 00:40 CET**.

## Uso

```bash
python3 marksite.py ejemplo.md -o site
# o una carpeta con .md
python3 marksite.py docs/ -o site
```

Si `markdown` está instalado (`pip install markdown`) usa renderizado mejor; si no, usa un parser básico integrado.

## Ejemplo rápido

```bash
mkdir demo && echo "# Hola\n\nEsto es **marksite**." > demo/index.md
python3 marksite.py demo -o demo-site
```
