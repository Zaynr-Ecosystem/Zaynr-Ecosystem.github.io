# Módulos

Zelly's Nexus es modular: cada función es un módulo que puede activarse o desactivarse
de forma independiente, y a todos los módulos se accede estrictamente mediante `/zn <module> <action>`.

- **La lista de módulos.** 21 módulos viven en sus carpetas individuales (`modules/<group>/<module>/config.yml`): `auth`, `antibot`, `toolkit`, `ban`, `join`, `chat`, `inventory`, `clans`, `itemedit`, `kits`, `tab`, `integrations`, `updater`, `debug`, `servercontrol`, `motd`, `jail`, `homes`, `warps`, `economy` y `trades` (una instalación nueva activa todos los módulos; `/zn recommended modules` activa `auth`, `antibot`, `ban`, `inventory`, `clans`, `itemedit`, `toolkit`, `homes`, `warps` e `integrations` (nunca `motd`, `tab`, `join` ni `chat`, que cambian lo que ven los jugadores), y un módulo suelto se cambia en `/zn config`).
- **Dónde se guarda la configuración.** La configuración global está en `config.yml`; la
  configuración por módulo reside en su propia carpeta `modules/<group>/<module>/config.yml` en la
  carpeta de datos del plugin. Las plantillas de los 21 módulos vienen en el jar y se
  copian automáticamente en el primer arranque cuando faltan.
- **Los interruptores se aplican al momento.** Cambiar un valor `enabled` en `/zn config` activa o desactiva el
  módulo sin reiniciar; si editas el archivo a mano, ejecuta `/zn reload`.
- **Informe de arranque.** Al activarse, el plugin carga los módulos en una secuencia
  ordenada. Cada módulo termina en LOADED, DISABLED o FAILED, y el informe de arranque
  imprime las integraciones detectadas, el estado de cada módulo y un resumen de una línea.
- **Rutas.** A cada módulo se accede estrictamente como `/zn <module>` sin alias cortos (`auth`, `antibot`, `toolkit`, `chat`, `inventory`, `clans`, `itemedit`, `tab`, `integrations`, `updater`, `debug`, `servercontrol`, `motd`, `jail`, `homes`, `warps`, además de `/zn ban` que enruta las acciones del módulo ban en toolkit). Todos los comandos viven estrictamente bajo `/zn`.
- **Orden en el menú.** El menú de usuario lista los módulos en un orden fijo con insignias
  dinámicas y comprobación de permisos. Todas las pantallas se visualizan como
  Paper Dialogs o formularios de Floodgate (enviando `cmd.dialogs_unavailable` para
  remitir a los comandos `/zn` si no hay diálogos disponibles; las vistas de cofre existen
  únicamente para `/zn inventory see` y `/zn inventory endersee`).
- **Barrera de inicio de sesión.** Mientras el módulo auth está cargado, los jugadores
  sin autenticar no pueden moverse, romper ni colocar bloques, interactuar, usar el
  chat, soltar ni recoger objetos, recibir daño ni hacer clic en inventarios, ni
  ejecutar ningún comando excepto `/zn`, `/zn menu`,
  `/zn help`, `/zn auth` y `allowed-commands`. Si el módulo auth falla
  al cargar, se rechazan las entradas hasta el siguiente reinicio.
- **Traducciones.** `language` acepta `en` o `es`; las claves que faltan recurren al
  inglés, y un idioma que no se carga recurre por completo al inglés.
- **API pública.** El plugin registra `NexusApi` como servicio de Bukkit, y expone la
  versión, el idioma, el estado de los diálogos y el registro de entradas de menú y
  subcomandos personalizados para otros plugins.

## Módulos por grupo

Los módulos se muestran en cinco grupos en todas partes: la lista de arranque en consola, `/zn modules`, los menús, el editor de configuración y las carpetas del disco. Cada grupo es una carpeta bajo `modules/` (ajustes) y `data/` (datos).

