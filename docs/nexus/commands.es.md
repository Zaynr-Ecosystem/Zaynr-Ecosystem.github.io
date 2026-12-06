# Comandos

Se accede a todas las funciones de Zelly's Nexus mediante `/zn <module> <action>`, sin alias de comandos ni subcomandos. Ejecutar `/zn`, `/zn user` o `/zn menu` abre el hub del jugador, `/zn admin` abre el hub de administración (nivel t1 o superior) y `/zn recommended` aplica la configuración recomendada. Se admiten accesos directos `/zn <action>` para las acciones de conveniencia registradas del toolkit (por ejemplo `/zn spawn`, `/zn back`, `/zn fly`, `/zn heal`, `/zn rtp`, `/zn god`, `/zn speed`); el resto de acciones del toolkit se ejecutan mediante `/zn toolkit <action>`.

Todas las pantallas utilizan diálogos modernos de Paper en Java (o la interfaz de un mod de cliente compatible) y formularios de Floodgate para jugadores de Bedrock. `/zn help` lista los comandos que el remitente puede usar, primero los de jugador y los de administración solo para el personal.

Con `use-menus` activo (por defecto), `/zn` a secas abre el menú y, como en BlockProt Reloaded, el autocompletado y la ayuda solo muestran a un jugador `user` (más `admin` al personal); los demás comandos `/zn` escritos se bloquean con un aviso (los botones de los menús y los usuarios del mod de cliente no se ven afectados, y los enlaces de `/zn guide` y `/zn about` siguen funcionando). Los verbos sueltos como `pay` o `balance` también viven bajo su módulo (`/zn economy pay`). Con `use-menus` desactivado, el autocompletado y la ayuda muestran todos los comandos excepto `user` y `admin`, que se bloquean. `/zn <módulo>` sin argumentos abre el menú de ese módulo, y `/zn <módulo> help` muestra qué es, su uso y un ejemplo.

| Módulo | Ruta |
|---|---|
| Core / Config | `/zn config` |
| Core / Admin | `/zn admin` |
| Auth | `/zn auth` |
| Antibot | `/zn antibot` |
| Ban (enrutado por Toolkit) | `/zn ban` |
| Toolkit (teletransporte, jugador, servidor, moderación, kits, ítems) | `/zn toolkit` |
| Chat | `/zn chat` |
| Inventory | `/zn inventory` |
| Clans | `/zn clans` |
| ItemEdit | `/zn itemedit` |
| Join | `/zn join` |
| Tab | `/zn tab` |
| Integrations | `/zn integrations` |
| Updater | `/zn updater` |
| Datos | `/zn data` |
| Mis datos | `/zn mydata` |
| Debug | `/zn debug` |
| ServerControl | `/zn servercontrol` |
| MOTD | `/zn motd` |
| Jail | `/zn jail` |
| Homes | `/zn homes` |
| Warps | `/zn warps` |

Un módulo carga solo cuando `enabled: true` en su propio `modules/<group>/<module>/config.yml` (una instalación nueva activa todos los módulos; `/zn recommended modules` activa `auth`, `antibot`, `ban`, `inventory`, `clans`, `itemedit`, `toolkit`, `homes`, `warps` e `integrations`; ver [Configuración](configuration.md)). Un módulo desactivado sigue registrando sus comandos y responde con un mensaje que lo nombra y muestra las dos salidas (editar su carpeta o activarlo en `/zn config`). Todos los comandos viven estrictamente bajo `/zn <module> <action>`.

Los paréntesis angulares marcan un argumento obligatorio y los corchetes marcan uno opcional.

## Permisos

Cada tabla lista el nodo y su valor por defecto. "Todos" significa que el nodo se concede a todos los jugadores por defecto y "Operadores" significa que se concede solo a los operadores.

Las acciones de Teletransporte, Jugador, Servidor, Moderación, Kits e Ítems usan el nodo `zn.<domain>.<action>`, donde el dominio es `teleport`, `player`, `server`, `moderation`, `kit` o `items`. Para estas acciones también se aceptan los siguientes nodos:

- `zn.admin` y `zn.toolkit.admin` conceden todas las acciones de estos dominios.
- `zn.toolkit.<action>` concede una sola acción, por ejemplo `zn.toolkit.heal`.
- `zn.toolkit.mod` se acepta para `socialspy` y para las acciones de moderación `kick`, `kickall`, `mute`, `unmute` y `whois`.
- `zn.moderation.mute` también se acepta para `unmute`.
- `zn.teleport.home` también se acepta para `sethome`, `delhome`, `homes` y `renamehome`; `zn.teleport.tpa` para `tpahere`, `tpaccept`, `tpdeny`, `tpacancel` y `tptoggle`; y `zn.teleport.rtp` o `zn.toolkit.rtp` para `rtp`.

Nodos alias: `zellysnexus.itemedit` concede `zn.itemedit.admin`, y `zn.antibot` concede `zn.antibot.admin`.

`zn.admin` se declara por defecto para operadores (`OP`, padre de `zn.admin.t1`) y lo comprueban `/zn admin`, `/zn config`, `/zn reload` y las acciones administrativas de Clans. Un jugador sin él que ejecuta `/zn admin`, `/zn config` o `/zn reload` lee en el chat qué comando necesita qué permiso, por ejemplo `/zn admin necesita el permiso zn.admin. Pídeselo a un administrador del servidor.`

### Niveles de administración

Con `admin_tiers.enabled: false` (por defecto) `zn.admin` concede todas las capacidades
de administración. Con `true`, la cadena es `zn.admin.t1` (moderación diaria),
`zn.admin.t2` (acciones sobre otros jugadores y sus objetos), `zn.admin.t3` (ajustes del
mundo y del servidor) y `zn.admin.owner` (recarga, parada y reinicio, recommended,
permisos e integraciones). Cada nivel también satisface a los inferiores.
`zn.admin.custom` es opcional para nodos de acción concretos. Cada clic vuelve a
comprobar su nodo en el diálogo de Paper y en el formulario de Bedrock; el hub de
administración solo lista lo que permite el nivel del espectador.

## Consola

La columna Consola indica si la consola puede ejecutar el comando. "Sí (objetivo obligatorio)" significa que la consola debe indicar un jugador objetivo. Los comandos marcados con "No" deben ser ejecutados por un jugador.

## Bloqueo previo al inicio de sesión

Cuando el módulo Auth está habilitado, un jugador que no ha iniciado sesión queda bloqueado. Se bloquean el movimiento, romper y colocar bloques, la interacción, soltar y recoger ítems, el daño y los clics en el inventario, y el chat queda silenciado mientras `security-effects.mute-chat` es `true` (por defecto). Los comandos que funcionan por defecto son `/zn`, `/zn menu`, `/zn help`, `/zn auth` y cualquier prefijo configurado en `allowed-commands` (incluyendo comandos de varias palabras); `/zn` y `/zn menu` abren el formulario de inicio de sesión en lugar del menú, o envían el aviso traducido (`cmd.dialogs_unavailable`) indicando usar `/zn auth` cuando los diálogos no están disponibles. Todos los demás comandos se cancelan y se le pide al jugador que inicie sesión. Dentro de `/zn auth`, antes de iniciar sesión solo funcionan `login`, `register`, `recover`, `recovery reset`, `form` y `menu`. `/zn antibot` no está disponible antes de iniciar sesión.

Si el módulo Auth está habilitado pero no se carga, ningún jugador puede entrar: se rechaza cada conexión con un mensaje traducido hasta que el módulo vuelva a cargarse tras un reinicio.

Los argumentos de `login`, `register`, `setpassword`, `changepassword`, `recovery`, `unregister`, `pin`, `totp` dentro de `/zn auth` (y `/zn auth <acción>`) se reemplazan por `***` en el registro del servidor.

## Núcleo

Estos comandos pertenecen directamente a `/zn` y están siempre disponibles.

