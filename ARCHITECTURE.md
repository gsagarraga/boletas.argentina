# Arquitectura · Boletas Argentina

## Entrada y datos

index.html contiene las geometrías, las fichas provinciales y las series de indicadores. Los identificadores de distrito enlazan los registros con el mapa.

## Componentes y dependencias

tabla.html mantiene otra representación en ROWS. Los nombres de categoría del mapa se traducen a Partidaria, BUP y BUE en la tabla. La imagen social se encuentra en og-image.png.

## Verificación de extremo a extremo

Compará las 24 clasificaciones por distrito entre mapa y tabla. Revisá también el texto de las fichas y la selección de años en la línea de tiempo.


## Pruebas de la actualización

Los trazados principales y el marcador de CABA comparten el control de teclado. El panel mantiene el foco mientras está abierto. Probá la apertura y el cierre en los 24 distritos y volvé a comparar la tabla.

Desde la raíz, ejecutá `python tests/verificar.py` con Python 3. El control usa la biblioteca estándar y lee los archivos locales.

[Volver al proyecto](README.md)

## Atrás en celulares

Las páginas con paneles usan entradas temporales de historial. Los selectores de la lista layers se ordenan desde el fondo hasta la ventana superior. El código de cierre reutiliza los controles de la interfaz. Al agregar una ventana, verificá Atrás, cierre manual y regreso a la página anterior.

La portada y la tabla comparten electoral.css y fonts/rubik.woff2. Mantené la licencia de la fuente. Las cifras de la portada se calculan a partir de PROVINCES y la variable seleccionada.

## Control de publicación

Ejecutá `python3 tests/sitio.py` antes de integrar cambios. Verifica metadatos, dependencias locales, sintaxis JavaScript y los controles de datos disponibles. Si cambia la interfaz, renová `docs/vista.webp` desde la portada pública y revisá el teclado y el ancho móvil.
