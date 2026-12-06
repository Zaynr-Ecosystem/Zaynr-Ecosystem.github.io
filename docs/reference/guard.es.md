# Zelly's Guard - Referencia Completa de Configuracion Modular

Generada automaticamente desde `modules/<grupo>/<modulo>/config.yml` (14 modulos, 202 claves). Cada interruptor de modulo (`enabled`) requiere reiniciar el servidor completo; los valores activos se consultan con `/zg config` / `/zg reload`.

---

## `modules/world/antixray/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg antixray`, `/zg config`, `/zg reload` |
| `alert_staff` | `boolean` | `true` | Alerta al personal ante patrones mineros sospechosos | `/zg antixray`, `/zg config`, `/zg reload` |
| `suspicion_threshold` | `integer` | `10` | Umbral de ratio de extracción sospechosa | `/zg antixray`, `/zg config`, `/zg reload` |
| `min_veins` | `integer` | `3` | Vetas distintas necesarias en la ventana antes de avisar | `/zg antixray`, `/zg config`, `/zg reload` |
| `window_minutes` | `integer` | `30` | Minutos de la ventana en la que se compara minería y piedra picada | `/zg antixray`, `/zg config`, `/zg reload` |
| `tracked_ores` | `list` | `[DIAMOND_ORE, DEEPSLATE_DIAMOND_ORE, EMERALD_ORE, DEEPSLATE_EMERALD_ORE, ANCIENT_DEBRIS]` | Minerales que vigila el anti rayos X | `/zg antixray`, `/zg config`, `/zg reload` |

## `modules/world/blacklist/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg blacklist`, `/zg config`, `/zg reload` |
| `notify_admins` | `boolean` | `true` | Notifica a administradores ante bloqueos | `/zg blacklist`, `/zg config`, `/zg reload` |
| `denied_blocks` | `list` | `[]` | Lista de materiales restringidos | `/zg blacklist`, `/zg config`, `/zg reload` |

