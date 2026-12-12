# Doki Doki Blue Skies en Nintendo Switch

Port de **Doki Doki Blue Skies** (mod de Doki Doki Literature Club) para Nintendo Switch,
con [rpynx](https://rpynx.nixentric.com/) 0.1.0 (Ren'Py 8.5.3). Incluye un atajo `.nro`
que abre el juego directo, sin pasar por la lista de juegos de rpynx.

Hay **dos versiones**:

| Versión | Carpeta del juego en la microSD | Atajo |
| --- | --- | --- |
| Inglés | `doki-doki-blue-skies` | `BlueSkies.nro` |
| Español | `doki-doki-blue-skies-es` | `BlueSkiesES.nro` |

Las dos pueden estar en la misma microSD. Cada una tiene sus propias partidas.

Probado en una Switch con firmware 23.5.0. Funciona.

> Este proyecto está hecho con ayuda de inteligencia artificial. El port, el atajo y este README
> los hizo Buffy, el agente de [Freebuff](https://freebuff.com/), trabajando en la PC del autor.

## Descargar

Las versiones están en [Releases](https://github.com/manzana19rl/doki-doki-blue-skies-switch/releases).

| Release | Archivo | Para qué sirve |
| --- | --- | --- |
| v1.0.0 | `BlueSkies-AccesoDirecto.zip` | Atajo de la versión en inglés. |
| v1.0.1-es | `BlueSkies-ES-Atajo.zip` | Atajo de la versión en español. |

> Este repositorio **no incluye** archivos del juego. Los guiones e imágenes son del mod
> original, de la traducción y de sus autores. Aquí solo están las herramientas, los arreglos
> y los atajos.

## Qué necesitas antes de empezar

- Una Switch con custom firmware (Atmosphere) y Homebrew Menu. Sin eso, este port no sirve.
- Una microSD de 8 GB o más y un lector de tarjetas.
- rpynx 0.1.0 instalado en la microSD.
- El juego Blue Skies ya convertido, en
  `switch/renpy-loader/games/doki-doki-blue-skies/` (inglés) o en
  `switch/renpy-loader/games/doki-doki-blue-skies-es/` (español).

Ojo: este repositorio y los releases **no** traen el juego. Solo traen el atajo. Si todavía no
tienes el juego convertido en tu microSD, el atajo no tiene qué abrir. En ese caso mira la
sección [Cómo se hizo el port](#cómo-se-hizo-el-port).

## Instalación paso a paso (versión en inglés)

### Paso 1: baja el archivo

1. Abre la página de [Releases](https://github.com/manzana19rl/doki-doki-blue-skies-switch/releases).
2. En la versión v1.0.0, en "Assets", aprieta `BlueSkies-AccesoDirecto.zip`.
3. En la PC, aprieta el zip con el botón derecho y elige **Extraer todo**. No lo abras adentro
   del zip: hay que descomprimirlo.

Adentro queda una carpeta llamada `switch` y un archivo `LEEME-ATAJO.txt`.

### Paso 2: saca la microSD de la Switch

1. Apaga la Switch del todo. Mantén apretado el botón de encendido unos segundos y elige
   **Power Options** y después **Turn Off**. La suspensión no sirve.
2. Saca la microSD de la ranura de abajo.
3. Ponla en la PC con el lector de tarjetas.

### Paso 3: copia el archivo a la microSD

1. Abre la microSD en el explorador de Windows.
2. Busca la carpeta `switch`. Si ya existe, **entra en ella**. Si no existe, copia la carpeta
   `switch` del zip a la raíz de la microSD.
3. Copia `BlueSkies.nro` adentro de esa carpeta `switch`.

No reemplaces la carpeta `switch` entera. Adentro están rpynx y el juego. Solo agrega el
archivo nuevo.

Al final la microSD tiene que verse así:

```
microSD/
└── switch/
    ├── BlueSkies.nro          <- el atajo
    └── renpy-loader/
        ├── renpy-loader.nro   <- rpynx
        ├── runtimes/
        │   └── renpy-runtime.nro
        └── games/
            └── doki-doki-blue-skies/
                └── game/
```

### Paso 4: vuelve a poner la microSD

1. En Windows, aprieta el botón derecho en la microSD y elige **Expulsar**.
2. Saca la tarjeta del lector y ponla en la Switch.
3. Enciende la Switch.

### Paso 5: abre el juego

1. En el menú HOME, elige un juego cualquiera que tengas instalado.
2. **Mantén apretada la tecla R** y abre ese juego. No sueltes R hasta que salga el menú
   Homebrew (pantalla negra con una lista de programas).
3. En la lista, elige **BlueSkies** y aprieta **A**.
4. Espera. El juego arranca directo, sin pasar por la lista de rpynx.

La primera vez puede tardar. Si la pantalla queda negra, espera un minuto antes de cerrar.

### Paso 6: juega

| Tecla | Qué hace |
| --- | --- |
| **A** | Avanzar el texto y elegir |
| **B** | Volver atrás |
| **X** | Ocultar el texto |
| **Y** | Historial de diálogo |
| **L** y **R** | Retroceder y avanzar |
| **ZR** | Saltar texto |
| **+** | Menú para guardar y cargar |

Las partidas quedan en la microSD, en `switch/renpy-loader/saves/`.

## Versión en español

Ya está. Es el mismo juego, con los textos, los menús y los gráficos en español.

La traducción es del equipo **Blue Skies Español** (Papu y colaboradores). Este proyecto solo
la adapta a la Switch. La traducción corresponde a una versión anterior del mod, así que puede
faltar alguna frase.

Para instalarla sigue los mismos pasos de arriba, con estos cambios:

| Paso | Versión en inglés | Versión en español |
| --- | --- | --- |
| 1. Descargar | `BlueSkies-AccesoDirecto.zip` (v1.0.0) | `BlueSkies-ES-Atajo.zip` (v1.0.1-es) |
| 3. Copiar | `BlueSkies.nro` | `BlueSkiesES.nro` |
| 5. Elegir en Homebrew | **BlueSkies** | **Blue Skies ES** |

La carpeta del juego también cambia: va en `switch/renpy-loader/games/doki-doki-blue-skies-es/`.
Así no se pisa con la versión en inglés.

Sin el atajo, la versión en español también se abre desde rpynx: elige
**Doki Doki Blue Skies (Español)** y después **Launch**.

## Después de instalar

- **Actualizar el atajo**: baja el zip nuevo y reemplaza el `.nro` en `switch/`. Nada más.
- **Sacar el atajo**: borra el `.nro` de `switch/`. El juego sigue andando desde `renpy-loader`.
- **Abrir el juego sin el atajo**: abre `renpy-loader` con R, elige el juego,
  aprieta **A** y después **Launch**.

## Si algo falla

| Mensaje en pantalla | Qué pasa | Qué hacer |
| --- | --- | --- |
| `Cannot find switch/renpy-loader/runtimes/renpy-runtime.nro` | Falta rpynx en la microSD. | Copia la carpeta de rpynx de nuevo. |
| `Cannot find switch/renpy-loader/games/doki-doki-blue-skies/game` | Falta el juego. | Copia la carpeta del juego de nuevo. |
| `Start this from the Homebrew Menu, not from the Album` | Lo abriste desde el Álbum. | Cierra y repite el Paso 5. |
| `Full memory is needed` | La Switch dio poca memoria. | Cierra y repite el Paso 5 con R apretada. |
| `Cannot start the game (error 0x...)` | rpynx no pudo arrancar. | Revisa que `renpy-runtime.nro` sea el de rpynx 0.1.0. |
| El juego se cierra solo | Es un port forzado. | Vuelve a abrirlo. Si pasa siempre en la misma escena, abre un issue. |

El atajo en español muestra las mismas advertencias, con la carpeta
`doki-doki-blue-skies-es` en lugar de `doki-doki-blue-skies`.

Para salir del mensaje de error, aprieta **+**.

Los datos de cada error quedan en la microSD, en
`switch/renpy-loader/logs/doki-doki-blue-skies/` (inglés) o
`switch/renpy-loader/logs/doki-doki-blue-skies-es/` (español). Adjunta ese archivo cuando
abras un issue.

## Qué hay en el repositorio

| Carpeta / archivo | Qué es |
| --- | --- |
| `sd/` | Lo que se copia a la microSD para el inglés. `switch/BlueSkies.nro` es el atajo y `LEEME.txt` la guía. |
| `sd-es/` | Lo mismo para el español: `switch/BlueSkiesES.nro` y `LEEME.txt`. |
| `forwarder/` | Código y script de compilación del atajo `.nro`. Sirve para las dos versiones. |
| `bs/` | Copia de trabajo del juego ya convertida (guiones `.rpy` y recursos). No se publica. |
| `rp/` | Importador de rpynx (`rsl_import.py`) y `unrpyc` 2.0.4 para descompilar los `.rpyc`. |
| `rpa_extract.py` | Saca los archivos de un `.rpa` de Ren'Py (RPA-2.0 y RPA-3.0). |
| `rpa_scan.py` | Muestra qué hay dentro de un `.rpa`, sin extraerlo. |
| `make_zip.py` | Arma el zip completo desde `sd/` o `sd-es/`. |
| `make_shortcut_zip.py` | Arma el zip chico, solo con el atajo. |

## Cómo se hizo el port

La versión en inglés:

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

La versión en español (Ren'Py 8.2.1):

1. Se descompilaron los 48 `.rpyc` de la traducción con `unrpyc` 2.0.4.
2. Se revisó que el texto esté en español (32.762 frases).
3. Se exportó con el importador de rpynx. El importador no acepta `--recompile` en juegos
   de Python 3, así que después se borraron los `.rpyc` que ya tenían su `.rpy` y la carpeta
   `game/cache/`. Ren'Py vuelve a compilar al abrir el juego.

   ```
   python rp/imp/rsl_import.py bses --out sd-es --replace --id doki-doki-blue-skies-es
   ```

4. Se pasó el lint del SDK de Ren'Py 8.5.3 sin errores (42.758 bloques de diálogo).
5. Se armó el zip completo con `make_zip.py sd-es` y el atajo con `make_shortcut_zip.py`.

## Cómo se compila el atajo

Necesitas devkitPro con devkitA64, libnx y switch-tools.

```
DEVKITPRO=/opt/devkitpro bash forwarder/build.sh
```

Sale `forwarder/build/BlueSkies.nro`. Cópialo a `switch/` en la microSD.

Para la versión en español, el mismo script con otros datos:

```
DEVKITPRO=/opt/devkitpro bash forwarder/build.sh doki-doki-blue-skies-es "Blue Skies ES" BlueSkiesES.nro
```

El programa revisa que existan el runtime y el juego, avisa si se abrió desde el Álbum y
después llama a `envSetNextLoad()` con el mismo comando que usa el loader:

```
"<runtime>" --return "<loader>" --game "<carpeta del juego>"
```

## Problemas conocidos

- El juego no salió para Switch: se convirtió a la fuerza. Puede tener fallos, textos mal
  puestos o cierres.
- No tiene portada en la lista de rpynx; sale la letra "D".
- La traducción al español es de una versión anterior del mod. Puede faltar alguna frase.
- Los datos de un error quedan en `switch/renpy-loader/logs/`.

## Créditos

- **Doki Doki Blue Skies** (mod original): Blue Dissonance Development.
- **Traducción al español**: Papu y el equipo de Blue Skies Español.
- **Doki Doki Literature Club**: Team Salvato.
- **rpynx**: Nixentric y colaboradores.
- **unrpyc**: CensoredUsername y colaboradores.
- **Buffy (Freebuff)**: el agente de IA que hizo los ports, los atajos y la documentación.

Ninguna de esas personas ni equipos hizo este port de Switch ni lo revisó.
