# Doki Doki Blue Skies en Nintendo Switch

Port de **Doki Doki Blue Skies** (mod de Doki Doki Literature Club) para Nintendo Switch,
con [rpynx](https://rpynx.nixentric.com/) 0.1.0 (Ren'Py 8.5.3). Incluye un atajo `.nro`
que abre el juego directo, sin pasar por la lista de juegos de rpynx.

Probado en una Switch con firmware 23.5.0. Funciona.

> Este proyecto está hecho con ayuda de inteligencia artificial. El port, el atajo y este README
> los hizo Buffy, el agente de [Freebuff](https://freebuff.com/), trabajando en la PC del autor.

## Descargar

La última versión está en [Releases](https://github.com/manzana19rl/doki-doki-blue-skies-switch/releases).

> Este repositorio **no incluye** archivos del juego. Los guiones e imágenes son del mod
> original y son de sus autores. Aquí solo están las herramientas, los arreglos y el atajo.

## Qué necesitas antes de empezar

- Una Switch con custom firmware (Atmosphere) y Homebrew Menu. Sin eso, este port no sirve.
- Una microSD de 8 GB o más y un lector de tarjetas.
- rpynx 0.1.0 instalado en la microSD.
- El juego Blue Skies ya convertido, en
  `switch/renpy-loader/games/doki-doki-blue-skies/`.

Ojo: este repositorio y el release **no** traen el juego. Solo traen el atajo. Si todavía no
tienes el juego convertido en tu microSD, el atajo no tiene qué abrir. En ese caso mira la
sección [Cómo se hizo el port](#cómo-se-hizo-el-port).

## Instalación paso a paso

### Paso 1: baja el archivo

1. Abre la página de [Releases](https://github.com/manzana19rl/doki-doki-blue-skies-switch/releases).
2. En la última versión, en "Assets", aprieta `BlueSkies-AccesoDirecto.zip`.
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

## Después de instalar

- **Actualizar el atajo**: baja el zip nuevo y reemplaza `switch/BlueSkies.nro`. Nada más.
- **Sacar el atajo**: borra `switch/BlueSkies.nro`. El juego sigue andando desde `renpy-loader`.
- **Abrir el juego sin el atajo**: abre `renpy-loader` con R, elige **Doki Doki Blue Skies**,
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

Para salir del mensaje de error, aprieta **+**.

Los datos de cada error quedan en la microSD, en
`switch/renpy-loader/logs/doki-doki-blue-skies/`. Adjunta ese archivo cuando abras un issue.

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
- **Buffy (Freebuff)**: el agente de IA que hizo el port, el atajo y la documentación.