## `modules/land/claims/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `tool_material` | `string` | `GOLDEN_SHOVEL` | Material de la pala de reclamo | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `selection_corner_particle` | `string` | `HAPPY_VILLAGER` | Partícula de selección de esquinas | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `expiration_days` | `integer` | `0` | Días sin conexión tras los que caduca un claim; 0 nunca | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.enabled` | `boolean` | `true` | Limita el tamaño de los claims con bloques de claim | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.starting` | `integer` | `150` | Bloques de claim con los que empieza un jugador | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.per_hour` | `integer` | `100` | Bloques de claim ganados por hora de juego | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.max_accrued` | `integer` | `20000` | Máximo de bloques de claim que se pueden ganar jugando | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `trust.default_level` | `string` | `BUILD` | Nivel de confianza que se concede si no se indica otro | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.enabled` | `boolean` | `true` | Muestra los claims en los mapas web compatibles | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.label` | `string` | `Claims` | Nombre de la capa de claims en el mapa | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.color` | `string` | `#F2D16B` | Color de los claims en el mapa (#RRGGBB) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `wand.remove_after_use` | `boolean` | `true` | Retira la herramienta de claims al confirmar o cancelar la selección | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `wand.selection_action_bar` | `boolean` | `true` | Muestra el tamaño de la selección sobre la barra de objetos | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `names.max_length` | `integer` | `32` | Caracteres máximos del nombre de un claim | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.duration_seconds` | `integer` | `15` | Segundos que se ven los bordes de un claim | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.below` | `integer` | `5` | Bloques que baja el borde desde el jugador | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.above` | `integer` | `10` | Bloques que sube el borde desde el jugador | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.particle` | `string` | `END_ROD` | Partícula con la que se dibuja el borde | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.step` | `integer` | `2` | Separación en bloques entre partículas del borde | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.refresh_ticks` | `integer` | `10` | Ticks entre redibujados del borde (20 = 1 s) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.duration_seconds` | `integer` | `20` | Segundos que dura la señal para localizar un claim | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.particle` | `string` | `END_ROD` | Partícula de la señal de localización | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.step` | `integer` | `2` | Separación en bloques entre partículas de la señal | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.refresh_ticks` | `integer` | `10` | Ticks entre redibujados de la señal (20 = 1 s) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.corners` | `boolean` | `false` | Marca también las esquinas del claim al localizarlo | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.enabled` | `boolean` | `true` | Permite mensajes de bienvenida y despedida en los claims | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.max_length` | `integer` | `64` | Caracteres máximos de un saludo | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.allow_colors` | `boolean` | `true` | Permite colores en los saludos | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.cooldown_seconds` | `integer` | `3` | Segundos entre dos saludos al mismo jugador | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.use_blockprot_lockables` | `boolean` | `true` | Los visitantes no pueden colocar ni bloquear nada que BlockProt Reloaded pueda bloquear | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.use_blockprot_entities` | `boolean` | `true` | Los visitantes no pueden colocar soportes de armadura ni marcos que BlockProt Reloaded pueda proteger | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.materials` | `list` | `[SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST]` | Materiales protegidos extra, de cualquier plugin | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.groups` | `list` | `[shulker_boxes, containers]` | Grupos de bloques; `containers` es todo bloque con inventario | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.plugin_hooks` | `boolean` | `true` | Permite que otros plugins nieguen el bloque de un visitante con `GuardProtectedBlockEvent` | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.notice_cooldown_seconds` | `integer` | `3` | Segundos entre dos avisos de denegación | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.enabled` | `boolean` | `true` | Los candados siguen la confianza de la parcela y su menú los lista | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.bind_member_locks` | `boolean` | `false` | Un candado de un miembro con `build` o más pertenece al dueño | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.on_abandon` | `string` | `keep` | `keep` conserva o `unlock` quita los candados del dueño al abandonar, caducar o borrar la parcela | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.count_cache_seconds` | `integer` | `30` | Segundos que se reutiliza el contador de candados | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.locks_per_page` | `integer` | `8` | Filas por página del menú de candados | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.queue_unloaded` | `boolean` | `true` | Los cambios en zonas sin cargar esperan y se aplican al cargar | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.build` | `boolean` | `true` | Impide a los visitantes poner y romper bloques en reclamos sin ajuste propio. Los miembros siguen su nivel de confianza. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.protected_blocks` | `boolean` | `true` | Los visitantes no colocan ni bloquean bloques protegidos hasta que el dueño cambie el flag | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.interact` | `boolean` | `true` | Impide a los visitantes usar puertas, botones y palancas. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.use` | `boolean` | `true` | Impide a los visitantes usar bloques que no son contenedores. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.chest_access` | `boolean` | `true` | Impide a los visitantes abrir cofres, barriles y otros contenedores. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.pvp` | `boolean` | `true` | Los jugadores no pueden herirse dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.explosions` | `boolean` | `true` | La TNT, los creepers y otras explosiones no rompen bloques ni hieren a nadie dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.fire` | `boolean` | `true` | El fuego no se propaga ni quema bloques dentro de los reclamos. Los miembros pueden encender fuego. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.mob_griefing` | `boolean` | `true` | Endermen, devastadores, withers y otros mobs hostiles no pueden cambiar bloques dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.mob_spawning` | `boolean` | `false` | Los mobs hostiles no aparecen de forma natural dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.entry` | `boolean` | `false` | Los visitantes no pueden entrar en los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.item_drop` | `boolean` | `false` | Los visitantes no pueden soltar objetos dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.item_pickup` | `boolean` | `false` | Los visitantes no pueden recoger objetos dentro de los reclamos. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |

## `modules/combat-pvp/combat/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `tag_duration_seconds` | `integer` | `15` | Duración de la marca de combate tras daño | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `disable_elytra` | `boolean` | `true` | Bloquea el vuelo con élitros en combate | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `punish_disconnect` | `boolean` | `true` | Castiga desconexiones durante el combate | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `punish_action` | `string` | `WARN` | Acción al desconectarse: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` o `NONE` ([detalles](../guard/modules/combat.md)) | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `punish_commands` | `list` | `[]` | Comandos de consola para `COMMANDS`; `<player>` se sustituye por el nombre del jugador | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `actionbar_timer` | `boolean` | `true` | Muestra temporizador en la action bar | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `blocked_commands` | `list` | `[spawn, home, homes, warp, tpa, tpaccept, tpahere, tp, back, rtp, wild, ec, enderchest]` | Comandos que no se pueden usar durante el combate | `/zg pvp`, Dialogo de Combate, `/zg config` |

