# Contexto para Claude · Boletas Argentina

Mapa de los 24 distritos argentinos con información electoral, institucional y territorial.

En un proyecto de Claude Chat, consultá [AGENTS.md](AGENTS.md), [ARCHITECTURE.md](ARCHITECTURE.md) y [CHANGELOG.md](CHANGELOG.md) junto con los archivos de la tarea. Si faltan cambios recientes, comprobá qué rama y archivos se sincronizaron.

Separá el estado normativo de la fecha de aplicación. Citá la fuente y la fecha de corte de cada cambio, con especial atención a las reformas pendientes. Conservá la comparabilidad histórica.

Cuando propongas cambios desde el chat, distinguí el código sugerido de los cambios ya guardados en GitHub. Las tareas de [TODO.md](TODO.md) son propuestas.

## Control de publicación

Ejecutá `python3 tests/sitio.py` antes de integrar cambios. Verifica metadatos, dependencias locales, sintaxis JavaScript y los controles de datos disponibles. Si cambia la interfaz, renová `docs/vista.webp` desde la portada pública y revisá el teclado y el ancho móvil.
