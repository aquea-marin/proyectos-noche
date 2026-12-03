# ⚠️ AVISO BETA - RIESGOS

**Estado:** BETA (experimental)  
**Fecha/hora de empaquetado beta:** 2026-12-04 00:40 CET

Estos proyectos se publican con fines educativos/demostrativos. **Úsalos bajo tu propio riesgo.**

## Riesgos y advertencias

- **Bugs/errores:** pueden fallar, perder datos, o comportarse inesperadamente.
- **Seguridad:** `dev-setup/install-dev-apps.sh` ejecuta `sudo apt` y descarga instaladores remotos (Node/Rust). Revisa el código antes de ejecutarlo. No lo ejecutes en máquinas de producción sin auditoría.
- **Compatibilidad:** probados mínimamente en Linux/Pop!_OS. Curses/terminal/WSL/Windows pueden variar.
- **Datos:** `tasklite` y `snippetbox` escriben archivos en tu HOME (`~/.tasklite.json`, `~/.snippetbox.tsv`). Haz backup si te importa.
- **Sin garantía:** software provisto "tal cual", sin garantía de ningún tipo. Ver LICENSE/README si aplica.
- **No es asesoría profesional:** revisa comandos antes de ejecutarlos, especialmente los que usan `sudo`, `curl|sh`, o borran archivos.

## Recomendación

- Prueba en VM o usuario de pruebas.
- Lee cada script antes de ejecutarlo.
- Haz backup antes de usar instaladores o herramientas que modifiquen el sistema.