## `modules/admin/database/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `storage.type` | `string` | `sqlite` | `sqlite` o `mysql` | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.sqlite.file` | `string` | `guard.db` | Archivo SQLite | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.host` | `string` | `localhost` | Host MySQL | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.port` | `integer` | `3306` | Puerto MySQL | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.database` | `string` | `guard` | Base de datos | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.user` | `string` | `guard` | Usuario | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.password` | `string` | `""` | Contraseña | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |
| `storage.mysql.pool_size` | `integer` | `10` | Tamaño del pool | `/zg config`, `/zg reload` (requiere reinicio al cambiar motor) |

## `modules/admin/debug/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del modulo de diagnosticos; requiere reinicio del servidor | `/zg debug`, `/zg config` |

## `modules/land/graves/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `expiration_minutes` | `integer` | `60` | Minutos antes de que una tumba sin abrir se rompa y suelte objetos y experiencia en el suelo; `0` nunca | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `retain_xp_percent` | `integer` | `80` | Porcentaje de experiencia conservada | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `give_compass` | `boolean` | `true` | Entrega brújula que apunta a la tumba | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `hologram` | `boolean` | `true` | Texto flotante sobre la tumba con el nombre del dueño | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `block.enabled` | `boolean` | `true` | Pone un bloque de tumba real donde murió el jugador. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `block.material` | `string` | `PLAYER_HEAD` | Bloque superior de la tumba. Por defecto, una cabeza de jugador. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `block.base` | `string` | `MOSSY_COBBLESTONE` | Bloque bajo la tumba. Déjalo vacío para no poner base. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `compass_menu.enabled` | `boolean` | `true` | Agáchate y haz clic derecho con la brújula de tumba para abrir el menú de la tumba. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `path.enabled` | `boolean` | `true` | Ofrece un rastro de partículas hasta la tumba en su menú. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `path.duration_seconds` | `integer` | `10` | Cuánto tiempo se ve el rastro. Unidad: segundos. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `path.particle` | `string` | `END_ROD` | Partícula con la que se dibuja el rastro. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `path.length_blocks` | `integer` | `48` | Tramo máximo de rastro dibujado delante del jugador. Unidad: bloques. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `teleport.enabled` | `boolean` | `false` | Ofrece teletransportarse a la tumba. Requiere zguard.graves.teleport. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `teleport.cost_levels` | `integer` | `0` | Niveles de experiencia que cuesta un teletransporte. | `/zg graves`, Dialogo de Tumbas, `/zg config` |
| `teleport.cooldown_seconds` | `integer` | `300` | Tiempo antes de que el mismo jugador pueda volver a teletransportarse a una tumba. Unidad: segundos. | `/zg graves`, Dialogo de Tumbas, `/zg config` |

## `modules/admin/integrations/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del modulo de integraciones; requiere reinicio del servidor | `/zg integrations`, `/zg config` |

## `modules/admin/logging/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `retention_days` | `integer` | `30` | Días de retención de registros en base de datos | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `queue_batch_size` | `integer` | `100` | Tamaño del lote de acciones antes de guardar | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `rollback_limit` | `integer` | `5000` | Cambios máximos que deshace una sola restauración | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.containers` | `boolean` | `true` | Registra cambios en cofres y contenedores | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.chat` | `boolean` | `true` | Registra el chat | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.commands` | `boolean` | `true` | Registra los comandos usados | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.kills` | `boolean` | `true` | Registra los jugadores y criaturas que matan los jugadores | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.signs` | `boolean` | `true` | Registra los textos de los carteles | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.fire` | `boolean` | `true` | Registra los daños del fuego | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.explosions` | `boolean` | `true` | Registra los daños de explosiones | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.liquids` | `boolean` | `true` | Registra la colocación y el flujo de líquidos | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.mobs` | `boolean` | `true` | Registra los bloques que cambian las criaturas | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.command_redact` | `list` | `[login, l, register, reg, changepassword, changepass, unregister, totp, 2fa, msg, tell, w, whisper, m, t, pm, dm, r, reply, mail]` | Comandos cuyos argumentos se guardan ocultos (contraseñas y mensajes privados) | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |

