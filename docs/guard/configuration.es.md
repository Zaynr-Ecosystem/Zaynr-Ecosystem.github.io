# Configuración

Zelly's Guard utiliza una arquitectura totalmente modular. Los ajustes globales residen en `config.yml`, mientras que cada uno de sus 14 módulos funcionales posee un archivo de configuración propio en `modules/<grupo>/<módulo>/config.yml`. Las reglas y perfiles de mundos se gestionan desde `modules/world/worlds/config.yml`. Los archivos se combinan automáticamente al iniciar y se recargan con `/zg reload`. Los interruptores de activación surten efecto tras reiniciar el servidor. El hub de usuario es accesible con `/zg user`, la administración con `/zg admin`, y la configuración recomendada se aplica con `/zg recommended`.

## Control desde la consola

Léelo antes de necesitarlo: si un ajuste bloquea a los jugadores o deja a todos fuera, la consola puede arreglarlo sin menús y sin jugadores conectados.

| Comando | Qué hace |
|---|---|
| `/zg config modules` | Lista los módulos con interruptor y si están activados |
| `/zg config disable <módulo>` | Desactiva un módulo al momento |
| `/zg config enable <módulo>` | Activa un módulo al momento |
| `/zg config get <módulo> [ajuste]` | Muestra un ajuste, o todos |
| `/zg config set <módulo> <ajuste> <valor>` | Cambia un ajuste y lo aplica |

Usa `core` como módulo para los ajustes de `config.yml`. Ejemplo, cuando la lista de bloques restringidos impide construir: `zg config disable blacklist`.

`database` no tiene interruptor: el almacenamiento siempre está activo y `storage.type` elige el motor. `updater` empieza desactivado; cambiarlo requiere un reinicio completo del servidor. Las contraseñas se muestran como puntos. Un valor debe ser del mismo tipo que el actual y respetar los límites del menú de ajustes.

Los jugadores con permiso de administración pueden usar los mismos comandos. `console_control` limita solo la consola. Cada cambio responde con una línea y el valor nuevo se guarda en el archivo del módulo.

Cada menú de módulo tiene además **¿Qué es esto?**, que explica el módulo, su comando y un ejemplo; `/zg help <módulo>` escribe el mismo texto.

## config.yml

### General

