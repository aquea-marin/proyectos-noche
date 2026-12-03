# tasklite (Python CLI)

> **⚠️ BETA (2026-12-04 00:40 CET):** Proyecto experimental. Puede contener bugs. Úsalo bajo tu propio riesgo. Ver [../BETA_WARNING.md](../BETA_WARNING.md).

Gestor de tareas minimalista en terminal. Guarda en `~/.tasklite.json` (o `TASKLITE_DB`).

Creado: **2026-12-04 00:40 CET**.

## Uso

```bash
python3 tasklite.py add "Estudiar Python" --tag estudio
python3 tasklite.py list
python3 tasklite.py list --all
python3 tasklite.py done 1
python3 tasklite.py clear
python3 tasklite.py rm 2
```

## Por qué es simple
- Sin base de datos externa; solo JSON.
- Un archivo, depende de la librería estándar.
- Ideal para aprender `argparse`, JSON y archivos.