## `modules/combat-pvp/pvp/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `default_enabled` | `boolean` | `true` | Estado de PvP por defecto para jugadores nuevos | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `toggle_cooldown_seconds` | `integer` | `30` | Enfriamiento entre cambios con `/zg pvp` | `/zg pvp`, Dialogo de Combate, `/zg config` |
| `newbie_protection_minutes` | `integer` | `0` | Minutos desde la primera entrada sin PvP en ningún sentido; 0 lo desactiva | `/zg pvp`, Dialogo de Combate, `/zg config` |

## `modules/land/regions/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg region`, `/zg config` |
| `max_per_player` | `integer` | `3` | Máximo de regiones o claims por jugador | `/zg region`, `/zg config` |
| `min_size` | `integer` | `4` | Tamaño mínimo en X y Z | `/zg region`, `/zg config` |
| `max_size` | `integer` | `500` | Tamaño máximo en X y Z | `/zg region`, `/zg config` |
| `default_auto_expand_vertical` | `boolean` | `true` | Expande de bedrock al cielo | `/zg region`, `/zg config` |
| `entry_titles` | `boolean` | `false` | Títulos al entrar y salir de regiones | `/zg region`, `/zg config` |
| `visualizer_duration_seconds` | `integer` | `15` | Duración de las partículas de borde | `/zg region`, `/zg config` |
| `visualizer_particle` | `string` | `FLAME` | Tipo de partícula visualizadora | `/zg region`, `/zg config` |

