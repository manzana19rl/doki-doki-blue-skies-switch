# Doki Doki Blue Skies en Nintendo Switch

Port de **Doki Doki Blue Skies** (mod de Doki Doki Literature Club) para Nintendo Switch,
con [rpynx](https://rpynx.nixentric.com/) 0.1.0 (Ren'Py 8.5.3). Incluye un atajo `.nro`
que abre el juego directo, sin pasar por la lista de juegos de rpynx.

Probado en una Switch con firmware 23.5.0. Funciona.

## Descargar

La última versión está en [Releases](https://github.com/manzana19rl/doki-doki-blue-skies-switch/releases).

> Este repositorio **no incluye** archivos del juego. Los guiones e imágenes son del mod
> original y son de sus autores. Aquí solo están las herramientas, los arreglos y el atajo.

## Cómo se usa en la Switch

1. Copia la carpeta `switch/` del zip a la **raíz** de la microSD (une las carpetas si ya hay una).
2. En el menú HOME, mantén apretada la tecla **R** mientras abres cualquier juego, y no la sueltes hasta que salga el menú Homebrew.
3. Abre `renpy-loader`, elige **Doki Doki Blue Skies** y aprieta **A**. Después elige **Launch**.
4.

Para abrir el juego directo, elige `BlueSkies` en el menú Homebrew. Ese `.nro` hace el mismo
arranque que el loader, con las rutas ya puestas.

Es importante abrirlo con **R** apretada. Desde el Álbum (applet mode) el programa tiene
poca memoria y el juego no arranca.

Los controles y los errores comunes están en [`sd/LEEME.txt`](sd/LEEME.txt).

## Qué hay en el repositorio

| Carpeta / archivo | Qué es |
| --- | --- |
| `sd/` | Lo que se copia a la microSD. `switch/BlueSkies.nro` es el atajo y `LEEME.txt` la guía. |
| `forwarder/` | Código y script de compilación del atajo `.nro`. |
| `bs/` | Copia de trabajo del juego ya convertida (guiones `.rpy` y recursos). No se publica. |
| `rp/` | Importador de rpynx (`rsl_import.py`) y `unrpyc` 2.0.4 para descompilar los `.rpyc`. |
| `rpa_extract.py` | Saca los archivos de un `.rpa` de Ren'Py (RPA-2.0 y RPA-3.0). |
| `rpa_scan.py` | Muestra qué hay dentro de un `.rpa`, sin extraerlo. |
| `make_zip.py` | Arma el zip completo desde `sd/`. |
| `make_shortcut_zip.py` | Arma el zip chico, solo con el atajo. |

## Cómo se hizo el port

1. Se extrajo `scripts.rpa` con `rpa_extract.py`.
2. Se descompilaron los 48 guiones `.rpyc` con `unrpyc` 2.0.4.
3. Se corrigieron dos cosas para Python 3: `splash.rpy` (init -100) y
   `script-poem_game_edited.rpy` (ahora usa `renpy.open_file`).
4. Se declaró la versión del motor en `bs/renpy/vc_version.py` como `6.99.12.4`.
5. Se pasó el lint del SDK de Ren'Py 8.5.3 sin errores.
6. Se exportó con el importador de rpynx:

   ```
   python rp/imp/rsl_import.py bs --recompile --out sd --replace
   ```

## Cómo se compila el atajo

Necesitas devkitPro con devkitA64, libnx y switch-tools.

```
DEVKITPRO=/opt/devkitpro bash forwarder/build.sh
```

Sale `forwarder/build/BlueSkies.nro`. Cópialo a `switch/` en la microSD.

El programa revisa que existan el runtime y el juego, avisa si se abrió desde el Álbum y
después llama a `envSetNextLoad()` con el mismo comando que usa el loader:

```
"<runtime>" --return "<loader>" --game "<carpeta del juego>"
```

## Problemas conocidos

- El juego no salió para Switch: se convirtió a la fuerza. Puede tener fallos, textos mal
  puestos o cierres.
- No tiene portada en la lista de rpynx; sale la letra "D".
- Los datos de un error quedan en `switch/renpy-loader/logs/doki-doki-blue-skies/`.

## En el futuro

- **Versión en español del juego**: todavía no está. El juego está en inglés. La traducción la
  voy a hacer más adelante.

## Créditos

- **Doki Doki Blue Skies**: equipo del mod original.
- **Doki Doki Literature Club**: Team Salvato.
- **rpynx**: Nixentric y colaboradores.
- **unrpyc**: CensoredUsername y colaboradores.