| Comando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn players` | `[nombre]` | Lista de jugadores conectados y las acciones sobre cada uno (ver [Jugadores](menus.md#jugadores)). La consola recibe los nombres. | el de cada acción | Todos | Sí |
| `/zn` | `[menu]` | Abre el hub del jugador. | Ninguno | Todos | Sí (lista de módulos) |
| `/zn user` | Ninguno | Abre el hub del jugador. | Ninguno | Todos | No |
| `/zn admin` | Ninguno | Abre el hub de administración con las secciones que permite el nivel del espectador. | `zn.admin` | Operadores | No |
| `/zn import` | `essentials` | Importa hogares y warps de los archivos de EssentialsX en `plugins/Essentials/`; los nombres que ya existen se conservan. | `zn.admin.import` | Operadores | Sí |
| `/zn config` | `[module]` | Abre el editor de configuraciones de servidor y módulos. Un nombre de módulo desconocido se rechaza con un mensaje. | `zn.admin` | Operadores | No |
| `/zn config search` | `<texto>` | Busca ajustes por nombre, clave o descripción y abre los resultados (la consola lee `módulo.clave = valor`). Ejemplo: `/zn config search timeout`. | `zn.admin` | Operadores | Sí |
| `/zn menu` | Ninguno | Abre el diálogo del hub del jugador. | Ninguno | Todos | No |
| `/zn modules` | ninguno | Lista cada módulo por grupo (Cuentas y seguridad, Comunidad y chat, Viajes y economía, Administración y herramientas) con su estado y un propósito en una línea; los jugadores ven una pantalla, los admins también tienen Activar todo y el editor de configuración. | `zn.modules` | Todos | Sí |
| `/zn recommended` | `<all\|config\|modules> [force] [exclude <plugin> ...]` o `undo <mismos objetivos> [exclude <plugin> ...]` | Aplica o deshace los valores recomendados en Nexus y los plugins hermanos instalados (`guard`, `bpr`). `exclude` existe solo en Nexus. Una segunda ejecución sin `force` no hace nada y lo indica. | `zn.admin.owner` | Operadores | Sí |
| `/zn guide` | `[<tema>\|done]` | Abre la guía del jugador en el juego (chat, diálogo o libro, según `guide.mode`). Ver [Guía del jugador](guide.md). | `zn.guide` | Todos | No |
| `/zn about` | Ninguno | Abre el diálogo Acerca de (versión, servidor, si hay menús de diálogo disponibles, integraciones). La consola, y los jugadores cuando no se puede mostrar un diálogo, leen en el chat la versión, el servidor y la disponibilidad de menús. | Ninguno | Todos | Sí |
| `/zn help` | Ninguno | Lista los comandos que el remitente puede usar, agrupados en comandos de jugador y de administración, con descripción y clic para ejecutarlos. | Ninguno | Todos | Sí |
| `/zn reload` | Ninguno | Recarga `config.yml`. Todos los cambios, también los interruptores de módulo, se aplican al momento. | `zn.admin` | Operadores | Sí |

## Pantallas de desconexión

Ruta: `/zn screens`. Menú: `/zn admin` > Pantallas de desconexión. Nombre del servidor: [módulo Ban](modules/ban.md).

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn screens` | ninguna | Abre el menú de pantallas; la consola las lista. | `zn.screens.admin` | Operadores | Sí |
| `list` | ninguna | Lista las pantallas y si cada una es personalizada. | `zn.screens.admin` | Operadores | Sí |
| `preview` | `<pantalla>` | Muestra una pantalla con datos de ejemplo. | `zn.screens.admin` | Operadores | Sí |
| `edit` | `<pantalla>` | Abre el editor multilínea. | `zn.screens.admin` | Operadores | No |
| `set` | `<pantalla> <texto>` | Guarda un texto propio; `\n` es una línea nueva. | `zn.screens.admin` | Operadores | Sí |
| `reset` | `<pantalla> [-y]` | Restaura el texto por defecto tras confirmar. | `zn.screens.admin` | Operadores | Sí |
| `link` | `<help\|appeal\|store\|discord> <url\|clear>` | Pone o quita un enlace de las pantallas. | `zn.screens.admin` | Operadores | Sí |
| `date` | `<formato>` | Cambia el formato de fecha de las pantallas. | `zn.screens.admin` | Operadores | Sí |
| `toggle` | `<enabled\|maintenance> [on\|off]` | Activa o desactiva las pantallas propias o el mantenimiento. | `zn.screens.admin` | Operadores | Sí |

## Entrega de mensajes