<!-- zp-groups:start -->

### Cuentas y seguridad

Carpeta: `modules/accounts/` (configuración), `data/accounts/` (datos).

| Módulo | Qué hace |
|---|---|
| [`auth`](modules/auth.md) | Haz que los jugadores se registren e inicien sesión con contraseña antes de jugar, y permíteles recuperar una cuenta perdida. |
| [`antibot`](modules/antibot.md) | Frena las avalanchas de conexiones: vigila los ingresos por IP, activa el modo pánico y mantén una lista de direcciones bloqueadas. |
| [`ban`](modules/ban.md) | Banea, banea temporalmente, suspende o expulsa jugadores e IP, con una pantalla clara para el sancionado y un registro de auditoría. |
| [`jail`](modules/jail.md) | Envía jugadores a una celda con nombre durante un tiempo y libéralos de vuelta donde estaban. |

### Comunidad y chat

Carpeta: `modules/community/` (configuración), `data/community/` (datos).

| Módulo | Qué hace |
|---|---|
| [`chat`](modules/chat.md) | Gestiona el chat del servidor: canales local y global, formatos por grupo, menciones, filtros de spam y anuncios programados. |
| [`join`](modules/join.md) | Elige qué ven y oyen los jugadores cuando alguien entra, sale o llega por primera vez. |
| [`clans`](modules/clans.md) | Permite que los jugadores formen clanes con invitaciones, rangos, bases, alianzas, rivalidades y guerras. |
| [`tab`](modules/tab.md) | Diseña la lista de jugadores: cabecera, pie, formatos de nombre por grupo, ping, TPS y número de jugadores. |
| [`motd`](modules/motd.md) | Define el mensaje de dos líneas y el icono de la lista de servidores, y cambia entre ajustes guardados. |

### Viajes y economía

Carpeta: `modules/travel/` (configuración), `data/travel/` (datos).

| Módulo | Qué hace |
|---|---|
| [`homes`](modules/homes.md) | Da a cada jugador hogares con nombre a los que teletransportarse, con límite, espera y enfriamiento que tú defines. |
| [`warps`](modules/warps.md) | Crea destinos de todo el servidor a los que los jugadores pueden teletransportarse, con permiso opcional. |
| [`toolkit`](modules/toolkit.md) | Usa los comandos diarios del servidor para teletransporte, curación, vuelo, hora, clima, kits y moderación. |
| [`economy`](modules/economy.md) | Gestiona los saldos de los jugadores con pagos, mayores saldos, ajustes del staff y proveedor de economía de Vault para tiendas. |
| [`trades`](modules/trades.md) | Permite a dos jugadores intercambiar objetos y dinero en un paso seguro; ambos confirman o no cambia nada. |

### Objetos y kits

Carpeta: `modules/items/` (configuración), `data/items/` (datos).

| Módulo | Qué hace |
|---|---|
| [`kits`](modules/kits.md) | Construye kits de objetos en un diálogo y deja que los jugadores los reclamen, con espera, precio y reglas de primera entrada. |
| [`itemedit`](modules/itemedit.md) | Edita el objeto de tu mano: nombre, descripción, encantamientos, atributos y banderas, y guarda objetos para después. |

### Administración y herramientas

Carpeta: `modules/admin/` (configuración), `data/admin/` (datos).

| Módulo | Qué hace |
|---|---|
| [`inventory`](modules/inventory.md) | Mira, edita, vacía o copia el inventario y el cofre de ender de un jugador, y restaura lo que tenía al morir. |
| [`servercontrol`](modules/servercontrol.md) | Apaga o reinicia el servidor con cuenta atrás, anuncios y un mensaje de expulsión propio. |
| [`integrations`](modules/integrations.md) | Mira qué plugins compañeros encontró Nexus en el servidor y consulta sus datos de un jugador. |
| [`updater`](modules/updater.md) | Averigua si existe una versión más nueva del plugin, al arrancar o cuando lo pidas. |
| [`debug`](modules/debug.md) | Comprueba que el plugin funciona: ejecuta los diagnósticos incluidos y lee los informes con fecha. |