## `modules/land/stones/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio | `/zg stone`, `/zg config` |
| `config_version` | `integer` | `2` | Versión interna del archivo; no se debe cambiar | `/zg stone`, `/zg config` |
| `require_tag` | `boolean` | `true` | Solo los objetos de piedra etiquetados crean una zona | `/zg stone`, `/zg config` |
| `drop_on_break` | `boolean` | `true` | Romper una piedra devuelve su objeto | `/zg stone`, `/zg config` |
| `max_per_player` | `integer` | `5` | Piedras por jugador | `/zg stone`, `/zg config` |
| `tiers.small.material` | `string` | `COAL_ORE` | Bloque que se coloca como piedra de este tipo | `/zg stone`, `/zg config` |
| `tiers.small.radius` | `list` | `[10, 10, 10]` | Radio de la zona protegida en bloques (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.small.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma | `/zg stone`, `/zg config` |
| `tiers.small.lore` | `list` | `[]` | Descripción del objeto piedra | `/zg stone`, `/zg config` |
| `tiers.small.glow` | `boolean` | `true` | Hace brillar el objeto piedra | `/zg stone`, `/zg config` |
| `tiers.small.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis | `/zg stone`, `/zg config` |
| `tiers.medium.material` | `string` | `IRON_ORE` | Bloque que se coloca como piedra de este tipo | `/zg stone`, `/zg config` |
| `tiers.medium.radius` | `list` | `[20, 20, 20]` | Radio de la zona protegida en bloques (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.medium.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma | `/zg stone`, `/zg config` |
| `tiers.medium.lore` | `list` | `[]` | Descripción del objeto piedra | `/zg stone`, `/zg config` |
| `tiers.medium.glow` | `boolean` | `true` | Hace brillar el objeto piedra | `/zg stone`, `/zg config` |
| `tiers.medium.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis | `/zg stone`, `/zg config` |
| `tiers.large.material` | `string` | `DIAMOND_ORE` | Bloque que se coloca como piedra de este tipo | `/zg stone`, `/zg config` |
| `tiers.large.radius` | `list` | `[40, 40, 40]` | Radio de la zona protegida en bloques (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.large.name` | `string` | `""` | Nombre del objeto piedra; vacío usa el nombre del idioma | `/zg stone`, `/zg config` |
| `tiers.large.lore` | `list` | `[]` | Descripción del objeto piedra | `/zg stone`, `/zg config` |
| `tiers.large.glow` | `boolean` | `true` | Hace brillar el objeto piedra | `/zg stone`, `/zg config` |
| `tiers.large.price` | `integer` | `0` | Precio de la piedra en la economía del servidor; 0 gratis | `/zg stone`, `/zg config` |

## `modules/admin/updater/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del comprobador de actualizaciones; requiere reinicio del servidor | `/zg config`, `/zg reload` |
| `check_on_start` | `boolean` | `true` | Busca una versión nueva poco después de arrancar el servidor | `/zg config`, `/zg reload` |
| `check_interval_hours` | `integer` | `24` | Horas entre comprobaciones posteriores; 0 solo comprueba al arrancar | `/zg config`, `/zg reload` |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Guard` | Repositorio de GitHub (dueño/nombre) cuyas etiquetas de versión se comparan | `/zg config`, `/zg reload` |
| `notify_admins` | `boolean` | `true` | Avisa al entrar a quien tenga zguard.admin si hay una versión nueva | `/zg config`, `/zg reload` |

## `modules/world/worlds/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `config-version` | `integer` | `2` | Versión del esquema de perfiles de mundo | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `enabled` | `boolean` | `true` | Interruptor principal del servicio de perfiles de mundo | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.enabled` | `boolean` | `true` | Si el perfil se aplica | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.world` | `string` | `world_pvp` | Mundo al que se aplica el perfil | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.alias` | `string` | `PvP` | Nombre visible, usado por Zelly's Nexus | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.pvp` | `boolean` | `true` | PvP entre jugadores (módulo PvP) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.claims.enabled` | `boolean` | `true` | Se pueden crear parcelas | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.claims.max-claims` | `integer` | `4` | Parcelas por jugador; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.claims.max-size` | `integer` | `64` | Lado máximo de parcela en bloques; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.keep-inventory` | `boolean` | `false` | Conservar objetos y experiencia al morir (módulo Tumbas) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.allow-pranks` | `boolean` | `true` | Bromas permitidas (Guard y Zelly's Nexus) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.explosions` | `boolean` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.mob-spawning` | `boolean` | `true` | `false`: sin aparición natural de criaturas | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.game-mode` | `string` | `""` | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.respawn-world` | `string` | `""` | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.spawn.x` | `string` | `""` | X del punto de reaparición; requiere X, Y y Z | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.spawn.y` | `string` | `""` | Y del punto de reaparición | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.spawn.z` | `string` | `""` | Z del punto de reaparición | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.spawn.yaw` | `integer` | `0` | Dirección de la mirada, en grados | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.spawn.pitch` | `integer` | `0` | Inclinación de la mirada, en grados | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.border.size` | `string` | `""` | Lado del borde del mundo en bloques; vacío no cambia el borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.border.center-x` | `integer` | `0` | Centro X del borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.border.center-z` | `integer` | `0` | Centro Z del borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.blockprot-reloaded.enabled` | `boolean` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `integer` | `0` | Bloqueos por jugador en este mundo; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.enabled` | `boolean` | `true` | Si el perfil se aplica | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.world` | `string` | `world_peaceful` | Mundo al que se aplica el perfil | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.alias` | `string` | `Peaceful` | Nombre visible, usado por Zelly's Nexus | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.pvp` | `boolean` | `false` | PvP entre jugadores (módulo PvP) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.claims.enabled` | `boolean` | `true` | Se pueden crear parcelas | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.claims.max-claims` | `integer` | `8` | Parcelas por jugador; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.claims.max-size` | `integer` | `64` | Lado máximo de parcela en bloques; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.keep-inventory` | `boolean` | `true` | Conservar objetos y experiencia al morir (módulo Tumbas) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.allow-pranks` | `boolean` | `false` | Bromas permitidas (Guard y Zelly's Nexus) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.explosions` | `boolean` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.mob-spawning` | `boolean` | `true` | `false`: sin aparición natural de criaturas | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.game-mode` | `string` | `""` | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.respawn-world` | `string` | `""` | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.spawn.x` | `string` | `""` | X del punto de reaparición; requiere X, Y y Z | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.spawn.y` | `string` | `""` | Y del punto de reaparición | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.spawn.z` | `string` | `""` | Z del punto de reaparición | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.spawn.yaw` | `integer` | `0` | Dirección de la mirada, en grados | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.spawn.pitch` | `integer` | `0` | Inclinación de la mirada, en grados | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.border.size` | `string` | `""` | Lado del borde del mundo en bloques; vacío no cambia el borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.border.center-x` | `integer` | `0` | Centro X del borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.border.center-z` | `integer` | `0` | Centro Z del borde | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.blockprot-reloaded.enabled` | `boolean` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `integer` | `0` | Bloqueos por jugador en este mundo; `0` sin límite | Archivo `modules/world/worlds/config.yml` + `/zg reload` (visible en `/zg config`) |