Ruta: `/zn messages delivery`. Menú: `/zn admin` > Entrega de mensajes. Ver [Entrega de mensajes](configuration.md#entrega-de-mensajes).

| Comando | Argumentos | Qué hace | Permiso | Por defecto | Consola |
| --- | --- | --- | --- | --- | --- |
| `/zn messages delivery` | ninguno | Abre el menú; en consola lista el canal de cada tipo. | `zn.messages.admin` | Operadores | Sí |
| `delivery` | `<tipo\|mensaje> [chat\|actionbar\|title\|none\|default]` | Muestra o fija el canal de un tipo o de un mensaje. | `zn.messages.admin` | Operadores | Sí |
| `delivery all-chat` | `-y` | Envía todos los tipos al chat y quita las elecciones por mensaje. | `zn.messages.admin` | Operadores | Sí |
| `delivery recommended` | ninguno | Restaura el canal recomendado de cada tipo y el límite de repetición. | `zn.messages.admin` | Operadores | Sí |
| `delivery reset` | `-y` | Quita todas las elecciones por mensaje. | `zn.messages.admin` | Operadores | Sí |
| `delivery throttle` | `<ms>` | Fija el límite de repetición. | `zn.messages.admin` | Operadores | Sí |
| `delivery title` | `<fade_in\|stay\|fade_out> <ticks>` | Fija los tiempos del título. | `zn.messages.admin` | Operadores | Sí |

Ejemplo: `/zn messages delivery cooldown chat`

## Datos

Ruta: `/zn data`. A los jugadores les abre el menú Datos de jugadores. Ver [Datos y privacidad](privacy.md).

| Subcomando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `delete` | `<jugador> <código>` | Borra todo lo que Nexus guarda de un jugador, conectado o no. El código se oculta en el registro. | `zn.data.admin` | Operadores | Sí |
| `purge` | ninguna | Borra ahora cada tipo de datos más antiguo que su límite de retención e imprime los recuentos. | `zn.data.admin` | Operadores | Sí |
| `purgeips` | ninguna | Elimina ahora las IP más antiguas que `privacy.ip-retention-days`. | `zn.data.admin` | Operadores | Sí |
| `network` | ninguna | Lista cada llamada de red saliente, si está activa y su interruptor. | `zn.data.admin` | Operadores | Sí |
| `setcode` | `<código>` | Crea el código de acceso (una vez). | `zn.data.admin` | Operadores | Sí |
| `changecode` | `<actual> <nuevo>` | Cambia el código de acceso. | `zn.data.admin` | Operadores | Sí |

Ejemplo: `/zn data delete Steve 482913`

## Mis datos

Ruta: `/zn mydata`. Solo jugadores; permiso `zn.mydata` (todos). Abre el menú Mis datos. Ver [Mis datos](privacy.md#mis-datos-para-jugadores).

| Subcomando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `view` | ninguna | Muestra lo que se guarda sobre ti. | `zn.mydata` | Todos | No |
| `export` | ninguna | Escribe un archivo con tus propios registros en `data/exports`. | `zn.mydata` | Todos | No |
| `delete` | `[contraseña]` | Borra todo lo guardado sobre ti y te desconecta; escribe la contraseña si tienes cuenta, si no `confirm`. | `zn.mydata` | Todos | No |

Ejemplo: `/zn mydata export`

## Auth

Ruta: `/zn auth`. Todos los comandos de Auth son solo para jugadores. El permiso del módulo es `zn.auth.player`, que todos tienen por defecto. Las acciones administrativas también necesitan `zn.auth.admin`, que los operadores tienen por defecto. Antes de iniciar sesión solo funcionan `login`, `register`, `recover`, `recovery reset`, `form` y `menu`.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn auth` | `[action]` | Abre el menú de Auth, o ejecuta una de las acciones siguientes. | `zn.auth.player` | Todos | No |
| `register` | `<password>` | Registra una cuenta. | `zn.auth.player` | Todos | No |
| `login` | `<password>` | Inicia sesión. | `zn.auth.player` | Todos | No |
| `logout` | Ninguno | Cierra la sesión actual. | `zn.auth.player` | Todos | No |
| `unregister` | `<password>` | Elimina el registro de la cuenta. | `zn.auth.player` | Todos | No |
| `setpassword` | `<password>` | Configura una contraseña inicial en cuentas premium o Bedrock creadas automáticamente. | `zn.auth.player` | Todos | No |
| `changepassword` | `<old> <new>` | Cambia la contraseña. | `zn.auth.player` | Todos | No |
| `recovery` | `generate <password>`, `reset <code> <newPassword>`, `status` | Crea un código de recuperación de un solo uso (pide la contraseña actual), usa un código o un código de admin para poner una contraseña nueva antes de iniciar sesión, o muestra cuándo se creó y se usó por última vez. | `zn.auth.player` | Todos | No |
| `recover` | Ninguno | Abre la pantalla única de recuperación (código, contraseña nueva, repetición) antes de iniciar sesión. | `zn.auth.player` | Todos | No |
| `totp` | `setup`, `confirm <code>`, `disable <password>` | Gestiona los códigos de doble factor; apagarlo pide la contraseña. | `zn.auth.player` | Todos | No |
| `pin` | `set <pin>`, `verify <pin>`, `reset <password>` | Gestiona el PIN secundario (solo dígitos); quitarlo pide la contraseña. | `zn.auth.player` | Todos | No |
| `remember` | `<on\|off>` | Activa o desactiva recordar la sesión. | `zn.auth.player` | Todos | No |
| `form` | Ninguno | Abre el formulario de inicio de sesión y registro cuando los diálogos están habilitados. | `zn.auth.player` | Todos | No |
| `menu` | Ninguno | Abre el menú de Auth. | `zn.auth.player` | Todos | No |
| `delacc` | `<player>` | Borra la cuenta de un jugador, conectado o no. Para todo lo demás: `/zn data delete`. | `zn.auth.admin` | Operadores | No |
| `admin reset` | `<player> <accessCode>` | Crea un código temporal de restablecimiento para una cuenta. Consola: sin código de acceso. Operadores: solo consola. | `zn.auth.admin` | Operadores | Sí |
| `admin resetcancel` | `<player> <accessCode>` | Cancela un código de restablecimiento que aún no se usó. | `zn.auth.admin` | Operadores | Sí |
| `admin forcelogin` | `<player> <accessCode>` | Inicia sesión de un jugador conectado sin contraseña. Queda auditado. | `zn.auth.admin` | Operadores | Sí |
| `admin recovery` | `[page]` | Lista qué cuentas tienen código de recuperación, cuándo se creó y se usó por última vez; nunca un código. | `zn.auth.admin` | Operadores | Sí |
| `premium` | `<player>` | Marca a un jugador en línea como premium. | `zn.auth.admin` | Operadores | No |
| `passwordonly` | `<jugador>` | Hace que un jugador en línea entre siempre con contraseña, aunque la conexión se pueda verificar como premium. | `zn.auth.admin` | Operadores | No |
| `autodetect` | `<jugador>` | Devuelve a un jugador en línea al modo por defecto: el servidor decide en cada entrada si la conexión está verificada. | `zn.auth.admin` | Operadores | No |
| `getlogs` | `<player>` | Muestra el registro de autenticación de un jugador en línea. | `zn.auth.admin` | Operadores | No |
| `admin` | `reload`, `purge [days]`, `forcelogin <player>` | Recarga los datos de auth, purga las cuentas inactivas (30 días por defecto) o hace que un jugador en línea inicie sesión. | `zn.auth.admin` | Operadores | No |
| `antibot` | `[action]` | Ejecuta una acción de Antibot; requiere el permiso de Antibot. | `zn.antibot.admin` | Operadores | No |

## Antibot

Ruta: `/zn antibot`. Permiso: `zn.antibot.admin`, que los operadores tienen por defecto; `zn.antibot` lo concede. Los comandos funcionan desde la consola y no están disponibles antes de iniciar sesión.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn antibot` | `[action]` | Abre el menú de Antibot para los jugadores, o imprime el uso. | `zn.antibot.admin` | Operadores | Sí |
| `menu` | Ninguno | Abre el menú de Antibot. | `zn.antibot.admin` | Operadores | Sí |
| `status` | Ninguno | Muestra la tasa de conexiones, el número de bloqueos y el estado de pánico. | `zn.antibot.admin` | Operadores | Sí |
| `panic` | `<on\|off>` | Activa o desactiva el modo pánico; el modo pánico bloquea cada conexión nueva. | `zn.antibot.admin` | Operadores | Sí |
| `list` | Ninguno | Lista las direcciones bloqueadas. | `zn.antibot.admin` | Operadores | Sí |
| `add`, `block` | `<address>` | Añade una dirección a la lista de bloqueo. | `zn.antibot.admin` | Operadores | Sí |
| `remove`, `unblock` | `<address>` | Elimina una dirección de la lista de bloqueo. | `zn.antibot.admin` | Operadores | Sí |

## Toolkit

El Toolkit agrupa seis dominios de comandos: Teletransporte, Jugador, Servidor, Moderación, Kits e Ítems, todos disponibles bajo `/zn toolkit <action>`. Las acciones registradas en `TOOLKIT_CONVENIENCE` también funcionan directamente como `/zn <action>` sin alias.

### Teletransporte

Ruta: `/zn toolkit <action>` (y `/zn <action>` en las rutas directas). Los nodos `zn.teleport.sethome`, `zn.teleport.delhome`, `zn.teleport.homes`, `zn.teleport.renamehome`,  `zn.teleport.tpahere`, `zn.teleport.tpaccept`, `zn.teleport.tpdeny`, `zn.teleport.tpacancel` y `zn.teleport.tptoggle` están declarados para operadores, pero esas acciones están abiertas a todos mediante `zn.teleport.home` y `zn.teleport.tpa`.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `spawn` | Ninguno | Te teletransporta al spawn del servidor. | `zn.teleport.spawn` | Todos | No |
| `setspawn` | Ninguno | Establece el spawn del servidor en la posición actual. | `zn.teleport.setspawn` | Operadores | No |
| `home` | `[name]` | Te teletransporta a un home; el nombre por defecto es `home`. | `zn.teleport.home` | Todos | No |
| `sethome` | `[name]` | Guarda la posición actual como un home; el nombre por defecto es `home`. | `zn.teleport.sethome` | Todos | No |
| `delhome` | `<name>` | Elimina un home. | `zn.teleport.delhome` | Todos | No |
| `homes` | Ninguno | Lista los homes guardados. | `zn.teleport.homes` | Todos | No |
| `renamehome` | `<home> <newName>` | Cambia el nombre de un home. | `zn.teleport.renamehome` | Todos | No |
| `tpa` | `<player>` | Envía una solicitud de teletransporte a un jugador. | `zn.teleport.tpa` | Todos | No |
| `tpahere` | `<player>` | Pide a un jugador que se teletransporte hacia ti. | `zn.teleport.tpahere` | Todos | No |
| `tpaccept` | Ninguno | Acepta la solicitud de teletransporte pendiente. | `zn.teleport.tpaccept` | Todos | No |
| `tpdeny` | Ninguno | Rechaza la solicitud de teletransporte pendiente. | `zn.teleport.tpdeny` | Todos | No |
| `tpacancel` | Ninguno | Cancela las solicitudes que hayas enviado. | `zn.teleport.tpacancel` | Todos | No |
| `tptoggle` | Ninguno | Activa o desactiva la recepción de solicitudes de teletransporte. | `zn.teleport.tptoggle` | Todos | No |
| `rtp` | Ninguno | Te teletransporta a una ubicación aleatoria dentro del rango configurado. | `zn.teleport.rtp` | Operadores | No |
| `settpr` | `<min> <max>` | Establece y guarda el rango de teletransporte aleatorio (`rtp.rtp-min` y `rtp.rtp-max` en `modules/travel/toolkit/config.yml`). | `zn.teleport.settpr` | Operadores | Sí |
| `back` | Ninguno | Regresa a la última ubicación guardada. Abierto a todos los jugadores por defecto; pon `back.open-to-all: false` en `modules/travel/toolkit/config.yml` para limitarlo a operadores. | `zn.teleport.back` | Todos (configurable) | No |
| `top` | Ninguno | Te teletransporta al bloque más alto en la posición actual. | `zn.teleport.top` | Operadores | No |
| `bottom` | Ninguno | Te teletransporta al fondo del mundo en la posición actual. | `zn.teleport.bottom` | Operadores | No |
| `jump` | Ninguno | Te teletransporta al bloque que estás mirando, hasta 32 bloques de distancia. | `zn.teleport.jump` | Operadores | No |
| `tphere` | `<player>` | Teletransporta a un jugador hacia ti. | `zn.teleport.tphere` | Operadores | No |
| `tpall` | Ninguno | Teletransporta a todos los jugadores en línea hacia ti. | `zn.teleport.tpall` | Operadores | No |
| `tppos` | `<x> <y> <z>` | Te teletransporta a unas coordenadas en el mundo actual. | `zn.teleport.tppos` | Operadores | No |
| `tp` | `<player>` | Te teletransporta a un jugador en línea. | `zn.teleport.tp` | Operadores | No |
| `tpauto` | Ninguno | Acepta automáticamente las solicitudes de teletransporte que recibes. Repítelo para desactivarlo; dura hasta que se reinicie el servidor. | `zn.teleport.tpauto` | Operadores | No |
| `world` | `<world>` | Te teletransporta al spawn de un mundo. | `zn.teleport.world` | Operadores | No |

### Jugador

Ruta: `/zn toolkit <action>` (y `/zn <action>` en las rutas directas compatibles).

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `heal` | `[player]` | Restaura la salud al máximo. | `zn.player.heal` | Operadores | Sí (objetivo obligatorio) |
| `feed` | `[player]` | Restaura el nivel de comida al máximo. | `zn.player.feed` | Operadores | Sí (objetivo obligatorio) |
| `fly` | `[player]` | Activa o desactiva el vuelo. | `zn.player.fly` | Operadores | Sí (objetivo obligatorio) |
| `god` | `[player]` | Activa o desactiva el modo dios. | `zn.player.god` | Operadores | Sí (objetivo obligatorio) |
| `speed` | `<1-10> [player]` | Establece la velocidad de caminar y de volar. | `zn.player.speed` | Operadores | Sí (objetivo obligatorio) |
| `workbench` | Ninguno | Abre una mesa de trabajo. | `zn.items.workbench` | Operadores | No |
| `enderchest` | Ninguno | Abre tu cofre de ender. | `zn.items.enderchest` | Operadores | No |
| `disposal` | Ninguno | Abre un inventario de eliminación. | `zn.items.disposal` | Operadores | No |
| `hat` | Ninguno | Coloca el ítem en la mano sobre tu cabeza. | `zn.items.hat` | Operadores | No |
| `ping` | `[player]` | Muestra la latencia de un jugador. | `zn.player.ping` | Todos | Sí (objetivo obligatorio) |
| `near` | Ninguno | Lista los jugadores dentro del radio configurado. | `zn.player.near` | Todos | No |
| `msg` | `<player> <text>` | Envía un mensaje privado. | `zn.player.msg` | Todos | Sí |
| `reply` | `<text>` | Responde al último mensaje privado. | `zn.player.reply` | Todos | No |
| `msgtoggle` | Ninguno | Activa o desactiva la recepción de mensajes privados. | `zn.player.msgtoggle` | Todos | No |
| `socialspy` | Ninguno | Activa o desactiva la visualización de los mensajes privados de otros. | `zn.player.socialspy` | Operadores | No |
| `nick` | `[name]` | Establece el nombre visible, o lo restablece cuando no se indica un nombre. | `zn.player.nick` | Todos | No |
| `realname` | `<nick>` | Muestra el nombre real detrás de un apodo. | `zn.player.realname` | Todos | Sí |
| `mail` | `read \| clear \| send <player> <text> \| sendall <text>` | Lee o borra tu correo, envía correo a un jugador que ya entró alguna vez, o (`sendall`, requiere `zn.player.mail.sendall`, operadores) a todos los jugadores que han entrado. Cada mensaje lleva su fecha y hora. | `zn.player.mail` | Todos | Sí (send y sendall) |
| `getpos` | Ninguno | Muestra tus coordenadas y tu mundo. | `zn.player.getpos` | Todos | No |
| `seen` | `<player>` | Muestra cuánto tiempo ha pasado desde la última vez que un jugador estuvo en línea. | `zn.player.seen` | Todos | Sí |
| `helpop` | `<text>` | Envía un mensaje al personal en línea. | `zn.player.helpop` | Todos | Sí |
| `more` | Ninguno | Rellena la pila de la mano hasta su tamaño máximo. | `zn.items.more` | Operadores | No |
| `repair` | Ninguno | Restaura la durabilidad del ítem en la mano. | `zn.items.repair` | Operadores | No |
| `unlimited` | Ninguno | Activa o desactiva la colocación ilimitada de bloques. | `zn.items.unlimited` | Operadores | No |
| `gamemode` | `<survival\|creative\|adventure\|spectator> [player]` | Establece el modo de juego. | `zn.player.gamemode` | Operadores | Sí (objetivo obligatorio) |
| `afk` | Ninguno | Activa o desactiva tu estado AFK. | `zn.player.afk` | Todos | No |
| `playtime` | `[player]` | Muestra cuánto tiempo ha jugado un jugador. | `zn.player.playtime` | Todos | Sí (objetivo obligatorio) |
| `ptime` | `<day\|night\|reset>` | Establece tu hora personal (`day` son 1000 ticks y `night` son 13000). | `zn.player.ptime` | Operadores | No |
| `pweather` | `<clear\|rain\|reset>` | Establece tu clima personal. | `zn.player.pweather` | Operadores | No |

### Servidor

Ruta: `/zn toolkit <action>` (y `/zn <action>`).

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `time` | `<day\|noon\|night\|midnight\|ticks> [world]` | Establece la hora del mundo. | `zn.server.time` | Operadores | Sí |
| `weather` | `<clear\|rain\|thunder> [world]` | Establece el clima. | `zn.server.weather` | Operadores | Sí |
| `broadcast` | `<text>` | Difunde un mensaje a todos los jugadores. | `zn.server.broadcast` | Operadores | Sí |
| `motd` | Ninguno | Muestra el mensaje del día del servidor. | `zn.server.motd` | Todos | Sí |
| `rules` | Ninguno | Muestra las reglas del servidor. | `zn.server.rules` | Todos | Sí |
| `powertool` | `<command\|clear\|list\|toggle>` | Vincula un comando al ítem en la mano, borra la vinculación, lista las vinculaciones o activa y desactiva los powertools. | `zn.items.powertool` | Operadores | No |
| `table` | `<grindstone\|smithing\|loom\|stonecutter\|cartography>` | Abre la estación indicada. También se aceptan los nodos `zn.toolkit.grindstone`, `smithingtable`, `loom`, `stonecutter` y `cartographytable`. | `zn.items.table` | Operadores | No |

### Moderación

Ruta: `/zn toolkit <action>` (y `/zn <action>`). Consulta el resumen de Permisos para ver los nodos alias que se aceptan aquí. Las acciones de ban, ban de IP, expulsión, suspensión y reactivación necesitan el módulo ban: con `modules.ban.enabled: false` responden que está deshabilitado, y sus pantallas y ajustes provienen de `modules/accounts/ban/config.yml`.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `kick` | `<player> [reason]` | Expulsa a un jugador. | `zn.moderation.kick` | Operadores | Sí |
| `kickall` | Ninguno | Expulsa a todos los jugadores en línea excepto al remitente. | `zn.moderation.kickall` | Operadores | Sí |
| `vanish` | Ninguno | Activa o desactiva la invisibilidad ante los demás jugadores. | `zn.moderation.vanish` | Operadores | No |
| `mute` | `<player>` | Silencia a un jugador en el chat. | `zn.moderation.mute` | Operadores | Sí |
| `unmute` | `<player>` | Quita el silencio a un jugador. | `zn.moderation.unmute` | Operadores | Sí |
| `sudo` | `<player> <command>` | Hace que un jugador ejecute un comando. | `zn.moderation.sudo` | Operadores | Sí |
| `whois` | `[player]` | Muestra la dirección, el UUID y el modo de juego de un jugador. | `zn.moderation.whois` | Operadores | Sí (objetivo obligatorio) |
| `ban` | `<player\|ip> [duration] [reason] [--ip]` | Banea a un jugador o una IP; la duración (`30m`, `2h`, `7d`) es opcional y sin ella el ban es permanente. Las IP se detectan solas o se fuerzan con `--ip`. Sustituye a `banip`, `tempban` y `tempbanip`. | `zn.moderation.ban` | Operadores | Sí |
| `suspend` | `<player>` | Abre el diálogo interactivo de suspensión con motivo y duración. | `zn.moderation.ban` | Operadores | No |
| `unsuspend` | `<player>` | Reactiva a un jugador suspendido. | `zn.moderation.ban` | Operadores | Sí |
| `unban` | `<player\|ip>` | Levanta el ban de un jugador o de una IP (las IP se detectan solas). Sustituye a `unbanip`. | `zn.moderation.unban` | Operadores | Sí |
| `suspend` | `<player> [duration] [reason]` | Suspende a un jugador; sin un motivo abre el diálogo de suspensión para el personal en línea. | `zn.moderation.suspend` | Operadores | Sí |
| `unsuspend` | `<player>` | Levanta la suspensión. | `zn.moderation.unsuspend` | Operadores | Sí |
| `nuke` | `[player]` | Genera cinco TNT activadas sobre el objetivo, o sobre ti mismo. | `zn.moderation.nuke` | Operadores | Sí (objetivo obligatorio) |

### Kits

Ruta: `/zn toolkit <action>` (y `/zn <action>`).

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `kit` | `[nombre] [jugador]` | Te da un kit, o lista los kits cuando no se indica nombre. Con un jugador (administradores, `zn.kit.admin`) entrega el kit a ese jugador conectado e ignora espera y precio. | `zn.kit.kit` | Todos | Sí (solo listado) |
| `kits` | Ninguno | Abre la pantalla de kits: cada kit con sus objetos, precio, marca de una sola vez y estado listo o en espera; pulsa uno para reclamarlo. Los administradores también ven Crear un kit y, por kit, Tomarlo yo, Dar a un jugador, Vista previa, Editar y Eliminar (último, con confirmación). | `zn.kit.kits` | Todos | Sí |
| `showkit` | `<nombre>` | Muestra los objetos de un kit. | `zn.kit.showkit` | Todos | Sí |
| `createkit` | `[nombre] [esperaSegundos] [preset]` | Sin argumentos abre el constructor de kits (seis páginas: Inicio, Armadura, Objetos, Encantamientos, Reglas, Revisión). Con un nombre crea el kit al momento desde un preset (`iron_starter`, `diamond_pvp`, `netherite_max`, `archer`, `miner`) o desde `inventory` (por defecto: tus objetos). | `zn.kit.admin` | Operadores | No |
| `editkit` | `<nombre> [cooldown\|price\|onetime\|firstjoin <valor>]` | Abre el constructor sobre ese kit; con una regla y un valor cambia solo esa regla, también desde la consola. | `zn.kit.admin` | Operadores | Sí |
| `delkit` | `<nombre>` | Elimina un kit (pide confirmación en la pantalla). | `zn.kit.delkit` | Operadores | Sí |
| `kitreset` | `<jugador> [kit]` | Restablece el tiempo de espera de un kit, o de todos los kits, para un jugador. | `zn.kit.kitreset` | Operadores | Sí |

Reglas de los kits: el precio se cobra de la economía de Nexus (el módulo `economy` debe estar activo; si no, el kit avisa de que cuesta dinero); un kit de una sola vez se reclama una vez por jugador; un kit de primera entrada se entrega a un jugador la primera vez que entra (una vez por kit; interruptor `first-join-give` en `modules/items/kits/config.yml`); los objetos que no caben caen a los pies del jugador con un aviso. Por defecto los encantamientos se quedan en el máximo de vanilla y solo van en objetos donde son válidos; activa `enchantments.allow-over-max-level` o `enchantments.allow-any-item` para permitir más. Todos los comandos de kits responden "módulo desactivado" si el módulo `kits` está apagado. Las reglas se guardan en `data/items/kits/kits.yml` bajo `rules:`.

### Acciones adicionales del toolkit

El Toolkit también registra las acciones siguientes, a las que se llega de la misma forma (`/zn toolkit <action>`). Siguen el mismo esquema de permisos, por lo que el nodo es `zn.<domain>.<action>`.

| Acción | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|
| `compass` | Muestra tu orientación y la dirección hacia la que miras. | `zn.player.compass` | Todos | No |
| `depth` | Muestra tu profundidad respecto al nivel del mar. | `zn.player.depth` | Todos | No |
| `exp` | Muestra el nivel y la experiencia total de un jugador, y otorga experiencia cuando se indica una cantidad. | `zn.player.exp` | Operadores | Sí |
| `ignore` | Ignora o deja de ignorar a un jugador conectado: sus mensajes, respuestas, correo, chat, chat de clan y solicitudes de teletransporte ya no te llegan. Se guarda entre reinicios. | `zn.player.ignore` | Operadores | No |
| `rules` | Muestra las reglas del servidor. | `zn.server.rules` | Operadores | Sí |
| `backup` | Guarda a los jugadores y a todos los mundos. | `zn.server.backup` | Operadores | Sí |
| `broadcastworld` | Envía un mensaje a los jugadores de un mundo: broadcastworld <world> <text>. | `zn.server.broadcastworld` | Operadores | Sí |
| `removeentities` | Elimina todos los mobs hostiles de tu mundo (desde la consola, del mundo principal). Los objetos tirados y los animales se quedan. | `zn.moderation.removeentities` | Operadores | Sí |
| `anvil` | Abre un yunque. | `zn.items.anvil` | Operadores | No |
| `book` | Desbloquea un libro escrito (restaura su generación a la original). | `zn.items.book` | Operadores | No |
| `break` | Rompe el bloque que estás mirando. | `zn.items.break` | Operadores | No |
| `clearinventory` | Borra el inventario de un jugador; por defecto, el tuyo propio. | `zn.items.clearinventory` | Operadores | Sí |
| `condense` | Condensa los ítems en su forma de bloque. | `zn.items.condense` | Operadores | No |
| `editsign` | Reescribe una línea del cartel que estás mirando: editsign <1-4> <text>. | `zn.items.editsign` | Operadores | No |
| `item` | Da un ítem por nombre de material: item <material> [amount]. | `zn.items.item` | Operadores | No |
| `itemdb` | Muestra el material y la cantidad del ítem de tu mano principal. | `zn.items.itemdb` | Todos | No |
| `skull` | Te da una cabeza de jugador del jugador objetivo, o de ti mismo. | `zn.items.skull` | Operadores | No |
| `spawner` | Cambia el tipo del spawner que estás mirando: spawner <mob>. | `zn.items.spawner` | Operadores | No |

## Clans

Ruta: `/zn clans`. Todos los comandos de Clans son solo para jugadores. El permiso del módulo es `zn.clans.player`, que todos tienen por defecto. Las acciones administrativas también necesitan `zn.admin`. Ejecutar el comando sin una acción abre el menú de clanes cuando los diálogos están habilitados.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `create` | `<name>` | Crea un clan. | `zn.clans.player` | Todos | No |
| `disband` | Ninguno | Disuelve tu clan. | `zn.clans.player` | Todos | No |
| `invite` | `<player>` | Invita a un jugador en línea. | `zn.clans.player` | Todos | No |
| `color` | `[color\|#RRGGBB\|default]` | El líder elige el color de la etiqueta del clan; sin argumento abre la paleta. | `zn.clans.player` | Todos | No |
| `accept` | Ninguno | Acepta una invitación de clan. | `zn.clans.player` | Todos | No |
| `kick` | `<player>` | Elimina a un miembro. | `zn.clans.player` | Todos | No |
| `leave` | Ninguno | Abandona tu clan. | `zn.clans.player` | Todos | No |
| `ally` | `<add\|remove> <clan>` | Añade o elimina una alianza. | `zn.clans.player` | Todos | No |
| `rival` | `<add\|remove> <clan>` | Añade o elimina una rivalidad. | `zn.clans.player` | Todos | No |
| `rank` | `create <rank> \| delete <rank> \| set <player> <rank> \| list` | Gestiona los rangos del clan. | `zn.clans.player` | Todos | No |
| `home` | Ninguno | Te teletransporta al home del clan. | `zn.clans.player` | Todos | No |
| `home-set`, `sethome` | Ninguno | Establece el home del clan en la posición actual. | `zn.clans.player` | Todos | No |
| `description` | `<text>` | Establece la descripción del clan. | `zn.clans.player` | Todos | No |
| `verify` | `<clan>` | Marca un clan como verificado. | `zn.clans.player` y `zn.admin` | Operadores | No |
| `ban` | `<player>` | Banea a un jugador de los clanes. | `zn.clans.player` y `zn.admin` | Operadores | No |
| `unban` | `<player>` | Levanta un ban de clanes. | `zn.clans.player` y `zn.admin` | Operadores | No |
| `ff` | `<on\|off>` | Activa o desactiva tu fuego amigo personal. | `zn.clans.player` | Todos | No |
| `clanff` | `<on\|off>` | Activa o desactiva el fuego amigo dentro del clan. | `zn.clans.player` | Todos | No |
| `globalff` | `<on\|off>` | Activa o desactiva el fuego amigo global. | `zn.clans.player` y `zn.admin` | Operadores | No |
| `bb` | `[text]` | Publica en el tablón de anuncios del clan, o lo muestra cuando no se indica texto. | `zn.clans.player` | Todos | No |
| `stats` | `[clan]` | Muestra las estadísticas de un clan (el tuyo sin nombre). | `zn.clans.player` | Todos | No |
| `roster` | `<clan>` | Muestra los miembros de un clan. | `zn.clans.player` | Todos | No |
| `list` | Ninguno | Lista los clanes. | `zn.clans.player` | Todos | No |
| `lookup` | `<player>` | Muestra el clan de un jugador en línea. | `zn.clans.player` | Todos | No |
| `regroup` | Ninguno | Teletransporta hacia ti a los miembros del clan que están en línea. | `zn.clans.player` | Todos | No |
| `mute` | `<player>` | Impide que un miembro escriba en el chat del clan (solo líderes). | `zn.clans.player` | Todos | No |
| `unmute` | `<player>` | Permite que un miembro silenciado vuelva a escribir en el chat del clan (solo líderes). | `zn.clans.player` | Todos | No |
| `kills` | Ninguno | Muestra los asesinatos de tu clan. | `zn.clans.player` | Todos | No |
| `mostkilled` | Ninguno | Muestra a quién ha matado más tu clan. | `zn.clans.player` | Todos | No |
| `coords` | Ninguno | Muestra las coordenadas de los miembros del clan que están en línea. | `zn.clans.player` | Todos | No |
| `vitals` | Ninguno | Muestra la salud y la comida de los miembros del clan que están en línea. | `zn.clans.player` | Todos | No |
| `rivalries` | Ninguno | Lista los rivales de tu clan. | `zn.clans.player` | Todos | No |
| `profile`, `info` | `[clan]` | Muestra el perfil de un clan; por defecto, el tuyo propio. | `zn.clans.player` | Todos | No |
| `chat` | `<texto>` | Envía un mensaje a los miembros en línea de tu clan. | `zn.clans.player` | Todos | No |
| `rename` | `<name>` | Cambia el nombre de tu clan. | `zn.clans.player` | Todos | No |
| `help` | Ninguno | Lista los subcomandos del clan. | `zn.clans.player` | Todos | No |
| `menu`, `settings` | Ninguno | Abre el menú de clanes. El menú pide confirmación antes de abandonar un clan; el comando `leave` no la pide. | `zn.clans.player` | Todos | No |

## Chat

Ruta: `/zn chat`. Todos los comandos de Chat son solo para jugadores. Mientras escribes en el chat, `[item]`, `[inv]` y `[ender]` se reemplazan por el ítem en la mano y por enlaces clicables al inventario y al cofre de ender.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn chat`, `menu` | Ninguno | Abre el menú de Chat cuando los diálogos están habilitados. | Ninguno | Todos | No |
| `shout` | `[on\|off]` | Activa o desactiva, o establece, el chat para todo el servidor en lugar de para los jugadores cercanos. | `zn.chat.shout` | Operadores | No |
| `toggle` | `[on\|off]` | Activa o desactiva, o establece, ocultar los mensajes del chat para ti. | `zn.chat.toggle` | Todos | No |
| `mentions` | `[on\|off]` | Activa o desactiva, o establece, si te llegan los avisos de `@mención`. | Ninguno | Todos | No |
| `clear` | Ninguno | Limpia el chat de todos los jugadores con sesión iniciada que no tengan `zn.chat.bypass.clear` y anuncia quién lo hizo. | `zn.chat.admin.clear` | Operadores | No |
| `mute` | Ninguno | Activa o desactiva el silencio global del chat y lo anuncia. | `zn.chat.admin.mute` | Operadores | No |

## Inventory

Ruta: `/zn inventory`. Todos los comandos de Inventory son solo para jugadores. La ruta `/zn inventory` necesita `zn.inventory.see` para poder entrar, además del nodo de la acción. Todos los nodos los tienen los operadores por defecto.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn inventory`, `menu` | Ninguno | Abre el diálogo de Inventory (`cmd.dialogs_unavailable` si no está disponible). | `zn.inventory.see` | Operadores | No |
| `see` | `<player>` | Abre el inventario de un jugador; si está desconectado, su último estado guardado (editable si `inspector.allow-modification` es true, se aplica en su próxima entrada). | `zn.inventory.see` | Operadores | No |
| `endersee` | `<player>` | Abre el cofre de ender de un jugador; si está desconectado, su último estado guardado. | `zn.inventory.see` | Operadores | No |
| `clear` | `[player]` | Borra el inventario de un jugador en línea; por defecto, el tuyo propio. | `zn.inventory.clear` | Operadores | No |
| `enderclear` | `<player>` | Borra el cofre de ender de un jugador en línea. | `zn.inventory.clear` | Operadores | No |
| `clone` | `<source> <target>` | Copia el inventario de un jugador en línea a otro. | `zn.inventory.clone` | Operadores | No |
| `enderclone` | `<source> <target>` | Copia el cofre de ender de un jugador en línea a otro. | `zn.inventory.clone` | Operadores | No |
| `give` | `<player> <material> [amount]` | Da ítems a un jugador en línea. | `zn.inventory.give` | Operadores | No |
| `endergive` | `<player> <material> [amount]` | Añade ítems al cofre de ender de un jugador en línea. | `zn.inventory.give` | Operadores | No |
| `rollback` | `[player]` | Restaura el inventario de la copia más reciente del jugador. Sin un jugador abre el navegador de copias cuando los diálogos están activos, o restaura la copia más reciente del propio remitente en caso contrario. | `zn.inventory.rollback` | Operadores | No |
| `snapshot` | `[player]` | Guarda una copia manual de un jugador conectado; por defecto, de ti. | `zn.inventory.rollback` | Operadores | No |
| `snapshots` | `[player]` | Abre el navegador de copias, o la lista de copias de un jugador (en el chat si no hay diálogos). | `zn.inventory.rollback` | Operadores | No |
| `preview` | `<player> <id> [inventory\|enderchest]` | Abre una vista de solo lectura de un inventario o cofre de ender guardado. | `zn.inventory.rollback` | Operadores | No |
| `restore` | `<player> <id> [inventory\|enderchest\|all]` | Restaura una copia; los jugadores desconectados la reciben en su próxima entrada. Por defecto `all`. | `zn.inventory.rollback` | Operadores | No |
| `reload` | Ninguno | Recarga los ajustes de inventario y borra las copias fuera de los límites de retención. | `zn.inventory.admin` | Operadores | No |

## ItemEdit

Ruta: `/zn itemedit`. Todos los comandos de ItemEdit son solo para jugadores y necesitan `zn.itemedit.admin`, que los operadores tienen por defecto; el nodo alias `zellysnexus.itemedit` lo concede. La mayoría de las acciones editan el ítem de la mano principal.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn itemedit`, `menu` | Ninguno | Abre el editor de ítems cuando los diálogos están habilitados. Ejecutar `/zn itemedit` sin una acción hace lo mismo. | `zn.itemedit.admin` | Operadores | No |
| `rename` | `<name>` | Cambia el nombre del ítem en la mano. | `zn.itemedit.admin` | Operadores | No |
| `lore` | `add <text> \| set <line> <text> \| clear` | Añade, reemplaza o borra líneas de lore; los números de línea empiezan en 0 y el límite de líneas es configurable. | `zn.itemedit.admin` | Operadores | No |
| `enchant` | `<enchantment> <level>` | Añade un encantamiento al ítem en la mano. | `zn.itemedit.admin` | Operadores | No |
| `unbreakable` | `[true\|false]` | Activa o desactiva, o establece, el indicador de irrompible. | `zn.itemedit.admin` | Operadores | No |
| `attribute` | `add <attribute> <amount> [slot] [operation] \| remove <attribute>` | Añade o elimina un modificador de atributo. | `zn.itemedit.admin` | Operadores | No |
| `custommodeldata` | `<number>` | Establece los datos de modelo personalizados. | `zn.itemedit.admin` | Operadores | No |
| `flags` | `add <flag> \| remove <flag> \| clear` | Añade, elimina o borra indicadores de ítem. | `zn.itemedit.admin` | Operadores | No |
| `amount` | `<1-99>` | Cambia cuántos objetos tiene la pila en la mano. | `zn.itemedit.admin` | Operadores | No |
| `damage` | `<number> \| reset` | Cambia cuánta durabilidad ha perdido el objeto. | `zn.itemedit.admin` | Operadores | No |
| `maxdurability` | `<number> \| reset` | Cambia la durabilidad máxima del objeto. | `zn.itemedit.admin` | Operadores | No |
| `maxstacksize` | `<1-99> \| reset` | Cambia cuántos objetos caben en una casilla. | `zn.itemedit.admin` | Operadores | No |
| `glow` | `true \| false \| reset` | Fuerza u oculta el brillo de encantamiento. | `zn.itemedit.admin` | Operadores | No |
| `rarity` | `common \| uncommon \| rare \| epic \| reset` | Cambia la rareza, que da color al nombre. | `zn.itemedit.admin` | Operadores | No |
| `itemmodel` | `<namespace:key> \| reset` | Hace que el objeto use otro modelo, por ejemplo uno de un paquete de recursos. | `zn.itemedit.admin` | Operadores | No |
| `hidetooltip` | `true \| false` | Oculta o muestra toda la descripción del objeto. | `zn.itemedit.admin` | Operadores | No |
| `color` | `#RRGGBB \| r,g,b \| reset` | Da color a armaduras de cuero o pociones. | `zn.itemedit.admin` | Operadores | No |
| `skullowner` | `<player> \| reset` | Cambia de quién es la cabeza de jugador. | `zn.itemedit.admin` | Operadores | No |
| `repaircost` | `<number> \| reset` | Cambia el coste de reparación en el yunque, en niveles. | `zn.itemedit.admin` | Operadores | No |
| `info` | Ninguno | Muestra el tipo, los datos de modelo, los indicadores y los encantamientos del ítem en la mano. | `zn.itemedit.admin` | Operadores | No |
| `import` | `<data>` | Añade un ítem a tu inventario desde su forma codificada en Base64. | `zn.itemedit.admin` | Operadores | No |
| `storage` | `list \| save <key> \| get <key> \| delete <key>` | Guarda el ítem en la mano bajo una clave, da un ítem guardado, lo elimina o lista las claves. | `zn.itemedit.admin` | Operadores | No |
| `serveritem` | `create <key> \| give <key> [player] [amount]` | Guarda el ítem en la mano como un ítem del servidor, o da un ítem del servidor a ti mismo o a otro jugador en línea. | `zn.itemedit.admin` | Operadores | No |

## Tab

Ruta: `/zn tab`. Todos los comandos de Tab son solo para jugadores.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `menu` / por defecto | Ninguno | Abre el menú de Tab cuando los diálogos están habilitados. Ejecutar `/zn tab` sin una acción hace lo mismo. | Ninguno | Todos | No |
| `info` | Ninguno | Muestra el número de equipos y de jugadores en línea. | Ninguno | Todos | No |
| `reload` | Ninguno | Recarga la tablist para todos los jugadores en línea. | `zn.admin.reload` | Operadores | No |
| `toggle` | `[on\|off]` | Activa o desactiva la tablist personalizada para ti. | Ninguno | Todos | No |
| `bossbar` | `<texto>` | Emite un mensaje de barra de jefe a todos los jugadores. | `zn.admin.reload` | Operadores | No |
| `placeholders` | ninguna | Lista todos los argumentos válidos en cabecera, pie, barra lateral y barra de jefe. | ninguno | Todos | Sí |
| `/zn sidebar` | ninguna | Oculta o muestra tu barra lateral; se conserva entre reinicios. | `zn.tab.sidebar` | Todos | No |

## Economía

Ruta: `/zn economy [balance|pay|paytoggle|baltop|eco|help]` (las formas cortas `/zn balance`, `/zn pay`... también funcionan), disponibles con el módulo `economy` activo (apagado por defecto).

| Comando | Sintaxis | Descripción | Permiso | Defecto | Consola |
|---|---|---|---|---|---|
| `/zn balance` | `[player]` | Muestra tu saldo, o el de otro jugador con `zn.economy.balance.others`. | `zn.economy.balance` | Todos | Sí (con jugador) |
| `/zn pay` | `<player> <amount>` | Paga a un jugador conectado o conocido. | `zn.economy.pay` | Todos | No |
| `/zn paytoggle` | `[on\|off]` | Acepta o rechaza los pagos de otros jugadores; sin argumento, alterna. `/zn eco` sigue funcionando con quien los rechaza. | `zn.economy.pay` | Todos | No |
| `/zn baltop` | `[page]` | Lista los mayores saldos. | `zn.economy.baltop` | Todos | Sí |
| `/zn eco` | `give\|take\|set <player> <amount>` | Cambia un saldo. | `zn.economy.admin` | Operadores | Sí |
| `/zn economy` | none | Abre el diálogo de Economía. | `zn.economy.balance` | Todos | No |

## Intercambios

Ruta: `/zn trade [...]`, disponible con el módulo `trades` activo (apagado por defecto). Funcionamiento completo: [Intercambios](modules/trades.md).

| Comando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn trade` | `[menu]` | Abre el intercambio en curso, o su menú. | `zn.trade` | Todos | No |
| `/zn trade` | `<jugador>` | Envía una solicitud a un jugador cercano. | `zn.trade` | Todos | No |
| `/zn trade` | `accept\|deny` | Responde a la solicitud pendiente. | `zn.trade` | Todos | No |
| `/zn trade` | `toggle` | Acepta o rechaza solicitudes. | `zn.trade` | Todos | No |
| `/zn trade` | `add [cantidad]` | Ofrece la pila en la mano, o parte de ella. | `zn.trade` | Todos | No |
| `/zn trade` | `remove [all]` | Retira la pila en la mano, o toda la oferta. | `zn.trade` | Todos | No |
| `/zn trade` | `money <cantidad>` | Indica el dinero que ofreces. | `zn.trade` | Todos | No |
| `/zn trade` | `ready [off]` | Pone o quita tu marca de listo. | `zn.trade` | Todos | No |
| `/zn trade` | `confirm` | Confirma cuando ambos están listos. | `zn.trade` | Todos | No |
| `/zn trade` | `cancel` | Termina el intercambio. | `zn.trade` | Todos | No |
| `/zn trade` | `log` | Muestra los últimos intercambios completados. | `zn.trade.admin` | Operadores | Sí |

## Integrations

Ruta: `/zn integrations`. Todos los comandos de Integrations son solo para jugadores y necesitan `zn.admin.integrations`, que los operadores tienen por defecto.

| Comando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `menu` / por defecto | Ninguno | Abre el menú de Integrations cuando los diálogos están habilitados. Ejecutar `/zn integrations` sin una acción hace lo mismo. | `zn.admin.integrations` | Operadores | No |
| `perms` | `<player>` | Muestra el grupo principal y el prefijo de LuckPerms de un jugador en línea. | `zn.admin.integrations` | Operadores | No |
| `bedrock` | `<player>` | Informa de si un jugador en línea entró a través de Floodgate. | `zn.admin.integrations` | Operadores | No |
| `discord` | `[on\|off]` | Muestra o cambia el relay de Discord con DiscordSRV (`discordsrv.enabled`). | `zn.admin.integrations` | Operadores | No |
| `status` | Ninguno | Informa de si LuckPerms, Floodgate, PlaceholderAPI, Zelly's Guard, Multiverse-Core, Vault, DiscordSRV y ViaVersion están instalados. | `zn.admin.integrations` | Operadores | No |

## Debug

Ruta: `/zn debug`. El módulo Debug está deshabilitado por defecto; habilítalo con `enabled: true` en `modules/admin/debug/config.yml` y reinicia el servidor. Cada ejecución guarda un informe con fecha en la carpeta de datos del plugin.

| Comando | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| por defecto | `[area]` | Ejecuta las autopruebas de un área, o de todas las áreas cuando no se indica ninguna. Las áreas son `translation`, `auth`, `clans`, `files`, `toolkit`, `threads`, `world` y `all`. | `zn.debug` | Operadores | Sí |
| `menu` | Ninguno | Abre el menú de diagnósticos para los jugadores cuando los diálogos están habilitados. | `zn.debug` | Operadores | Sí |

Las comprobaciones de menús usan un jugador simulado, así que el resultado es el mismo con o sin jugadores conectados.

## ServerControl

Ruta: `/zn servercontrol`.
Controla secuencias automáticas de apagado y reinicio del servidor con transmisiones de cuenta regresiva.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn servercontrol` | Ninguno | Abre el menú de gestión de Server Control para jugadores; la consola imprime el estado. | `zn.admin.owner` | Operadores | Sí |
| `menu` | Ninguno | Abre el menú de Server Control explícitamente. | `zn.admin.owner` | Operadores | No |
| `stop` | `[segundos] [motivo]` | Inicia una cuenta regresiva automática de apagado con avisos globales. | `zn.admin.owner` | Operadores | Sí |
| `restart` | `[segundos] [motivo]` | Inicia una cuenta regresiva automática de reinicio con avisos globales. | `zn.admin.owner` | Operadores | Sí |
| `cancel` | Ninguno | Cancela cualquier cuenta regresiva de apagado o reinicio en curso. | `zn.admin.owner` | Operadores | Sí |
| `status` | Ninguno | Muestra el estado actual y los segundos restantes de la cuenta regresiva. | `zn.admin.owner` | Operadores | Sí |

## MOTD

Ruta: `/zn motd`.
Personaliza las líneas de MOTD, icono y perfiles conmutables en la lista multijugador.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn motd` | Ninguno | Envía la vista previa del MOTD en el chat en consola, o abre el editor para jugadores. | `zn.admin.t3` | Operadores | Sí |
| `preview` | Ninguno | Envía la vista previa renderizada en MiniMessage al chat. | `zn.admin.t3` | Operadores | Sí |
| `edit` / `menu` | Ninguno | Abre el diálogo o menú de configuración del MOTD. | `zn.admin.t3` | Operadores | No |
| `setline` | `<1\|2> <texto>` | Actualiza la línea 1 o línea 2 del MOTD directamente. | `zn.admin.t3` | Operadores | Sí |
| `preset` | `<nombre>` | Conmuta el MOTD activo a un perfil predefinido en la configuración. | `zn.admin.t3` | Operadores | Sí |
| `icon` | `<archivo>` | Cambia el icono del servidor desde `modules/community/motd/icons/`. | `zn.admin.t3` | Operadores | Sí |
| `reload` | Ninguno | Recarga los ajustes y perfiles del MOTD desde `modules/community/motd/config.yml`. | `zn.admin.t3` | Operadores | Sí |

## Jail

Ruta: `/zn jail`.
Sistema de encarcelamiento y moderación para sancionar jugadores conflictivos.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn jail` | Ninguno | Abre el menú de gestión de cárceles para jugadores, o lista celdas en consola. | `zn.admin.t1` | Operadores | Sí |
| `menu` | Ninguno | Abre el diálogo interactivo de cárceles. | `zn.admin.t1` | Operadores | No |
| `list` | Ninguno | Lista todas las ubicaciones de cárceles creadas. | `zn.admin.t1` | Operadores | Sí |
| `set` | `<nombre>` | Crea una nueva celda en la ubicación actual del jugador. | `zn.admin.t1` | Operadores | No |
| `del` | `<nombre>` | Elimina una celda existente. | `zn.admin.t1` | Operadores | Sí |
| `player` | `<jugador> <cárcel> [duración] [motivo]` | Encarcela a un jugador en una celda específica. | `zn.admin.t1` | Operadores | Sí |
| `unjail` | `<jugador>` | Libera a un jugador encarcelado y lo devuelve a su posición previa. | `zn.admin.t1` | Operadores | Sí |
| `jailed` | Ninguno | Lista todos los jugadores encarcelados y su tiempo de condena restante. | `zn.admin.t1` | Operadores | Sí |

## Homes

Ruta: `/zn homes`.
Puntos de teletransporte personales dedicados.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn homes` | Ninguno | Abre el menú explorador de hogares personales. | `zn.homes.use` | Todos | No |
| `menu` | Ninguno | Abre el menú de hogares explícitamente. | `zn.homes.use` | Todos | No |
| `list` | Ninguno | Lista los nombres de todos los hogares fijados por el jugador. | `zn.homes.use` | Todos | No |
| `set` | `[nombre]` | Establece un hogar en la posición actual (nombre por defecto: `home`). | `zn.homes.use` | Todos | No |
| `del` | `[nombre]` | Elimina el hogar indicado (por defecto: `home`). | `zn.homes.use` | Todos | No |
| `tp` | `[nombre]` | Teletransporta al hogar indicado con tiempo de espera configurable (por defecto: `home`). | `zn.homes.use` | Todos | No |
| `tp` | `<jugador> <hogar>` | Visita un hogar que otro jugador hizo público. También en el menú de hogares: **Visitar hogares públicos**. | `zn.homes.use` | Todos | No |
| `rename` | `<antiguo> <nuevo>` | Renombra un hogar existente. | `zn.homes.use` | Todos | No |
| `public` | `<nombre> <true\|false>` | Conmuta el acceso público a un hogar propio. | `zn.homes.use` | Todos | No |
| `player` | `<objetivo>` | Lista los hogares fijados por otro jugador. | `zn.homes.admin` | Operadores | Sí |

## Warps

Ruta: `/zn warps`.
Destinos públicos y de administración configurables.

| Acción | Sintaxis | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|---|
| `/zn warps` | Ninguno | Abre el menú explorador interactivo de warps. | `zn.warps.use` | Todos | No |
| `menu` | Ninguno | Abre el explorador de warps explícitamente. | `zn.warps.use` | Todos | No |
| `list` | Ninguno | Lista todos los warps accesibles. | `zn.warps.use` | Todos | Sí |
| `tp` | `<nombre>` | Teletransporta al destino del warp indicado con tiempo de espera configurable. | `zn.warps.use` / `zn.warps.<nombre>` | Todos | No |
| `info` | `<nombre>` | Muestra coordenadas y mundo del destino del warp. | `zn.warps.use` | Todos | Sí |
| `set` | `<nombre>` | Establece un nuevo warp en la ubicación del jugador. | `zn.warps.admin` | Operadores | No |
| `del` | `<nombre>` | Elimina un warp existente. | `zn.warps.admin` | Operadores | Sí |
| `rename` | `<antiguo> <nuevo>` | Renombra un warp existente. | `zn.warps.admin` | Operadores | Sí |
| `holograms` | `[on\|off]` | Muestra o cambia los nombres flotantes sobre warps y spawns (`holograms.enabled`). | `zn.warps.admin` | Operadores | Sí |

## Join

Ruta: `/zn join`. Desde consola, cualquier ejecución muestra el conteo de jugadores únicos.

| Subcomando | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|
| Ninguno / `menu` | Abre el diálogo de ajustes de entrada para jugadores, o muestra el conteo único en consola. | `zn.admin` | Operadores | Sí |
| `stats` / `unique` | Muestra el total de jugadores únicos registrados al entrar. | `zn.admin` | Operadores | Sí |
| `test` | Previsualiza el flujo de entrada configurado sobre ti mismo. | `zn.admin` | Operadores | No |

## Updater

Ruta: `/zn updater`. Desde consola, cualquier ejecución inicia una comprobación de actualizaciones.

| Subcomando | Descripción | Permiso | Por defecto | Consola |
|---|---|---|---|---|
| Ninguno / `menu` | Abre el diálogo del actualizador para jugadores, o inicia una comprobación en consola. | `zn.admin` | Operadores | Sí |
| `check` | Inicia una comprobación de actualizaciones inmediatamente. | `zn.admin` | Operadores | Sí |

## Registro Completo de Permisos Granulares

Además de los nodos listados en las tablas por comando, el código declara o comprueba los siguientes permisos:

| Grupo | Permiso | Por defecto |
|---|---|---|
| Niveles Admin y Núcleo | `zn.admin` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.t1` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.t2` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.t3` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.owner` | Operadores |
| Niveles Admin y Núcleo | `zn.screens.admin` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.custom` | Nadie (desactivado) |
| Niveles Admin y Núcleo | `zn.admin.reload` | Operadores |
| Niveles Admin y Núcleo | `zn.admin.integrations` | Operadores |
| Niveles Admin y Núcleo | `zn.debug` | Operadores |
| Auth y AntiBot | `zn.data.admin` | Operadores |
| Auth y AntiBot | `zn.auth.player` | Todos |
| Auth y AntiBot | `zn.auth.admin` | Operadores |
| Auth y AntiBot | `zn.antibot.admin` | Operadores |
| Auth y AntiBot | `zn.antibot` | Operadores (nodo alias) |
| Chat | `zn.chat.toggle` | Todos |
| Chat | `zn.chat.shout` | Operadores |
| Chat | `zn.chat.admin.clear` | Operadores |
| Chat | `zn.chat.admin.mute` | Operadores |
| Chat | `zn.chat.color` | Operadores |
| Chat | `zn.chat.minimessage` | Operadores |
| Chat | `zn.chat.bypass.cooldown` | Operadores |
| Chat | `zn.chat.bypass.mute` | Operadores |
| Chat | `zn.chat.bypass.clear` | Operadores |
| Chat | `zn.chat.group.admin` | No indicado |
| Chat | `zn.chat.group.mod` | No indicado |
| Chat | `zn.chat.group.vip` | No indicado |
| Clanes, Homes y Warps | `zn.clans.player` | Todos |
| Clanes, Homes y Warps | `zn.homes.use` | Todos |
| Clanes, Homes y Warps | `zn.homes.set` | Todos |
| Clanes, Homes y Warps | `zn.homes.delete` | Todos |
| Clanes, Homes y Warps | `zn.homes.rename` | Todos |
| Clanes, Homes y Warps | `zn.homes.public` | Todos |
| Clanes, Homes y Warps | `zn.homes.bypass.cooldown` | Operadores |
| Clanes, Homes y Warps | `zn.homes.bypass.warmup` | Operadores |
| Clanes, Homes y Warps | `zn.homes.bypass.limit` | Operadores |
| Clanes, Homes y Warps | `zn.homes.limit.unlimited` | Operadores |
| Clanes, Homes y Warps | `zn.homes.admin` | Operadores |
| Clanes, Homes y Warps | `zn.warps.use` | Todos |
| Clanes, Homes y Warps | `zn.warps.admin` | Operadores |
| Clanes, Homes y Warps | `zn.warps.bypass.warmup` | Operadores |
| Inventario e ItemEdit | `zn.inventory.see` | Operadores |
| Inventario e ItemEdit | `zn.inventory.give` | Operadores |
| Inventario e ItemEdit | `zn.inventory.clear` | Operadores |
| Inventario e ItemEdit | `zn.inventory.clone` | Operadores |
| Inventario e ItemEdit | `zn.inventory.rollback` | Operadores |
| Inventario e ItemEdit | `zn.inventory.admin` | Operadores |
| Inventario e ItemEdit | `zn.itemedit.admin` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.admin` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.mod` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.heal` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.feed` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.fly` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.god` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.workbench` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.enderchest` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.disposal` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.hat` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.rtp` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.bypass.cooldown` | Operadores |
| Toolkit y Módulos Admin | `zn.toolkit.bypass.warmup` | Operadores |
| Toolkit y Módulos Admin | `zn.jail.admin` | Operadores |
| Toolkit y Módulos Admin | `zn.kit.admin` | Operadores |
| Toolkit y Módulos Admin | `zn.motd.admin` | Operadores |
| Toolkit y Módulos Admin | `zn.servercontrol.admin` | Operadores |
| Economía, Tab y Social | `zn.economy.balance` | Todos |
| Economía, Tab y Social | `zn.economy.balance.others` | Operadores |
| Economía, Tab y Social | `zn.economy.pay` | Todos |
| Economía, Tab y Social | `zn.economy.baltop` | Todos |
| Economía, Tab y Social | `zn.economy.admin` | Operadores |
| Economía, Tab y Social | `zn.tab.sidebar` | Todos |
| Economía, Tab y Social | `zn.toolkit.afk.exempt` | Operadores |
| Economía, Tab y Social | `zn.trade` | Todos |
| Economía, Tab y Social | `zn.trade.admin` | Operadores |