| Clave | Por defecto | Notas |
|---|---|---|
| `config-version` | `3` | Versión del esquema de configuración; se actualiza sola |
| `language_file` | `es` | Código del idioma activo (`en`, `es` o cualquier `lang/translations_<código>.yml` que añadas); se elige de la lista en Centro de administración > Idiomas o en los ajustes |
| `fallback_string` | `Unknown translation` | Texto cuando falta una traducción |
| `replace_translations` | `true` | Al actualizar, añade textos nuevos y refresca los no editados, conservando los editados |
| `dialog_max_row_width` | `600` | Fila de botones más ancha en los diálogos vanilla, en píxeles (de 300 a 1000). Los botones crecen según su texto hasta ese límite; 600 cabe con Escala de GUI 3 en 1920x1080, usa 460 con Escala 4 |
| `use-menus` | `true` | El `/zg` a secas abre el menú de usuario. En `false` muestra la ayuda; `/zg menu` y `/zg admin` siguen abriendo menús y todo sigue siendo un comando |
| `bedrock_forms` | `true` | Los jugadores de Bedrock ven formularios nativos de Floodgate |
| `setup_notice` | `true` | Los administradores ven el aviso inicial hasta aplicar la configuración recomendada o desactivar la clave |
| `apply_recommended_on_start` | `false` | Aplica `recommended all` en el siguiente arranque y vuelve a `false` |
| `admin_tiers.enabled` | `false` | Separa las capacidades de administración por nivel. En `false`, `zguard.admin` concede todas |
| `blockprot_recommendation` | `true` | Muestra la recomendación de instalar BlockProt Reloaded cuando falta. Nunca controla el enlace cuando está presente |
| `colorblind_default` | `false` | Modo daltónico por defecto |
| `console_control` | `full` | Lo que la consola del servidor puede hacer con `/zg config`: `full` (todo), `toggles` (listar, activar, desactivar y leer) u `off` (nada). Los jugadores con permiso de administración no se ven afectados. Ver [Control desde la consola](#control-desde-la-consola) |
| `auto_reload.enabled` | `true` | Observa y recarga automáticamente archivos de configuración editados |
| `auto_reload.check_interval_seconds` | `3` | Intervalo de comprobación en segundos del vigilante de archivos |
| `auto_reload.notify_admins` | `true` | Avisa a los administradores cuando ocurre una recarga automática |
| `logs.keep_days` | `14` | Días que se guardan los archivos diarios de `logs/` (recargas, migraciones); los más antiguos se borran al iniciar |
| `logs.debug` | `false` | Escribe además líneas detalladas en `logs/debug/`. Actívalo solo mientras diagnosticas un problema |
| `backups.keep` | `10` | Carpetas con fecha que se conservan en `backups/` |

Los menús se muestran de forma nativa mediante Paper Dialogs para jugadores Java 26.x (con interfaz opcional de un mod de cliente vía Zelly's Nexus), usando `DialogAfterAction.NONE` con `ClickCallback.UNLIMITED_USES` (con bloqueo idempotente por jugador y acción en acciones destructivas) y cerrando directamente mediante `Audience#closeDialog()` sin invocar `closeInventory()`, y los jugadores de Bedrock reciben formularios nativos de Floodgate cuando Floodgate está instalado y `bedrock_forms` es `true`.

### Menús de diálogo y búsqueda de opciones

Se aplican al momento y se editan en `/zg config` > Ajustes globales. Ajuste recomendado del cliente: Escala de GUI 3.

| Clave | Por defecto | Notas |
|---|---|---|
| `dialog.sprites` | `true` | Dibujo del objeto delante del texto de cada botón en los menús vanilla (clientes 1.21.9 o más nuevos) |
| `dialog.sprite_min_protocol` | `773` | Los clientes por debajo de este protocolo (según ViaVersion) no ven dibujos; 773 es 1.21.9 |
| `dialog.button_width` | `220` | Ancho de los botones, de 150 a 300 píxeles. Todos los botones de una pantalla miden igual; una fila nunca supera `dialog_max_row_width` |
| `dialog.fixed_size` | `true` | Todos los diálogos mantienen un solo tamaño (el mismo ancho de fila, dos columnas) para no mover el ratón entre pantallas; el mod de cliente usa siempre una tarjeta de tamaño fijo. Desactívalo para que cada pantalla vanilla se ajuste a su contenido. Se edita en: Centro de administración > Configuración > Ajustes globales |
| `dialog.body_width` | `400` | Ancho del texto sobre los botones, en píxeles |
| `dialog.page_size` | `12` | Entradas por página de las listas, redondeadas para que cada página llena acabe en una fila completa |
| `dialog.text_max_length` | `256` | Máximo de caracteres de un cuadro de texto del editor (un valor guardado más largo siempre se abre) |
| `dialog.text_lines` | `4` | Líneas visibles de los cuadros de listas, lore y mensajes |
| `dialog.colors.on` | `#55FF55` | Color de los interruptores activados |
| `dialog.colors.off` | `#AAAAAA` | Color de los interruptores desactivados |
| `dialog.colors.number` | `#55FFFF` | Color de los números en los botones |
| `dialog.colors.text` | `#FFFF55` | Color de los textos en los botones |
| `config_search.page_size` | `12` | Resultados de búsqueda por página |
| `config_search.min_chars` | `2` | Caracteres necesarios para buscar |
| `config_search.recent_size` | `6` | Opciones cambiadas que se recuerdan por admin hasta reiniciar; 0 lo desactiva |

**Encontrar una opción.** `/zg config` tiene un cuadro de búsqueda: escribe parte de un nombre, clave o descripción (en español o inglés, sin importar las tildes) y pulsa **Buscar**; con el mod de cliente la lista se filtra mientras escribes. **Recientes** muestra las últimas opciones que cambiaste. `/zg config search <texto>` abre los mismos resultados, y la consola escribe líneas `[ZG] módulo.clave = valor`. Las contraseñas de la base de datos se muestran como puntos. Ejemplo: `/zg config search cooldown`.

**Editar.** Los interruptores cambian al pulsarlos. **Editar esta página** cambia los interruptores, números y listas de la página con un solo **Guardar** (en Bedrock aparece un formulario y con el mod, la pantalla vanilla). Los valores largos se ven enteros en la descripción del botón. Cada cambio se aplica al momento, sin `/zg reload`; las pantallas del mod que estén abiertas se redibujan solas, y las vanilla muestran el valor nuevo la próxima vez que se dibujan.

**Diseño.** Las pantallas sin páginas usan una o dos columnas y terminan en Volver (si se abrieron desde otra pantalla) o Cerrar (pantalla de nivel superior). Las pantallas con páginas usan tres columnas con Anterior, Volver o Cerrar, y Siguiente en la última fila; solo la última página puede quedar corta. Los botones van bajo cabeceras de sección (Resumen, Usar, Configuración, Personas y acceso, Mantenimiento); las acciones masivas van primero y las destructivas al final, bajo una cabecera Zona de peligro, en rojo y con confirmación. Los diálogos vanilla no pueden dibujar cabeceras entre botones, así que muestran el mismo orden sin ellas; el mod de cliente sí las dibuja. Escape cierra cualquier pantalla menos una confirmación. Atrás en una página posterior de las pantallas de configuración vuelve a la página anterior; en la primera página sale de la pantalla.

### Aspecto del chat y entrega de mensajes

| Clave | Por defecto | Notas |
|---|---|---|
| `theme.prefix` | `<#8FD3FF>[ZG]</#8FD3FF>` | Prefijo de cada mensaje de chat (MiniMessage); vacío lo oculta |
| `theme.colors.<rol>` | ver el archivo | Color hexadecimal de `text`, `muted`, `success`, `warning`, `error`, `highlight` y `accent` |
| `messages.delivery.kinds.denied` | `actionbar` | Acciones bloqueadas: construir en una parcela, entrar, sin permiso |
| `messages.delivery.kinds.notice` | `actionbar` | Avisos que ocurren solos: bienvenida y despedida de parcela, marca de combate |
| `messages.delivery.kinds.cooldown` | `actionbar` | Esperas y tiempos de recarga |
| `messages.delivery.kinds.result` | `chat` | Confirmaciones de algo que hiciste |
| `messages.delivery.kinds.error` | `chat` | Errores y fallos |
| `messages.delivery.kinds.info` | `chat` | Ayuda, listas y estados |
| `messages.delivery.overrides` | `{}` | Un mensaje con canal propio, `<clave.del.mensaje>: chat`, `actionbar`, `title` o `none` |
| `messages.delivery.throttle_ms` | `1500` | El mismo mensaje en barra de acción o título sale a un jugador como máximo una vez en estos milisegundos; `0` = sin límite |
| `messages.delivery.title_times.fade_in` / `stay` / `fade_out` | `5` / `40` / `10` | Tiempos del título en ticks (20 ticks = 1 segundo) |

Cada canal se edita en el juego en Panel de administración > Entrega de mensajes (acciones en bloque, una fila por tipo, Por mensaje) o con `/zg messages delivery`. Los mensajes de más de una línea van siempre al chat, y la consola siempre lee chat.

### Privacidad

Cada caja de texto libre que guarda texto (nombres de reclamos, textos de bienvenida y despedida, nombres de regiones, nombre y descripción de piedras) muestra un recordatorio para no escribir nombres reales, direcciones, correos ni teléfonos. Los correos y teléfonos se detectan y se bloquean u ocultan antes de guardar nada, en diálogos Java, formularios Bedrock y cuando el mismo texto se escribe como comando (la consola no se revisa). Las coordenadas como `120 64 -300` no se leen como teléfono; los nombres y números que se escriben para elegir un jugador, un mundo o un material no son texto guardado y no se revisan. El filtro reduce accidentes, no garantiza nada. El texto escrito nunca se escribe en los registros. Se editan en el juego en Centro de administración > Configuración > Privacidad.

| Clave | Por defecto | Notas |
|---|---|---|
| `privacy.pii.warn` | `true` | Muestra el recordatorio en las cajas de texto |
| `privacy.pii.mode` | `block` | `block` pide el texto de nuevo, `mask` cambia el correo o teléfono por `***`, `off` desactiva el filtro |
| `privacy.pii.min_phone_digits` | `7` | Un grupo de dígitos cuenta como teléfono desde esta cantidad de dígitos |
| `privacy.export_enabled` | `true` | Permite que jugadores y administradores exporten los datos guardados de un jugador a `data/exports/` |
| `privacy.audit_days` | `365` | Días que se conservan las líneas de `logs/data-deletions.log`; `0` las conserva siempre |
| `network.update_checks` | `true` | Pregunta a GitHub por versiones nuevas (`api.github.com`); se aplica con `/zg reload` |
| `network.metrics_enabled` | `true` | Estadísticas anónimas de bStats (`bstats.org`); se aplica al reiniciar |

### Guía del primer inicio

La guía de configuración se imprime una vez en la consola y se envía una vez al primer administrador que entra. No se repite en inicios posteriores ni al cambiar módulos. Las marcas se guardan en `data/setup-guide.yml`; borra el archivo para ver la guía otra vez.

### Enlace con Nexus

| Clave | Por defecto | Notas |
|---|---|---|
| `nexus.follow_language` | `true` | Usa el idioma elegido en Zelly's Nexus (se aplica al arrancar y con `/zg reload`) |
| `nexus.integrate_command_and_menu` | `true` | Integra Guard en los menús y rutas de Zelly's Nexus cuando ambos están activos |

### Módulos (requiere reinicio)

Cada módulo controla su interruptor `enabled` dentro de su propio archivo `modules/<grupo>/<módulo>/config.yml`.

| Clave | Por defecto | Notas |
|---|---|---|
| `modules/admin/integrations/config.yml` | `true` | Detección de integraciones e informe de arranque |
| `modules/admin/updater/config.yml` | `true` | Busca versiones nuevas en GitHub y avisa a la consola y a los administradores; nunca descarga. Cada resultado (un fallo en un repositorio privado, sin versiones, una actualización de una versión) se avisa una vez por arranque del servidor |
| `modules/admin/debug/config.yml` | `true` | Suite de diagnóstico |
| `modules/land/regions/config.yml` | `true` | Motor de regiones y protección perimetral |
| `modules/land/stones/config.yml` | `true` | Piedras de protección |
| `modules/land/claims/config.yml` | `true` | Reclamo con pala de oro y gestión de terrenos |
| `modules/world/blacklist/config.yml` | `true` | Restricciones experimentales de bloques e ítems |
| `modules/admin/logging/config.yml` | `true` | Registro experimental de acciones |
| `modules/combat-pvp/combat/config.yml` | `true` | Etiqueta de combate y penalización por desconexión |
| `modules/combat-pvp/pvp/config.yml` | `true` | Control personal y regional de combate PvP |
| `modules/land/graves/config.yml` | `true` | Protección de tumbas y coordenadas de defunción |
| `modules/world/antixray/config.yml` | `true` | Heurísticas experimentales anti-xray y alertas de minería |
| `modules/world/worlds/config.yml` | `true` | [Perfiles de mundo](modules/worlds.md), editados con `/zg worlds`; `/zg recommended` los activa |

Un módulo desactivado sigue registrando sus comandos; al usarlos, explica que está desactivado y muestra las dos salidas (editar su carpeta o ejecutar `/zg recommended <module>`).

### Más claves de config.yml

| Clave | Por defecto | Descripción |
|---|---|---|
| `messages.delivery.title_times.fade_in` | `5` | Tiempo del título en ticks, 20 ticks = 1 segundo. |
| `messages.delivery.title_times.fade_out` | `10` | Tiempo del título en ticks, 20 ticks = 1 segundo. |
| `messages.delivery.title_times.stay` | `40` | Tiempo del título en ticks, 20 ticks = 1 segundo. |
| `pranks_enabled` | `false` | Bromas de administrador |
| `theme.colors.accent` | `8FD3FF` | Color del chat: acento |
| `theme.colors.error` | `FF8A8A` | Color del chat: error |
| `theme.colors.highlight` | `FFB38A` | Color del chat: destacado |
| `theme.colors.muted` | `B0B0B8` | Color del chat: atenuado |
| `theme.colors.success` | `8FEDB7` | Color del chat: éxito |
| `theme.colors.text` | `F2F2F2` | Color del chat: texto |
| `theme.colors.warning` | `FFE08A` | Color del chat: aviso |

## Carpeta de datos

`plugins/ZellysGuard/` sigue el modelo de BlockProt Reloaded:

| Carpeta | Contenido |
|---|---|
| `config.yml` | Ajustes globales |
| `modules/<grupo>/<módulo>/` | Un `config.yml` por módulo, en la carpeta de su grupo: `land`, `combat-pvp`, `world`, `admin` (los grupos de `/zg modules`) |
| `lang/` | Archivos de idioma |
| `data/` | La base SQLite (`guard.db`) y el estado compartido; los archivos de un solo módulo están en `data/<grupo>/<módulo>/` (`graves.yml`, `antixray.txt`, `pending-lock-transfers.yml`) |
| `logs/` | Archivos diarios `guard-AAAA-MM-DD.log` (recargas, migraciones); `logs/debug/` guarda los de depuración |
| `backups/` | Una copia con fecha antes de cada migración de datos |

## modules/land/regions/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `max_per_player` | `3` | Máximo de regiones o claims por jugador |
| `min_size` | `4` | Tamaño mínimo en X y Z |
| `max_size` | `500` | Tamaño máximo en X y Z |
| `default_auto_expand_vertical` | `true` | Expande de bedrock al cielo |
| `entry_titles` | `true` | Títulos al entrar y salir de regiones |
| `visualizer_duration_seconds` | `15` | Duración de las partículas de borde |
| `visualizer_particle` | `FLAME` | Tipo de partícula visualizadora |

## modules/land/claims/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `tool_material` | `GOLDEN_SHOVEL` | Material de la pala de reclamo |
| `selection_corner_particle` | `HAPPY_VILLAGER` | Partícula de selección de esquinas |
| `protected_blocks.use_blockprot_lockables` | `true` | Los visitantes no pueden colocar ni bloquear nada que BlockProt Reloaded pueda bloquear |
| `protected_blocks.use_blockprot_entities` | `true` | Los visitantes no pueden colocar soportes de armadura ni marcos que BlockProt Reloaded pueda proteger |
| `protected_blocks.materials` | `SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST` | Materiales protegidos extra, de cualquier plugin |
| `protected_blocks.groups` | `shulker_boxes, containers` | Grupos de bloques; `containers` es todo bloque con inventario |
| `protected_blocks.plugin_hooks` | `true` | Permite que otros plugins nieguen el bloque de un visitante con `GuardProtectedBlockEvent` |
| `protected_blocks.notice_cooldown_seconds` | `3` | Segundos entre dos avisos de denegación |
| `block_locks.enabled` | `true` | Los candados siguen la confianza de la parcela y su menú los lista |
| `block_locks.bind_member_locks` | `false` | Un candado de un miembro con `build` o más pertenece al dueño |
| `block_locks.on_abandon` | `keep` | `keep` conserva o `unlock` quita los candados del dueño al abandonar, caducar o borrar la parcela |
| `block_locks.count_cache_seconds` | `30` | Segundos que se reutiliza el contador de candados |
| `block_locks.locks_per_page` | `8` | Filas por página del menú de candados |
| `block_locks.queue_unloaded` | `true` | Los cambios en zonas sin cargar esperan y se aplican al cargar |
| `default_protection.protected_blocks` | `true` | Los visitantes no colocan ni bloquean bloques protegidos hasta que el dueño cambie el flag |
| `default_protection.build` / `interact` / `use` / `chest_access` / `pvp` / `explosions` / `fire` / `mob_griefing` | `true` | Protección frente a visitantes en parcelas y piedras hasta que el dueño cambie la bandera |
| `default_protection.mob_spawning` / `entry` / `item_drop` / `item_pickup` | `false` | Igual, apagadas salvo que las actives |

## modules/combat-pvp/combat/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `tag_duration_seconds` | `15` | Duración de la marca de combate tras daño |
| `disable_elytra` | `true` | Bloquea el vuelo con élitros en combate |
| `punish_disconnect` | `true` | Castiga desconexiones durante el combate |
| `punish_action` | `WARN` | Acción al desconectarse: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` o `NONE` ([detalles](modules/combat.md)) |
| `punish_commands` | `[]` | Comandos de consola para `COMMANDS`; `<player>` se sustituye por el nombre del jugador |
| `actionbar_timer` | `true` | Muestra temporizador en la action bar |

## modules/land/graves/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `expiration_minutes` | `60` | Minutos antes de que una tumba sin abrir se rompa y suelte objetos y experiencia en el suelo; `0` nunca |
| `retain_xp_percent` | `80` | Porcentaje de experiencia conservada |
| `give_compass` | `true` | Entrega brújula que apunta a la tumba |
| `hologram` | `true` | Texto flotante sobre la tumba con el nombre del dueño |

## modules/combat-pvp/pvp/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `default_enabled` | `true` | Estado de PvP por defecto para jugadores nuevos |
| `toggle_cooldown_seconds` | `30` | Enfriamiento entre cambios con `/zg pvp` |

## modules/world/antixray/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; requiere reinicio |
| `alert_staff` | `true` | Alerta al personal ante patrones mineros sospechosos |
| `suspicion_threshold` | `10` | Umbral de ratio de extracción sospechosa |

## modules/admin/logging/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; requiere reinicio |
| `retention_days` | `30` | Días de retención de registros en base de datos |
| `queue_batch_size` | `100` | Tamaño del lote de acciones antes de guardar |

## modules/world/blacklist/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `false` | Interruptor del módulo; requiere reinicio |
| `notify_admins` | `true` | Notifica a administradores ante bloqueos |
| `denied_blocks` | `[]` | Lista de materiales restringidos |

## modules/admin/database/config.yml

El almacenamiento se aplica tras un reinicio.

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere un reinicio |
| `storage.type` | `sqlite` | `sqlite` o `mysql` |
| `storage.sqlite.file` | `guard.db` | Archivo SQLite |
| `storage.mysql.host` | `localhost` | Host MySQL |
| `storage.mysql.port` | `3306` | Puerto MySQL |
| `storage.mysql.database` | `guard` | Base de datos |
| `storage.mysql.user` | `guard` | Usuario |
| `storage.mysql.password` | (vacío) | Contraseña |
| `storage.mysql.pool_size` | `10` | Tamaño del pool |

Con `mysql`, Guard se conecta a servidores MySQL y MariaDB mediante MariaDB Connector/J (LGPL), que se descarga al arrancar. Las claves conservan sus nombres `storage.mysql.`.

## modules/land/stones/config.yml

| Clave | Por defecto | Notas |
|---|---|---|
| `enabled` | `true` | Interruptor del módulo; requiere reinicio |
| `require_tag` | `true` | Solo los objetos de piedra etiquetados crean una zona |
| `drop_on_break` | `true` | Romper una piedra devuelve su objeto |
| `max_per_player` | `5` | Piedras por jugador |
| `tiers.<piedra>` | `small`, `medium`, `large` | Bloque, radio, nombre, descripción, brillo, precio y modelo de cada piedra; ver [Piedras de protección](modules/stones.md) |

## modules/world/worlds/config.yml

`WorldProfileService` gestiona perfiles de mundo (`pvp` y `peaceful` por defecto). La consulta de alias a Multiverse-Core está implementada por reflexión, sin verificar frente a un jar real de Multiverse-Core.

| Clave | Por defecto | Notas |
|---|---|---|
| `config-version` | `2` | Versión del esquema de perfiles de mundo |
| `enabled` | `false` | Interruptor principal del servicio de perfiles de mundo |
| `worlds.pvp.enabled` | `true` | Si el perfil se aplica |
| `worlds.pvp.world` | `world_pvp` | Mundo al que se aplica el perfil |
| `worlds.pvp.alias` | `PvP` | Nombre visible, usado por Zelly's Nexus |
| `worlds.pvp.pvp` | `true` | PvP entre jugadores (módulo PvP) |
| `worlds.pvp.claims.enabled` | `true` | Se pueden crear parcelas |
| `worlds.pvp.claims.max-claims` | `4` | Parcelas por jugador; `0` sin límite |
| `worlds.pvp.claims.max-size` | `64` | Lado máximo de parcela en bloques; `0` sin límite |
| `worlds.pvp.keep-inventory` | `false` | Conservar objetos y experiencia al morir (módulo Tumbas) |
| `worlds.pvp.allow-pranks` | `true` | Bromas permitidas (Guard y Zelly's Nexus) |
| `worlds.pvp.explosions` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos |
| `worlds.pvp.mob-spawning` | `true` | `false`: sin aparición natural de criaturas |
| `worlds.pvp.difficulty` | (vacío) | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo |
| `worlds.pvp.game-mode` | (vacío) | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada |
| `worlds.pvp.respawn-world` | (vacío) | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) |
| `worlds.pvp.spawn.x` | (vacío) | X del punto de reaparición; requiere X, Y y Z |
| `worlds.pvp.spawn.y` | (vacío) | Y del punto de reaparición |
| `worlds.pvp.spawn.z` | (vacío) | Z del punto de reaparición |
| `worlds.pvp.spawn.yaw` | `0` | Dirección de la mirada, en grados |
| `worlds.pvp.spawn.pitch` | `0` | Inclinación de la mirada, en grados |
| `worlds.pvp.border.size` | (vacío) | Lado del borde del mundo en bloques; vacío no cambia el borde |
| `worlds.pvp.border.center-x` | `0` | Centro X del borde |
| `worlds.pvp.border.center-z` | `0` | Centro Z del borde |
| `worlds.pvp.blockprot-reloaded.enabled` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `0` | Bloqueos por jugador en este mundo; `0` sin límite |
| `worlds.peaceful.enabled` | `true` | Si el perfil se aplica |
| `worlds.peaceful.world` | `world_peaceful` | Mundo al que se aplica el perfil |
| `worlds.peaceful.alias` | `Peaceful` | Nombre visible, usado por Zelly's Nexus |
| `worlds.peaceful.pvp` | `false` | PvP entre jugadores (módulo PvP) |
| `worlds.peaceful.claims.enabled` | `true` | Se pueden crear parcelas |
| `worlds.peaceful.claims.max-claims` | `8` | Parcelas por jugador; `0` sin límite |
| `worlds.peaceful.claims.max-size` | `64` | Lado máximo de parcela en bloques; `0` sin límite |
| `worlds.peaceful.keep-inventory` | `true` | Conservar objetos y experiencia al morir (módulo Tumbas) |
| `worlds.peaceful.allow-pranks` | `false` | Bromas permitidas (Guard y Zelly's Nexus) |
| `worlds.peaceful.explosions` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos |
| `worlds.peaceful.mob-spawning` | `true` | `false`: sin aparición natural de criaturas |
| `worlds.peaceful.difficulty` | (vacío) | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo |
| `worlds.peaceful.game-mode` | (vacío) | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada |
| `worlds.peaceful.respawn-world` | (vacío) | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) |
| `worlds.peaceful.spawn.x` | (vacío) | X del punto de reaparición; requiere X, Y y Z |
| `worlds.peaceful.spawn.y` | (vacío) | Y del punto de reaparición |
| `worlds.peaceful.spawn.z` | (vacío) | Z del punto de reaparición |
| `worlds.peaceful.spawn.yaw` | `0` | Dirección de la mirada, en grados |
| `worlds.peaceful.spawn.pitch` | `0` | Inclinación de la mirada, en grados |
| `worlds.peaceful.border.size` | (vacío) | Lado del borde del mundo en bloques; vacío no cambia el borde |
| `worlds.peaceful.border.center-x` | `0` | Centro X del borde |
| `worlds.peaceful.border.center-z` | `0` | Centro Z del borde |
| `worlds.peaceful.blockprot-reloaded.enabled` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `0` | Bloqueos por jugador en este mundo; `0` sin límite |

## BlockProt Reloaded

Guard funciona sin BlockProt Reloaded, pero por sí solo no puede proteger bloques
individuales. Cuando el plugin llamado `BlockProtReloaded` está instalado
y activo, Guard se enlaza con él; si falta, el arranque y `/zg blockprot` muestran una recomendación controlada por `blockprot_recommendation`. El acceso directo a los menús es `/zg blockprot`.

## Editor dentro del juego

`/zg config` (o Menú de administración > Configuración) abre el editor. La primera pantalla
lista los interruptores de módulos; las acciones masivas (Activar todo / Desactivar todo,
Aplicar valores recomendados) van primero y siempre piden confirmación. Dentro de un módulo,
los archivos grandes abren una lista de secciones (por ejemplo `track` en el registro); cada
opción muestra un nombre legible, un valor con color (✔ verde activado, ✖ rojo desactivado,
`(vacío)` si está en blanco) y un tooltip con lo que hace, su unidad (segundos, ticks,
bloques...) y el rango permitido. Las listas largas se paginan con una fila fija
Anterior / Siguiente, el número de página va en el título y Volver o Cerrar queda en el pie.

## Cuando no hay menús

Si la versión de Paper del servidor no tiene la API de diálogos, abrir un menú responde en el chat: actualiza Paper o pon `use-menus: false` en `config.yml` y usa los comandos. `/zg about` muestra en consola, y en el chat de un servidor así, si los menús de diálogo están disponibles.

## Archivos de idioma

La carpeta `lang/` contiene `lang.yml` (la lista de idiomas incluidos activos) y los
archivos `translations_en.yml` y `translations_es.yml`, con paridad completa de claves.
Al arrancar y al recargar, los archivos incluidos se sincronizan en la carpeta de datos;
con `replace_translations: true`, las claves nuevas se añaden y los textos incluidos que
nunca editaste se actualizan (por ejemplo correcciones ortográficas), mientras que los que
editaste se conservan. La última copia incluida se guarda en `lang/.shipped/` para
distinguirlos.

La carpeta de datos contiene `config.yml`, `modules/world/worlds/config.yml`, 14 carpetas modulares
bajo `modules/<grupo>/<módulo>/config.yml`, la carpeta `lang/` y el archivo de base de datos
(`guard.db` por defecto).
