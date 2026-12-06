# Zaynr Client (Fabric 26.3)

!!! warning "Información de la comunidad, no forma parte de los plugins"
    Esta sección es para los miembros del servidor de la comunidad. Nada de lo que aparece aquí forma parte de Zelly's Nexus, Zelly's Guard ni BlockProt Reloaded, y ninguno lo necesita.

**Zaynr Client** es un mod de cliente Fabric opcional para jugadores de Java Edition. Se conecta con Zelly's Nexus y Zelly's Guard mediante el canal de plugins `zelly:clientmod` `ui/v1` para mejorar sus menús (una pantalla de acceso en `K` y `M`, un hub de control, animaciones y una pantalla de título personalizada). Los plugins y el servidor siguen siendo totalmente jugables sin él, mediante diálogos nativos de Paper, formularios de Floodgate y los comandos `/zn`, `/zg` y `/bp`.

!!! info "Opcional y solo de cliente"
    El mod no añade cambios de jugabilidad y nunca es obligatorio. Quien no lo instala conserva los menús vanilla y los diálogos del servidor. Los jugadores de Bedrock no pueden ejecutar mods de Fabric y usan formularios de Floodgate.

## Propósito y filosofía

Los menús del servidor están completos sin el mod; Zaynr Client solo hace que se sientan propios del juego.

- **Todo en un sitio.** El hub de la tecla `K` abre en una pantalla cada menú de los plugins que puedes usar.
- **El mismo orden en todas partes.** El mod dibuja los mismos diálogos que el servidor, en el mismo orden, así no hay que aprender nada dos veces.
- **Opcional y del lado del cliente.** Sin cambios de juego; sin él no falta nada.
- **Hecho para el Fabric actual.** Minecraft 26.3, inglés y español incluidos.

## Requisitos de instalación

Los valores provienen de `fabric.mod.json` y `gradle.properties` del mod:

| Requisito | Valor |
|---|---|
| Minecraft Java Edition | `~26.3` |
| Fabric Loader | `>=0.19.5` |
| Fabric API | `0.163.0+26.3` |
| Java | `>=25` |
| Artefacto | `zaynr-client-0.1.0-alpha.jar` (se genera con `.\gradlew.bat build` en `build/libs/`) |

