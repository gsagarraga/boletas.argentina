# Boletas Argentina

[Abrir el proyecto](https://gsagarraga.github.io/boletas.argentina/) · [Más proyectos de Gonzalo Sagarraga](https://gsagarraga.github.io/)

Mapa de los 24 distritos argentinos con información electoral, institucional y territorial.

Elegí una provincia en el mapa y usá [la tabla](tabla.html) para contrastarla con las demás jurisdicciones.

## Vista local

Desde la raíz del repositorio, ejecutá `python -m http.server 8000 --bind 127.0.0.1` con Python 3 y abrí [la portada](http://127.0.0.1:8000/). En Windows también podés usar `py` en lugar de `python`. Algunos recursos externos pueden requerir conexión.

## Mantenimiento

- [Arquitectura y recorrido de los datos](ARCHITECTURE.md)
- [Guía de cambios y pruebas](AGENTS.md)
- [Contexto para Claude](CLAUDE.md)
- [Historial](CHANGELOG.md) y [tareas propuestas](TODO.md)


## Vista de escritorio

[![Vista de Boletas Argentina](docs/vista.webp)](https://gsagarraga.github.io/boletas.argentina/)

## Verificación local

Ejecutá `python3 tests/sitio.py` desde la raíz antes de publicar. Requiere Python 3 y Node.js.