<!-- zp-groups:end -->

## auth

Ruta `/zn auth`; orden en el menú 10; activado por defecto.

- Registro, inicio y cierre de sesión con límites configurables de longitud de contraseña.
- Memoria de sesión, TOTP, PIN y códigos de recuperación.
- Una barrera de inicio de sesión para jugadores sin autenticar con las restricciones
  indicadas arriba.
- Verificación de cuentas premium de Mojang con tiempo de espera y caché.
- Herramientas administrativas de cuentas: eliminar cuenta, marcar
  premium/passwordonly/autodetect, registros de auth, purga e inicio de sesión forzado.
- Las credenciales se ocultan en el registro del servidor.

Comandos bajo `/zn auth`: `register`, `login`, `logout`,
`setpassword`, `changepassword`, `recovery`, `totp`, `pin`,
`unregister`, `remember`, `form`, `menu`, `delacc`,
`premium`, `passwordonly`, `autodetect`, `getlogs`, `admin` y `antibot`.

Permisos: `zn.auth.player` (todos), `zn.auth.admin` (operadores).
Almacenamiento: `modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/accounts/auth/auth_locations.yml`.
Ver también: [Auth y cuentas Bedrock](auth.md) y [detalle del módulo](modules/auth.md).

## antibot

Ruta `/zn antibot`; activado por defecto. Sin entrada en el menú raíz; su
menú se abre desde el comando.

- Limitación de la tasa de conexiones por dirección dentro de una ventana de tiempo.
- Modo pánico que bloquea toda conexión nueva, una lista de direcciones bloqueadas y un
  informe de estado.
- Una comprobación de permiso de staff para cada acción.

Comandos bajo `/zn antibot`: `menu`, `status`, `panic <on|off>`, `list`,
`add`/`block <address>`, `remove`/`unblock <address>`.

Permisos: `zn.antibot.admin` (operadores); el nodo alias `zn.antibot` lo concede.
Almacenamiento: `modules/accounts/antibot/config.yml`, `data/accounts/antibot/antibot.yml`.

## toolkit

Ruta `/zn toolkit`; orden en el menú 30; activado por defecto.

- Registra seis dominios de comandos: teletransporte, jugador, servidor, moderación,
  kits y objetos, más sus listeners y su almacén de datos.
- Guarda homes, warps, spawn, cárceles, kits, correo, datos de último acceso y apodos en
  archivos YAML.
- El rango de teletransporte aleatorio se puede cambiar en tiempo de ejecución con
  `/zn settpr`.

La lista completa de comandos está en la página [Comandos](commands.md).

Permisos: por acción `zn.<domain>.<action>` (dominios: teleport, player, server,
moderation, kit, items), también aceptado como `zn.toolkit.<action>`; `zn.admin` y
`zn.toolkit.admin` conceden todas las acciones, y se aceptan varios nodos alias.
Almacenamiento: `modules/travel/toolkit/config.yml`, `data/travel/toolkit/{spawn,mail,lastseen,nicknames}.yml` (más almacenes en módulos `homes`, `warps` y `jail`).

## ban

activado por defecto; sin ruta de comando propia: las acciones de ban, ban por IP,
expulsión, suspensión y retirada de la suspensión del toolkit se ejecutan sobre él.