1. Instala **Fabric Loader** para **Minecraft 26.3** y copia **Fabric API** en tu carpeta `mods/`.
2. Copia `zaynr-client-0.1.0-alpha.jar` en `%APPDATA%\.minecraft\mods\` en Windows (o `~/.minecraft/mods/` en Linux).
3. Inicia Minecraft 26.3 con Java 25 o superior. Los ajustes del cliente se guardan en `.minecraft/config/zaynr.json` y las ediciones hechas en disco se detectan automáticamente.

## Ajustes de cliente recomendados

Pon la **Escala de la interfaz** (GUI Scale) en **3** (Opciones > Ajustes de vídeo > Escala de la interfaz). Sirve para el cliente de Minecraft sin mod y para el cliente con el mod, y las capturas de los menús del servidor se hacen con ese valor.

## Idioma

El mod sigue el idioma del juego. Los clientes en español (`es_*`) y en inglés (`en_*`) reciben sus propios textos, y cualquier otro idioma o idioma desconocido usa el español (`es_es`) solo para las claves del propio mod, sin tocar las traducciones de vanilla ni de otros mods. Los archivos de idioma en inglés y en español tienen las mismas claves.

## Créditos

Una pantalla de Créditos se muestra una sola vez en el primer arranque (la marca `menu.creditsShown` en `zaynr.json`) y sigue disponible en cualquier momento desde:

- la pestaña **Créditos** del hub `K`, y
- el botón **Créditos** del menú de pausa dentro del juego.

Nombra a Gianfranco Casado (Gian), por los botones Jugar, Opciones y Salir de la pantalla de título y las ideas de funciones del servidor, y a Milo Pavone Pingaro (Zizlar), por el pack de recursos y el arte de la pantalla principal. Ambos trabajos están bajo CC BY 4.0.

## Pantalla de acceso en K y M

Cuando el módulo Auth del servidor está activo y el jugador no ha iniciado sesión, pulsar `K` o `M` abre únicamente la pantalla de inicio de sesión y registro (`ZaynrAuthScreen`). Los campos de contraseña se enmascaran con `*` y nunca se registran ni se repiten. La pantalla se reconstruye en vivo cuando el servidor envía un nuevo `auth_status`, y cuando `authenticated` pasa a `true` las teclas vuelven a abrir el hub y a cambiar el modo de menú.

## Hub de control (tecla K)

La tecla `K` abre el hub (`ZaynrInGameMenuScreen`) con cinco pestañas, más los atajos `ZN Admin` y `ZG Admin` en la cabecera cuando el servidor lo permite:

| Pestaña | Contenido |
|---|---|
| Viajes | Spawn del servidor, homes personales con creación, reubicación, renombrado y borrado en línea (`/zn homes`), warps públicos (`/zn warps`) y teletransporte aleatorio |
| Clanes | Resumen del clan, creación de clan y entrada de chat de clan, teletransporte al hogar del clan, miembros y estadísticas (`/zn clans`). El botón de abandonar pide un segundo clic ("Confirm leave?") antes de ejecutar `/zn clans leave` |
| Protección | Parcelas (`/zg claim`), tumbas (`/zg graves`), estado de PvP (`/zg pvp`), regiones (`/zg region`), piedras de protección (`/zg stone`) y el atajo de BlockProt (`/zg blockprot`, que requiere `use_menus: true` en BlockProt Reloaded) |
| Ajustes Mod | Preferencias visuales y de animación del cliente |
| Créditos | La pantalla de créditos |

La tecla `M` alterna entre el menú personalizado y el menú vanilla. El hub es un atajo: cada función que dispara también existe como comando del servidor.

La barra inferior del hub es una consola para las respuestas del servidor. Una respuesta larga se divide en hasta **Líneas de la consola** líneas (Ajustes > Velocidad, 3 por defecto) y se abre sobre los botones unos segundos, o mientras el cursor está sobre la barra, para que se vea el texto completo. Haz clic en la barra para copiar el texto entero.

## Pantallas personalizadas del cliente

- **`DialogThemeRenderer`:** tema oscuro aplicado a los diálogos enviados por el servidor.
- **Marco de ventana:** el hub, los ajustes, el acceso, los créditos, la bienvenida, los diálogos y los menús del servidor comparten una misma ventana con barra de título y bisel en los cuatro lados. Las pestañas del hub miden lo que su etiqueta y los menús con páginas tienen botones **◄ Anterior** y **Siguiente ►**.
- **`ZaynrMenuScreen`:** dibuja los menús enviados por el servidor mediante `ui/v1` como un diálogo oscuro: título, ruta de navegación y texto, después botones con etiqueta y el icono de la acción junto a ella (una columna hasta cuatro botones, dos columnas a partir de ahí), listas desplegables y campos de texto. Las listas largas se desplazan con la rueda del ratón; el diálogo crece hasta el ancho de la pantalla, o usa una columna, para que cada etiqueta se vea entera (una etiqueta más ancha que la pantalla se ve completa en la ayuda emergente). El clic derecho en un botón envía una acción de clic derecho. Los colores salen de una paleta pastel compartida (`HkTheme`) y los clics siguen `menu.uiSounds`. Los botones aparecen con un fundido al abrir la pantalla y se iluminan al pasar el cursor. Las etiquetas y pistas de los campos usan claves de traducción.
    - **Fila inferior:** `Anterior | Volver o Cerrar | Siguiente` en todos los menús. Volver (o Cerrar cuando la pantalla no se abrió desde otra) es la única salida; Anterior y Siguiente se ven grises cuando no hay otra página. No hay botón de Inicio.
    - **Cambio de menú:** un botón pequeño en la esquina de la barra de título cambia al menú clásico (y `M` o `/zc menu` lo devuelven). Ya no comparte la fila inferior, así que ninguna etiqueta se sale del diálogo.
    - **Formularios:** cuando el servidor envía una lista `fields`, la pantalla muestra cada campo con el mismo estilo (cuadro de texto, botón sí/no, deslizador con pasos, lista desplegable) y un botón de confirmar. Intro en un cuadro de texto confirma. Los servidores sin esta lista envían pantallas de un solo campo, que se dibujan como antes.

## Protocolo cliente-servidor (`ui/v1`)

El mod habla con el servidor por el canal de plugins `zelly:clientmod`, protocolo `ui/v1`:

| Mensaje | Sentido | Propósito |
|---|---|---|
| `hello` | cliente a servidor | Saludo con el protocolo, la versión del mod y los ids de funciones soportadas (`ui_menus`, `hub`, `auth_gate`, `animations`, `custom_title`) |
| `welcome` | servidor a cliente | Confirma el protocolo, el perfil activo (`consumer`) y las funciones habilitadas |
| `profile_update` | servidor a cliente | Envía un cambio de perfil o de funciones sin reconectar, por ejemplo con `/zn reload` |
| `auth_status`, `auth_submit` | ambos | Estado de inicio de sesión y registro, y las credenciales enviadas desde la pantalla de acceso |
| `request_hub`, `hub_data` | ambos | Datos para el hub `K` |
| `menu_mode` | cliente a servidor | Informa de si el jugador usa el menú `custom` o `vanilla` |
| `open`, `update`, `action`, `close` | ambos | Dibujar, refrescar, interactuar con y cerrar un menú controlado por el servidor |
| `feedback`, `error` | servidor a cliente | Avisos de estado y de error |
| `submit_form` (dentro de `action`) | cliente a servidor | Valores de un formulario: una entrada por cada `key` de la lista `fields` (`text`: el texto escrito; `toggle`: `true` o `false`; `slider`: el número ajustado al paso; `dropdown`: el id de la opción) |

El cliente habilita solo las funciones presentes en ambas listas e ignora los ids desconocidos. Los permisos del servidor nunca se deducen de mensajes del cliente. En servidores vanilla, o sin el canal, el mod funciona por su cuenta bajo el perfil `consumer`, y el estado de la sesión se restablece al entrar y al desconectar para que nunca persista una pantalla de acceso o un perfil obsoletos.

## Animaciones

- **`ChatAnimManager`:** el chat sube hasta su sitio cuando llega un mensaje.
- **`HotbarAnimManager`:** el marco de selección de la barra se desliza entre casillas y da un pequeño rebote.
- **`ScreenAnimManager`:** entrada y salida suavizadas de las pantallas.
- **`ScrollAnimManager`:** desplazamiento con rueda e inercia. Mueve cada zona de desplazamiento de vanilla fotograma a fotograma, así que la rueda del ratón desplaza los diálogos del servidor y no solo su barra; desactívalo en Ajustes > Transiciones > Desplazamiento suave para volver al paso de vanilla.
- Cambio de mano suave (con velocidad ajustable), un brillo pulsante en la casilla del contenedor bajo el cursor, diálogos oscuros, además de un interruptor general para reducir movimiento y compatibilidad con otros mods de animación.

## Comandos de cliente

Todo está también en los ajustes gráficos, pero `/zc` y `/zaynr` ofrecen las mismas opciones como comandos de cliente:

| Comando | Descripción |
|---|---|
| `/zc help`, `/zc list` | Muestran los comandos, o los ajustes actuales y las banderas de animación |
| `/zc gui` | Abre la pantalla de configuración |
| `/zc welcome` | Muestra la pantalla de bienvenida |
| `/zc reload` | Recarga `zaynr.json` desde el disco |
| `/zc reset` | Restablece los ajustes visuales y de animación a sus valores por defecto |
| `/zc menu <custom\|vanilla>` | Elige el menú personalizado o el vanilla |
| `/zc disclaimer <true\|false>` | Muestra u oculta el aviso de versión alfa arriba de la pantalla de título |
| `/zc motion <true\|false>` | Activa o desactiva el movimiento reducido |
| `/zc anim <feature> [true\|false]` | Alterna `swapping`, `glow`, `dialogs`, `screen`, `hotbar`, `chat`, `scroll` |
| `/zc speed <feature> <value>` | Ajusta el tiempo de `screen`, `hotbar`, `chat`, `scroll` o `swapping` |

## Panel de ajustes (K, Ajustes Mod)

El hub, Ajustes Mod, el acceso y los diálogos temáticos del servidor comparten aspecto: un panel de piedra (la textura `stone` del juego, así que un paquete de recursos lo cambia) con bordes en relieve. En Ajustes Mod, las pestañas, tarjetas y botones son losas en relieve, y cada indicador es verde si está activado y gris si no.

| Pestaña | Opción | Valores |
|---|---|---|
| General | Estilo de menú | Personalizado o vanilla |
| General | Menú personalizado | activado o desactivado |
| General | Pantalla de inicio (imagen y título) | activado o desactivado |
| General | Aviso alfa | activado o desactivado |
| General | Reducir movimiento | activado o desactivado |
| General | Respetar otros mods | activado o desactivado |
| General | Servidor directo | dirección escrita en el campo (vacía por defecto) |
| General | Prefijo del chat | texto escrito en el campo (por defecto `[ZN]`); la etiqueta de color antes de cada línea de chat que escribe el mod |
| General | Color del prefijo | violeta, verde, aguamarina, dorado, rojo o blanco |
| Animaciones | Interruptor maestro | activado o desactivado |
| Animaciones | Intercambio de mano suave | activado o desactivado |
| Animaciones | Brillo de ranuras | activado o desactivado |
| Animaciones | Diálogos oscuros | activado o desactivado |
| Animaciones | Etiquetas legibles (fondo claro tras los títulos de contenedor cuando el paquete de recursos activo no declara posiciones) | activado o desactivado |
| Animaciones | Contenedores (abre la pantalla descrita en [Pantallas de contenedor](#pantallas-de-contenedor)) | botón |
| Transiciones | Animación de pantalla | activado o desactivado |
| Transiciones | Barra rápida fluida | activado o desactivado |
| Transiciones | Chat animado | activado o desactivado |
| Transiciones | Desplazamiento suave | activado o desactivado |
| Velocidad | Duración de pantalla (ms) | 120, 220, 320, 450 |
| Velocidad | Desvanecido del chat (ms) | 90, 180, 300, 450 |
| Velocidad | Líneas de la consola | 1, 2, 3, 5, 8 |
| Jugar | Servidor directo | activado o desactivado (necesita una dirección en General) |
| Jugar | Lista de servidores | activado o desactivado |
| Jugar | Un jugador | activado o desactivado |
| Jugar y menús | Ancho del menú (px) | 380, 420, 460 (por defecto), 520, 580 |
| Jugar y menús | Alto del menú (px) | 240, 280, 320 (por defecto), 380, 440 |

La pantalla de título tiene un botón **Ajustes del cliente** que abre estos ajustes antes de entrar a nada. **Jugar** abre un menú pequeño con las entradas activadas en la pestaña Jugar; con una sola entrada activa, Jugar entra directo, y sin ninguna abre los ajustes. La pestaña se llama **Jugar y menús**: **Ancho del menú** y **Alto del menú** fijan, en píxeles, la tarjeta en la que se dibuja cada menú del servidor (`menu.menuWidth` 460 y `menu.menuHeight` 320 en `zaynr.json`; los valores fuera de 320 a 640 y de 200 a 480 se llevan a ese rango, y una pantalla pequeña sigue limitando la tarjeta). Cada tarjeta se explica en una ayuda emergente.

La pestaña de Velocidad incluye además el desplazamiento de pantalla y las velocidades de la barra rápida, del desplazamiento y del intercambio de mano. Al pulsar una tarjeta de velocidad se pasa al siguiente valor predefinido y, al llegar al final, se vuelve al primero. Restablecer pide confirmación y el botón inferior es "Listo" (cada ajuste ya se guarda al instante). En `/zc speed`, `screen` y `chat` son milisegundos; `hotbar`, `scroll` y `swapping` son velocidades (más alto es más rápido). `/zc reload` indica la ruta cuando `zaynr.json` no se puede leer y conserva una copia `zaynr.json.bak` en lugar de sobrescribirlo. Claves nuevas en `zaynr.json`: `menu.menuWidth` y `menu.menuHeight` (tamaño de los menús), `menu.chatPrefix`, `menu.chatPrefixColor` y `menu.consoleMaxLines` (los tres ajustes de arriba), `menu.uiSounds` (sonidos de clic), `animations.hotbarPulseMs` (250) y `animations.hotbarResetMs` (600). Los argumentos de los comandos están en inglés (`mode`, `enabled`, `reduce`); `/zc welcome` aparece en `/zc help`.

## Pantallas de contenedor

El paquete de recursos del mod dibuja una placa de título y una pestaña de inventario en cada contenedor. El mod coloca las etiquetas dentro. Un texto más largo que su placa conserva su tamaño sobre una placa propia en relieve: el título encima del panel y la etiqueta Inventario en su sitio. Abre **Configuración > Animaciones > Contenedores**:

| Opción | Qué hace | Por defecto |
|---|---|---|
| Diseño del paquete | Dibuja los títulos y la etiqueta Inventario donde deja sitio el paquete activo. Desactivado: posiciones vanilla | Activado |
| Etiqueta Inventario | Muestra u oculta la palabra Inventario en todos los contenedores | Visible |
| Botón de recetas | Horno, ahumador y alto horno: saca el botón verde del libro de recetas fuera del panel, a su izquierda. Con el libro abierto pasa al borde derecho | Movido |
| Pantalla | Elige el contenedor cuyas posiciones cambian las cuatro filas siguientes | Cofre |
| Título X, Título Y, Inventario X, Inventario Y | Píxeles extra para ese contenedor; positivo es derecha o abajo | 0 px |
| Botón X, Botón Y | Píxeles desde la posición vanilla del botón | -42, 0 px |

### El paquete de recursos sin el mod

El paquete no se publica; solo mejora los menús de Java. Tiene su propio logo y la descripción "Cleaner, easier-to-read Java Edition menus", y carga en Minecraft 26.1 a 26.3 sin el aviso de incompatible.

El paquete también funciona solo: sus archivos de idioma desplazan cada título a su placa, le dan un color legible y suben el título de la mesa de herrería, con un texto más corto donde un título en español o inglés no cabe. Solo el mod puede hacer lo siguiente, porque un paquete de recursos no puede: llevar la etiqueta Inventario del aldeano a su pestaña, mover el botón del libro de recetas y dar a un título largo su propia placa.

## Límites conocidos

- Las pruebas automáticas cubren las transiciones de estado, el enrutado de teclas, la paridad de traducciones, el respaldo en español, la persistencia de los créditos de primera ejecución, los límites de maquetación y el manejo de paquetes, y una prueba local del cliente captura pantallas. El renderizado en vivo en multijugador no está verificado por pruebas automáticas.
- Solo Java Edition. Los jugadores de Bedrock se conectan mediante Geyser y Floodgate y usan los formularios del servidor.
