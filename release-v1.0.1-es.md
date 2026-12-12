# v1.0.1-es: versión en español

Ya está la versión en español de Doki Doki Blue Skies para Switch.

## Qué incluye

- `switch/BlueSkiesES.nro`: abre el juego en español directo, sin pasar por la lista de juegos
  de rpynx.
- `LEEME-ATAJO.txt`: los pasos, los controles y los errores comunes.

Los archivos del juego (imágenes, música y guiones) **no** están acá. Son del mod original y de
la traducción, y no se publican en este repositorio.

## Qué necesitás

- Una Switch con Atmosphere y Homebrew Menu.
- [rpynx](https://rpynx.nixentric.com/) 0.1.0 en la microSD, en `switch/renpy-loader/`.
- El juego en español ya convertido, en
  `switch/renpy-loader/games/doki-doki-blue-skies-es/`.

Este atajo no trae el juego. Si todavía no tienes la carpeta `doki-doki-blue-skies-es`,
el atajo no tiene qué abrir. Mira el README del repositorio para ver cómo se arma.

## Cómo se instala

1. Copia `switch/BlueSkiesES.nro` a la carpeta `switch/` de la microSD. No reemplaces las
   otras carpetas.
2. En el menú HOME, mantené apretada la tecla **R** mientras abrís cualquier juego. No la
   sueltes hasta que salga el menú Homebrew.
3. En el menú Homebrew, elegí **Blue Skies ES**.

Es importante abrirlo con **R** apretada. Desde el Álbum el programa tiene poca memoria y el
juego no arranca.

La forma normal también sigue funcionando: abrí `renpy-loader` y elegí
**Doki Doki Blue Skies (Español)**.

## Si ya tenés la versión en inglés

Las dos conviven. El español usa la carpeta `doki-doki-blue-skies-es`, así que no se pisa con
el inglés. Cada versión tiene sus propias partidas.

## Probado

Switch con firmware 23.5.0. El port en inglés funciona. El paquete en español pasó el lint de
Ren'Py 8.5.3 sin errores y el atajo está compilado, pero no lo pude probar en una consola.

## Aviso

Este juego no salió para Switch. Se convirtió a la fuerza, así que puede tener fallos, textos
mal puestos o cierres. Si encontrás un problema, abrí un issue.

## Créditos

- Mod original: Blue Dissonance Development.
- Traducción al español: Papu y el equipo de Blue Skies Español.
- Doki Doki Literature Club: Team Salvato.
- rpynx: Nixentric y colaboradores.
