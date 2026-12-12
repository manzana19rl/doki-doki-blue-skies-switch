# v1.0.0: atajo para abrir el juego directo

Primera versión del proyecto.

## Qué incluye

- `switch/BlueSkies.nro`: abre Doki Doki Blue Skies directo, sin pasar por la lista de juegos de rpynx.
- `LEEME-ATAJO.txt`: los pasos, los controles y los errores comunes.

Los archivos del juego (imágenes, música y guiones) **no** están acá. Son de los autores del mod
y no se publican en este repositorio.

## Qué necesitás

- Una Switch con Atmosphere y Homebrew Menu.
- [rpynx](https://rpynx.nixentric.com/) 0.1.0 en la microSD, en `switch/renpy-loader/`.
- El juego ya convertido, en `switch/renpy-loader/games/doki-doki-blue-skies/`.

## Cómo se instala

1. Copia la carpeta `switch/` del zip a la raíz de la microSD. Si ya hay una, uní las dos.
2. En el menú HOME, mantené apretada la tecla **R** mientras abrís cualquier juego. No la sueltes
   hasta que salga el menú Homebrew.
3. En el menú Homebrew, elegí **BlueSkies**.

El juego arranca directo. La forma normal también sigue funcionando: abrí `renpy-loader` y elegí
el juego en la lista.

Es importante abrirlo con **R** apretada. Desde el Álbum el programa tiene poca memoria y el
juego no arranca.

## Probado

Switch con firmware 23.5.0. El juego funciona.

## Aviso

Este juego no salió para Switch. Se convirtió a la fuerza, así que puede tener fallos, textos mal
puestos o cierres. Si encontrás un problema, abrí un issue.