- Bans permanentes, temporales y por IP, además de suspensiones, con una pantalla de
  rechazo de inicio de sesión para jugadores baneados o suspendidos y una pantalla de
  expulsión; mira [Pantallas de desconexión](commands.md#pantallas-de-desconexion)
  (el nombre del servidor está en `modules/accounts/ban/config.yml`).
- Las suspensiones usan `default-suspend-duration` cuando no se indica ninguna duración;
  `/zn suspend` sin motivo abre el diálogo de suspensión para el staff en línea.
- Las acciones de ban se registran en `ban-audit.yml`.
- Con `enabled: false` en `modules/accounts/ban/config.yml`, esas acciones responden que el módulo está
  desactivado.

Comandos: ninguno propio; las acciones están en el toolkit (`/zn toolkit` o `/zn <acción>`:
`ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`).

Permisos: los nodos del toolkit `zn.moderation.*`.
Almacenamiento: `modules/accounts/ban/config.yml`, `data/accounts/ban/ban-audit.yml`.

## join

Activado por defecto; ruta `/zn join` (`zn.admin`): reacciona a las entradas, primeras entradas y
salidas, y expone `menu`, `stats` y `test`.

- Cuatro canales independientes: mensajes de chat, títulos de pantalla, líneas de barra
  de acción y sonidos, cada uno con variantes pública (todos) y privada (el jugador).
- Cada entrada establece una prioridad y puede llevar un permiso opcional, de modo que
  distintos grupos pueden recibir mensajes distintos.
- Las primeras entradas se detectan automáticamente; los títulos comparten los tiempos
  de `title-fade` a menos que una entrada los sobrescriba.
- Marcadores: `<player>`, `<displayname>`, `<world>`, `<online>` y `<uniquejoins>` (el
  contador que se guarda en `join-stats.yml`).

Comandos: ninguno.

Permisos: ninguno propio; los valores de `permission` por entrada son opcionales y los
define el servidor.
Almacenamiento: `modules/community/join/config.yml`, `data/community/join/join-stats.yml`.

## chat

Ruta `/zn chat`; orden en el menú 40; activado por defecto; apágalo en `/zn config`.

- Canales locales y globales: un prefijo de shout envía a todo el servidor, un radio
  local limita el resto; activación del shout y ocultación del chat por jugador.
- Formatos MiniMessage para el chat local y global con anulaciones por grupo (admin,
  mod, vip) elegidas por prioridad y permiso.
- Tooltips al pasar el cursor y acciones de clic en los nombres de los jugadores.
- Marcadores interactivos: `[item]`/`[i]`, `[inv]` y `[ender]`.
- Menciones a jugadores con un sonido opcional y notificación en la barra de acción.
- Moderación: enfriamiento con permiso de omisión, anti-duplicados, anti-mayúsculas y un
  filtro de palabrotas con palabras bloqueadas.
- Anuncios programados, desactivados por defecto.

Comandos: `/zn chat` (menú), `/zn chat shout`, `/zn chat toggle`.

Permisos: `zn.chat.shout`, `zn.chat.admin.clear`, `zn.chat.admin.mute`,
`zn.chat.color`, `zn.chat.minimessage`, `zn.chat.bypass.cooldown`,
`zn.chat.bypass.mute` y `zn.chat.bypass.clear` (operadores); `zn.chat.toggle` (todos).
Almacenamiento: ninguno; el estado de toggle y mute se mantiene en memoria.

## inventory

Ruta `/zn inventory`; orden en el menú 50; activado por defecto.

- Inspección en vivo del inventario y el cofre de ender de otro jugador, con un modo de
  modificación opcional.
- Equivalentes de clear, clone y give, incluidos los del cofre de ender, un comando de
  reversión que restaura una instantánea de muerte y una purga de instantáneas de muerte
  de jugadores desconectados.
- Las instantáneas de muerte se capturan mediante un listener de muerte.

Comandos bajo `/zn inventory`: `menu`, `see`, `endersee`, `clear`,
`enderclear`, `clone`, `enderclone`, `give`, `endergive`, `rollback`, `reload`.

Permisos: `zn.inventory.see`, `zn.inventory.clear`, `zn.inventory.clone`,
`zn.inventory.give`, `zn.inventory.rollback`, `zn.inventory.admin` (operadores).
Almacenamiento: las instantáneas se guardan en disco en la carpeta de datos del plugin.

## clans

Ruta `/zn clans`; orden en el menú 60; activado por defecto.

- Creación y ciclo de vida del clan: disolución, invitación, aceptación, expulsión,
  salida, cambio de nombre, descripción, rangos, home y home-set.
- Diplomacia: aliados, rivales, rivalidades y fuego amigo (personal,
  de clan y global).
- Herramientas de comunidad: boletín, estadísticas, lista de miembros, lista, consulta,
  reagrupación, silenciar y quitar silencio, bajas, más eliminados, coordenadas,
  signos vitales, perfil, ayuda y menú.

Comandos: 39 acciones, todas solo para jugadores; la lista completa está en la página
[Comandos](commands.md).

Permisos: `zn.clans.player` (todos); las acciones administrativas (`verify`, `ban`,
`unban`, `globalff`) además requieren `zn.admin`.
Almacenamiento: `modules/community/clans/config.yml`, `data/community/clans/clans.yml`.

## kits

Ruta `/zn kits`; activado por defecto.

- Los administradores construyen kits en un constructor de seis páginas (Inicio con un preset o tu inventario, Armadura con adorno y color de cuero, Objetos, Encantamientos, Reglas, Revisión) en diálogos vanilla, formularios Bedrock y el renderizador de Zaynr Client.
- Los jugadores ven cada kit con sus objetos, precio, marca de una sola vez y estado listo o en espera, y pulsan para reclamarlo.
- Reglas por kit: espera, precio (necesita el módulo `economy`), una sola vez, entregar en la primera entrada.
- Por defecto los encantamientos se quedan en el máximo de vanilla y solo van en objetos válidos; dos opciones de `modules/items/kits/config.yml` lo relajan.

Comandos: `/zn kit`, `/zn kits`, `/zn showkit`, `/zn createkit`, `/zn editkit`, `/zn delkit`, `/zn kitreset` (consulta [Comandos](commands.md)).
Permisos: `zn.kit.<name>` para reclamar, `zn.kit.admin` (operadores) para crear, editar y entregar.
Almacenamiento: `modules/items/kits/config.yml`, `data/items/kits/kits.yml`.

## itemedit

Ruta `/zn itemedit`; orden en el menú 70; activado por defecto.

- Edita el objeto de la mano principal: renombrado, líneas de lore, encantamientos,
  marca de irrompible, modificadores de atributos, custom model data y flags del objeto.
- Muestra información del objeto, incluidas sus etiquetas de datos (`namespace:key = value`), importa datos de objetos en Base64, guarda objetos
  bajo claves y gestiona objetos de servidor.
- Se abre un editor basado en diálogos cuando los diálogos están activados.

Comandos bajo `/zn itemedit`: `menu`, `rename`, `lore`, `enchant`, `unbreakable`,
`attribute`, `custommodeldata`, `flags`, `amount`, `damage`, `maxdurability`, `maxstacksize`, `glow`, `rarity`, `itemmodel`, `hidetooltip`, `color`, `skullowner`, `repaircost`, `info`, `import`, `storage`, `serveritem`. Cada propiedad acepta `reset` para volver al valor del objeto cuando lo tiene.

Permisos: `zn.itemedit.admin` (operadores); el nodo alias `zellysnexus.itemedit` lo
concede.
Almacenamiento: `modules/items/itemedit/config.yml`, `data/items/itemedit/items.yml`.

## tab

Ruta `/zn tab`; orden en el menú 80; activado por defecto; apágalo en `/zn config`.

- Renderiza el encabezado y el pie de la tab list y fija el nombre del jugador en la
  lista.
- Activación por jugador, información y una recarga de la tab list para todos los
  jugadores en línea.

Comandos: `menu`, `info`, `reload`, `toggle`.

Permisos: `menu`, `info` y `toggle` no requieren permiso; `reload` requiere
`zn.admin.reload` (operadores).
Almacenamiento: ninguno.

## integrations

Ruta `/zn integrations`; orden en el menú 90; activado por defecto (`enabled: true` en `modules/admin/integrations/config.yml`); `/zn recommended modules` lo vuelve a activar si lo apagaste.

- Informa de si se encontraron plugins conocidos al arrancar: PlaceholderAPI, LuckPerms,
  Geyser-Spigot, Floodgate y BlockProt o BlockProtReloaded.
- Busca el grupo principal y el prefijo de un jugador en LuckPerms, e informa de si un
  jugador entró a través de Floodgate.

Comandos: `menu`, `perms <player>`, `bedrock <player>`.

Permisos: `zn.admin.integrations` (operadores).
Almacenamiento: ninguno; se configura en `modules/admin/integrations/config.yml`.

## updater

Ruta `/zn updater` (permiso `zn.admin`); activado por defecto (`enabled: true` en `modules/admin/updater/config.yml`). comprueba el repositorio de GitHub al arrancar si `check-on-boot` es `true`, o bajo demanda mediante `/zn updater check`.

Comprueba de forma asíncrona el repositorio de GitHub en busca de una etiqueta más
nueva al arrancar y registra uno de tres mensajes traducidos: actualización disponible
(con versión y URL), al día o comprobación fallida.

## debug

Ruta `/zn debug`; orden en el menú 100; activado por defecto (cámbialo
con `enabled: true` en `modules/admin/debug/config.yml` y reinicia).

- Ejecuta autopruebas de un área o de todas las áreas e informa de líneas de aprobado o
  fallido con un resumen; cada área tiene un tiempo límite de 10 segundos.
- Las 16 áreas son: environment, configuration, translation, persistence, storage,
  listeners, commands_permissions, user_interface, utilities, player_simulation, auth,
  clans, files, toolkit, threads y world.
- Escribe un informe con fecha en la carpeta de datos del plugin, bajo `debug/`.

Comandos: `/zn debug [area]`, `/zn debug menu`.

Permisos: `zn.debug` (operadores).
Almacenamiento: `logs/debug/debug-<date>.log`.

## servercontrol

Ruta `/zn servercontrol`; orden en el menú 80; activado por defecto.

- Apagado y reinicio ordenado del servidor con temporizadores y cuentas regresivas configurables.
- Difusión multicanal de avisos en chat, título en pantalla, barra de acción y barra de jefe (bossbar).
- Sus propias [pantallas de desconexión](commands.md#pantallas-de-desconexion) `stop` y `restart`.
- Al reiniciar, lanza `restart-script` tras el apagado (sin ningún script, el servidor solo se detiene).
Comandos: `/zn servercontrol [menu]`, `stop [segundos] [motivo]`, `restart [segundos] [motivo]`, `cancel`, `status`.

Permisos: `zn.admin.owner` (hereda `zn.servercontrol.admin`).
Almacenamiento: `modules/admin/servercontrol/config.yml`.

## motd

Ruta `/zn motd`; orden en el menú 90; activado por defecto.

- Gestor del mensaje del día (MOTD) en la lista de servidores con 2 líneas configurables con MiniMessage y códigos de color clásicos.
- Gestor dinámico del icono del servidor (64x64 PNG) en `modules/community/motd/icons/server-icon.png`.
- Perfiles preconfigurados conmutables para eventos, mantenimiento, festividades y juego normal.
- Vista previa en tiempo real en el chat y editor mediante diálogo visual.

Comandos: `/zn motd [preview]`, `edit`, `menu`, `setline <1|2> <texto>`, `preset <nombre>`, `icon <archivo>`, `reload`.

Permisos: `zn.admin.t3` (hereda `zn.motd.admin`).
Almacenamiento: `modules/community/motd/config.yml`, `modules/community/motd/icons/`.

## jail

Ruta `/zn jail`; orden en el menú 75; activado por defecto.

- Sistema disciplinario de encarcelamiento con soporte para múltiples celdas con nombres propios.
- Duración configurable de las condenas (ej. `15m`, `1h`, `1d`) con liberación automática al expirar el tiempo.
- Lista configurable de comandos bloqueados y silenciamiento de chat para reclusos.
- Retorno automático a las coordenadas previas al arresto tras cumplir la sanción.

Comandos: `/zn jail [menu]`, `list`, `set <nombre>`, `del <nombre>`, `player <jugador> <celda> [duración] [motivo]`, `unjail <jugador>`, `jailed`.

Permisos: `zn.admin.t1` (hereda `zn.jail.admin`).
Almacenamiento: `modules/accounts/jail/config.yml`, `data/accounts/jail/jails.yml`, `data/accounts/jail/jailed-players.yml`.

## homes

Ruta `/zn homes`; orden en el menú 35; activado por defecto.

- Sistema de hogares personales con nombres personalizados, límite base (3 por jugador) y niveles por permisos.
- Tiempo de preparación (warmup) con cancelación por movimiento o recepción de daño.
- Temporizador de enfriamiento (cooldown) entre teletransportes.
- Panel administrativo de inspección: consultar hogares de otros jugadores con `player <jugador>`.

Comandos: `/zn homes [menu]`, `list`, `set [nombre]`, `del [nombre]`, `tp [nombre]`, `rename <anterior> <nuevo>`, `public <nombre> <true|false>`, `player <objetivo>`.

Permisos: `zn.homes.use` (todos), `zn.homes.admin` (inspección con `player <objetivo>`).
Almacenamiento: `modules/travel/homes/config.yml`, `homes.yml`.

## warps

Ruta `/zn warps`; orden en el menú 36; activado por defecto.

- Puntos de teletransporte públicos y de staff con coordenadas, orientación visual y mundo de destino.
- Tiempo de preparación con cancelación por movimiento o daño.
- Permisos granulares opcionales por cada punto de teletransporte (`zn.warps.<nombre>`).
- Navegador visual interactivo e información detallada de cada warp.

Comandos: `/zn warps [menu]`, `list`, `set <nombre>`, `del <nombre>`, `tp <nombre>`, `info <nombre>`, `rename <anterior> <nuevo>`.

Permisos: `zn.warps.use` (todos), `zn.warps.admin` (operadores).
Almacenamiento: `modules/travel/warps/config.yml`, `warps.yml`.

## economy

Ruta `/zn economy`; activado por defecto.

- Saldos, pagos, mayores saldos y ajustes del staff.
- Registra el proveedor de economía de Vault cuando Vault está instalado.

Comandos: `/zn balance [jugador]`, `/zn pay <jugador> <cantidad>`, `/zn paytoggle [on|off]`, `/zn baltop [página]`, `/zn eco <give|take|set> <jugador> <cantidad>`, `/zn economy`.

Permisos: `zn.economy.balance`, `zn.economy.pay`, `zn.economy.baltop` (todos), `zn.economy.balance.others`, `zn.economy.admin` (operadores).
Almacenamiento: `modules/travel/economy/config.yml`, `balances.yml`.

## trades

Ruta `/zn trade`; activado por defecto.

- Intercambios de objetos y dinero entre jugadores: las dos ofertas en una pantalla, Listo y Confirmar por ambos, cambio de todo o nada, cancelación por desconexión, daño, teletransporte, distancia o tiempo.
- Registro en `logs/trades.log`. Detalles: [Intercambios](modules/trades.md).

Comandos: `/zn trade <jugador>`, `accept`, `deny`, `cancel`, `toggle`, `menu`, `add [cantidad]`, `remove [all]`, `money <cantidad>`, `ready [off]`, `confirm`, `log`.

Permisos: `zn.trade` (todos), `zn.trade.admin` (operadores).
Almacenamiento: `modules/travel/trades/config.yml`, `logs/trades.log`.
