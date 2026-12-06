# Zelly's Nexus - Referencia Completa de Configuracion Modular

Generada automaticamente desde `modules/<grupo>/<modulo>/config.yml` (21 modulos, 317 claves). Cada interruptor de modulo (`enabled`) requiere reiniciar el servidor completo; los valores activos se consultan con `/zn config` / `/zn reload`.

---

## `modules/accounts/antibot/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `window-seconds` | `integer` | `10` | Ventana del límite por dirección | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `max-joins-per-window` | `integer` | `8` | Conexiones permitidas por ventana | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.auto-enable` | `boolean` | `true` | Activa automáticamente el modo ataque ante picos globales de conexiones | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.threshold` | `integer` | `8` | Umbral de ingresos en la ventana que dispara automáticamente el modo ataque | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.duration-seconds` | `integer` | `60` | Segundos que permanece activo el modo ataque automático al dispararse | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `checks.require-ping` | `boolean` | `false` | Exige un ping previo reciente desde la IP antes de aceptar el ingreso | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `checks.alert-staff` | `boolean` | `true` | Avisa al personal conectado (`zn.antibot.admin`) cuando se activa el modo ataque | `/zn antibot`, `/zn config`, `/zn recommended antibot` |

## `modules/accounts/auth/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `session-hours` | `integer` | `12` | Duración de la sesión recordada | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `max-accounts-per-ip` | `integer` | `3` | Cuentas permitidas por dirección; solo cuentan las cuentas cuya IP sigue guardada (`privacy.ip-retention-days`) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `min-password-length` | `integer` | `8` | Longitud mínima de contraseña; se recomiendan 8 o más | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `max-password-length` | `integer` | `64` | Longitud máxima de contraseña | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `max-failed-attempts` | `integer` | `5` | Intentos fallidos antes del bloqueo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `lockout-seconds` | `integer` | `60` | Duración del bloqueo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `action-bar-reminder` | `boolean` | `true` | Muestra sobre la barra de objetos un recordatorio para iniciar sesión | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `form-delay-ticks` | `integer` | `20` | Retardo antes de abrir el formulario de acceso | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `recovery.offer-after-register` | `boolean` | `true` | Muestra la oferta de un código de recuperación (con botón Más tarde) justo después de registrarse | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `recovery.code-length` | `integer` | `16` | Caracteres de un código de recuperación, de 13 a 32; 16 da 80 bits aleatorios | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `recovery.admin-code-minutes` | `integer` | `15` | Minutos que vale un código de restablecimiento de admin; la cuenta no cambia hasta que el jugador lo use | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `recovery.clear-second-factor` | `boolean` | `true` | Usar un código de recuperación también quita el autenticador y el PIN, así un móvil perdido no deja fuera al jugador | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `pin.min-length` | `integer` | `4` | Mínimo de dígitos de un PIN, de 4 a 16 (solo números) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `pin.max-length` | `integer` | `8` | Máximo de dígitos de un PIN, hasta 16 (solo números) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `auto-login-bedrock` | `boolean` | `true` | Inicio automático para cuentas Bedrock verificadas con Floodgate (requiere Geyser `auth-type: floodgate`, misma `key.pem` y `send-floodgate-data: true` en proxies); clientes offline o sin verificar siguen requiriendo contraseña de Nexus | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `auto-register-bedrock` | `boolean` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para sesiones Floodgate Bedrock verificadas si `auto-login-bedrock` está activo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `auto-login-premium` | `boolean` | `true` | Inicio automático para cuentas premium verificadas con Mojang | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `auto-register-premium` | `boolean` | `true` | Crea automáticamente cuenta Nexus en el primer ingreso para jugadores Mojang premium verificados si `auto-login-premium` está activo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `require-password-for-staff` | `boolean` | `true` | Exige contraseña manual a operadores (`op`) y staff (`zn.admin`, `zn.auth.admin`) incluso cuando el inicio automático Bedrock o Premium está activo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `login-timeout-seconds` | `integer` | `60` | Segundos antes de expulsar al jugador sin autenticar | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `security-effects.blindness` | `boolean` | `true` | Aplica ceguera antes de iniciar sesión | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `security-effects.slowness` | `boolean` | `true` | Aplica lentitud antes de iniciar sesión | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `security-effects.invulnerability` | `boolean` | `true` | Protege de daño antes de iniciar sesión | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `security-effects.mute-chat` | `boolean` | `true` | Bloquea los mensajes de chat de jugadores sin autenticar antes de iniciar sesión | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `allowed-commands` | `list` | `[/zn auth, /zn help]` | Prefijos de comando permitidos antes de iniciar sesión (admite comandos de varias palabras junto con `/zn auth` y `/zn help`) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `mojang.timeout-seconds` | `integer` | `4` | Tiempo máximo de verificación premium | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `mojang.cache-seconds` | `integer` | `3600` | Caché de verificación premium | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `mojang.negative-cache-seconds` | `integer` | `60` | Tiempo de caché negativo para consultas a Mojang (segundos) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `premium.proxy-trust` | `boolean` | `false` | Confía en la verificación de UUID reenviada por Velocity/BungeeCord cuando procede | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `premium.direct-verification` | `boolean` | `true` | Verifica cuentas premium directamente contra sesiones de Mojang (se mantiene `true` por defecto a la espera del paso 7 del playtest en vivo; se aplica al momento) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `premium.name-protection` | `string` | `kick` | Comportamiento ante conexiones sin verificar que usan un nombre premium (`kick` o `password`) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `premium.fail-closed` | `boolean` | `true` | Deniega el inicio automático si no puede completarse la verificación premium | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `bedrock.linked-accounts` | `boolean` | `true` | Permite el inicio automático en cuentas vinculadas mediante Floodgate | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `isolated-world.enabled` | `boolean` | `true` | Mantiene a los jugadores sin autenticar en un mundo vacío aislado | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `isolated-world.name` | `string` | `nexus_auth` | Nombre del mundo aislado (creado al arrancar; sin recarga dinámica bajo Folia) | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `admin-access.min-code-length` | `integer` | `6` | Caracteres mínimos del código de acceso de administrador | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `admin-access.max-attempts` | `integer` | `3` | Intentos fallidos del código de administrador antes del bloqueo | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `admin-access.lockout-seconds` | `integer` | `300` | Segundos de bloqueo tras fallar el código de administrador | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |
| `warnings.personal-data` | `boolean` | `true` | Muestra una línea en los campos de inicio de sesión, registro y recuperación que pide no escribir datos personales ni reutilizar una contraseña de la vida real | `/zn auth`, Dialogo de Auth / Formulario Floodgate, `/zn config` |

## `modules/accounts/ban/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |
| `server-name` | `string` | `the server` | Nombre del servidor que se muestra como `<server>` en todas las pantallas de desconexión | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |
| `default-suspend-duration` | `string` | `7d` | Duración de `/zn suspend` cuando no se indica (`s`, `m`, `h`, `d`, `w` o `perm`) | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |

## `modules/community/chat/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.default-channel` | `string` | `global` | Canal por defecto | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.local-radius` | `integer` | `100` | Radio del chat local | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.shout-prefix` | `string` | `!` | Prefijo que envía al servidor entero | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.shout-permission` | `string` | `zn.chat.shout` | Nodo de permiso exigido para el prefijo `!` y `/zn chat shout` (respaldo `zn.chat.shout`) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Etiqueta de clan en el chat (MiniMessage; <clan> es el nombre del clan) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.item-display-format` | `string` | `<aqua>[<item> x<amount>]</aqua>` | Cómo se muestra [item] en el chat (<item> y <amount>) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.channel-marker.global` | `string` | `""` | Texto de <channel> en el chat global. Vacío por defecto (línea limpia); usa <gold>[G] </gold> para volver a mostrar [G] | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.channel-marker.local` | `string` | `<dark_gray>[L] </dark_gray>` | Texto de <channel> en el chat local (MiniMessage, puede estar vacío) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.local-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | Formato MiniMessage local | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.global-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | Formato MiniMessage global | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-hover` | `list` | `[<gold><bold><player></bold></gold>, <gray>Rank: <yellow><group></yellow>, <gray>Ping: <green><ping>ms</green>, <gray>World: <aqua><world></aqua>, , <yellow>Click to send a private message.]` | Información al pasar el ratón | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-click.action` | `string` | `SUGGEST_COMMAND` | Acción al hacer clic | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-click.value` | `string` | `/msg <player> ` | Valor de la acción | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.priority` | `integer` | `100` | Prioridad del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.permission` | `string` | `zn.chat.group.admin` | Permiso del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.local-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Formato local | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.global-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Formato global | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-hover` | `list` | `[<dark_red><bold>ADMINISTRATOR</bold></dark_red>, <gray>Player: <white><player></white>, <gray>Rank: <red><group></red>, <gray>Ping: <green><ping>ms</green>, , <yellow>Click to suggest /msg]` | Información del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-click.action` | `string` | `SUGGEST_COMMAND` | Acción del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-click.value` | `string` | `/msg <player> ` | Valor de la acción | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.priority` | `integer` | `80` | Prioridad del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.permission` | `string` | `zn.chat.group.mod` | Permiso del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.local-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Formato local | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.global-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Formato global | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.priority` | `integer` | `50` | Prioridad del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.permission` | `string` | `zn.chat.group.vip` | Permiso del grupo | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.local-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | Formato local | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.global-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | Formato global | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.item.enabled` | `boolean` | `true` | `[item]` y `[i]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.enabled` | `boolean` | `true` | `[inv]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.format` | `string` | `<gold>[Inventory]</gold>` | Formato del marcador | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.hover` | `string` | `<yellow>Click to inspect inventory</yellow>` | Texto de ayuda | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.command` | `string` | `/zn inventory see <player>` | Comando al hacer clic | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.enabled` | `boolean` | `true` | `[ender]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.format` | `string` | `<light_purple>[EnderChest]</light_purple>` | Formato del marcador | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.hover` | `string` | `<yellow>Click to inspect ender chest</yellow>` | Texto de ayuda | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.command` | `string` | `/zn inventory endersee <player>` | Comando al hacer clic | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.enabled` | `boolean` | `true` | Menciones de jugadores | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.format` | `string` | `<yellow><bold>@<target></bold></yellow>` | Formato de mención | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.enabled` | `boolean` | `true` | Sonido al mencionar | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.type` | `string` | `block.note_block.bell` | Sonido | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.volume` | `number` | `1.0` | Volumen | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.pitch` | `number` | `1.5` | Tono | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.actionbar.enabled` | `boolean` | `true` | Aviso en action bar | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.actionbar.message` | `string` | `<yellow><bold><player></bold> mentioned you in chat!</yellow>` | Texto del aviso | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.cooldown-seconds` | `number` | `1.5` | Enfriamiento del chat | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.cooldown-bypass-permission` | `string` | `zn.chat.bypass.cooldown` | Permiso para saltarlo | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-duplicate.enabled` | `boolean` | `true` | Bloquea mensajes repetidos | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.enabled` | `boolean` | `true` | Bloquea mayúsculas excesivas | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.min-message-length` | `integer` | `6` | Longitud mínima para revisar mayúsculas | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.max-caps-percent` | `integer` | `60` | Porcentaje máximo de mayúsculas | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.enabled` | `boolean` | `false` | Filtro de palabras | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.block-message` | `boolean` | `false` | Bloquear en lugar de censurar | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.censor-replacement` | `string` | `****` | Texto de censura | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.blocked-words` | `list` | `[]` | Lista de palabras bloqueadas | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.enabled` | `boolean` | `false` | Anuncios programados | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.interval-seconds` | `integer` | `180` | Intervalo entre anuncios | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.prefix` | `string` | `<gold><bold>Nexus</bold></gold> <dark_gray>»</dark_gray> ` | Prefijo del anuncio | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.messages` | `list` | `[<gray>Remember to protect your land with <yellow>/zg</yellow>!</gray>, <gray>Need help? Check out <green>/help</green> or contact staff.</gray>]` | Mensajes rotativos | `/zn chat`, `/zn config`, `/zn reload` |
| `death.prefix` | `string` | `<red>☠ </red>` | Texto delante de cada mensaje de muerte | `/zn chat`, `/zn config`, `/zn reload` |
| `death.message-color` | `string` | `gray` | Color del mensaje de muerte (nombre o #RRGGBB) | `/zn chat`, `/zn config`, `/zn reload` |
| `death.coords-format` | `string` | `<dark_gray> (<x>, <y>, <z>)</dark_gray>` | Texto de las coordenadas de muerte (<x>, <y>, <z>) | `/zn chat`, `/zn config`, `/zn reload` |
| `death.show-coordinates` | `boolean` | `false` | Incluye coordenadas de muerte en los anuncios de fallecimiento | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.format` | `string` | `<yellow><player></yellow><white> <action> [</white><title><white>]</white>` | Mensaje de logro (<player>, <action>, <title>) | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.title-color` | `string` | `green` | Color del nombre del logro | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.challenge-color` | `string` | `dark_purple` | Color del nombre de los desafíos | `/zn chat`, `/zn config`, `/zn reload` |

## `modules/community/clans/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn clans`, `/zn config` |
| `invite-seconds` | `integer` | `120` | Validez de la invitación | `/zn clans`, `/zn config` |
| `naming.min-name-length` | `integer` | `3` | Longitud mínima del nombre de clan aplicada al crear y renombrar | `/zn clans`, `/zn config` |
| `naming.max-name-length` | `integer` | `32` | Longitud máxima del nombre | `/zn clans`, `/zn config` |
| `naming.max-tag-length` | `integer` | `0` | Letras del nombre del clan que muestra la lista TAB; `0` lo muestra entero (el antiguo `6` pasa a `0` con copia de seguridad) | `/zn clans`, `/zn config` |
| `naming.default-color` | `string` | `gold` | Color de la etiqueta de los clanes sin color propio: nombre de color o `#RRGGBB` | `/zn clans`, `/zn config` |
| `membership.max-members` | `integer` | `10` | Máximo de miembros por clan aplicado al invitar y aceptar | `/zn clans`, `/zn config` |
| `membership.creation-cost` | `integer` | `0` | Dinero cobrado al crear un clan, pagado con la economía de Nexus; `0` = gratis. No se cobra con el módulo de economía apagado | `/zn clans`, `/zn config` |
| `gameplay.friendly-fire-default` | `boolean` | `false` | Fuego amigo por defecto | `/zn clans`, `/zn config` |
| `gameplay.home-warmup-seconds` | `integer` | `3` | Segundos de espera antes de teletransportar a `/zn clans home` (`zn.toolkit.bypass.warmup` lo omite) | `/zn clans`, `/zn config` |
| `gameplay.max-allies` | `integer` | `3` | Máximo de clanes aliados permitido al añadir aliados | `/zn clans`, `/zn config` |
| `gameplay.max-rivals` | `integer` | `5` | Máximo de clanes rivales permitido al añadir rivales | `/zn clans`, `/zn config` |
| `chat.format` | `string` | `<gold>[Clan] </gold><yellow><player>: </yellow><white><message>` | Formato de los mensajes del chat de clan | `/zn clans`, `/zn config` |

## `modules/admin/debug/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn debug`, `/zn config` |

## `modules/travel/economy/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo de economía; requiere reiniciar el servidor | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `starting-balance` | `string` | `0` | Saldo con el que empieza cada cuenta nueva | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `decimal-places` | `integer` | `2` | Número de decimales de las cantidades | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `max-balance` | `string` | `1000000000000` | Saldo máximo que puede tener una cuenta | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `min-pay` | `string` | `0.01` | Cantidad mínima de un pago entre jugadores | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `baltop-size` | `integer` | `10` | Puestos que muestra el ranking de saldos | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `vault-provider` | `boolean` | `false` | Registra Nexus como economía de Vault cuando Vault está instalado | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `symbol` | `string` | `""` | Símbolo de la moneda para el formato de cantidades; vacío si no se usa | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `format` | `string` | `{amount} {currency}` | Cómo se escribe una cantidad (marcadores {amount} y {currency}) | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.singular.en` | `string` | `Coin` | Nombre de la moneda en singular para jugadores en inglés | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.singular.es` | `string` | `Moneda` | Nombre de la moneda en singular para jugadores en español | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.plural.en` | `string` | `Coins` | Nombre de la moneda en plural para jugadores en inglés | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.plural.es` | `string` | `Monedas` | Nombre de la moneda en plural para jugadores en español | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |

## `modules/travel/homes/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn homes`, `/zn config` |
| `default-max-homes` | `integer` | `3` | Límite base de hogares personales sin permisos extra | `/zn homes`, `/zn config` |
| `warmup-seconds` | `integer` | `3` | Tiempo de espera previo al teletransporte | `/zn homes`, `/zn config` |
| `cooldown-seconds` | `integer` | `5` | Tiempo de recarga entre teletransportes a hogares | `/zn homes`, `/zn config` |
| `cancel-on-move` | `boolean` | `true` | Cancela el teletransporte si el jugador se mueve | `/zn homes`, `/zn config` |
| `cancel-on-damage` | `boolean` | `true` | Cancela el teletransporte si el jugador recibe daño | `/zn homes`, `/zn config` |

## `modules/admin/integrations/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn integrations`, `/zn config` |
| `discordsrv.enabled` | `boolean` | `false` | Envía avisos del servidor a Discord a través de DiscordSRV | `/zn integrations`, `/zn config` |
| `discordsrv.channel` | `string` | `global` | Canal de juego de DiscordSRV cuyo canal de Discord recibe los avisos | `/zn integrations`, `/zn config` |
| `discordsrv.events.bans` | `boolean` | `true` | Envía los baneos a Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.kicks` | `boolean` | `true` | Envía las expulsiones a Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.joins` | `boolean` | `true` | Envía las entradas de jugadores a Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.quits` | `boolean` | `false` | Envía las salidas de jugadores a Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.clans` | `boolean` | `true` | Envía los cambios de clanes a Discord | `/zn integrations`, `/zn config` |

## `modules/admin/inventory/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn inventory`, `/zn config` |
| `rollback.save-on-death` | `boolean` | `true` | Guarda una copia automática del inventario en memoria al morir | `/zn inventory`, `/zn config` |
| `rollback.save-on-disconnect` | `boolean` | `true` | Guarda una copia automática del inventario en memoria al desconectarse | `/zn inventory`, `/zn config` |
| `rollback.save-on-join` | `boolean` | `false` | Guarda una copia del inventario al entrar | `/zn inventory`, `/zn config` |
| `rollback.save-on-world-change` | `boolean` | `true` | Guarda una copia del inventario al cambiar de mundo | `/zn inventory`, `/zn config` |
| `rollback.max-snapshots-per-player` | `integer` | `20` | Máximo de copias en memoria retenidas por jugador | `/zn inventory`, `/zn config` |
| `rollback.retention-days` | `integer` | `7` | Días máximos de retención antes de purgar copias en memoria | `/zn inventory`, `/zn config` |
| `inspector.allow-modification` | `boolean` | `false` | Permite mover o modificar ítems dentro de `/zn inventory see` y `/zn inventory endersee` | `/zn inventory`, `/zn config` |

## `modules/items/itemedit/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn itemedit`, `/zn config` |
| `lore-lines` | `integer` | `8` | Líneas máximas de lore | `/zn itemedit`, `/zn config` |
| `limits.max-name-length` | `integer` | `64` | Longitud máxima de caracteres aplicada a nombres personalizados de ítems | `/zn itemedit`, `/zn config` |
| `limits.max-lore-line-length` | `integer` | `128` | Longitud máxima de caracteres aplicada por línea de lore | `/zn itemedit`, `/zn config` |
| `formatting.allow-color-codes` | `boolean` | `true` | Permite códigos de color clásicos (`&` y sección) en nombres y lore | `/zn itemedit`, `/zn config` |
| `formatting.allow-minimessage` | `boolean` | `false` | Permite etiquetas MiniMessage en nombres y lore | `/zn itemedit`, `/zn config` |
| `economy.repair-cost` | `integer` | `0` | Niveles de XP cobrados por `/zn repair` sin `zn.admin` (`0` para gratis) | `/zn itemedit`, `/zn config` |

## `modules/accounts/jail/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `default-duration` | `string` | `15m` | Duración de condena por defecto si no se especifica | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `blocked-commands` | `list` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Comandos bloqueados durante el encarcelamiento | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `block-chat` | `boolean` | `true` | Impide hablar y enviar mensajes mientras se esté encarcelado | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `release-to-previous-location` | `boolean` | `true` | Devuelve a la ubicación previa al encarcelamiento al ser liberado | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |

## `modules/community/join/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.fade-in` | `integer` | `10` | Entrada del título, en ticks | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.stay` | `integer` | `80` | Permanencia del título, en ticks | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.fade-out` | `integer` | `10` | Salida del título, en ticks | `/zn join`, `/zn config`, `/zn reload` |
| `chat.enabled` | `boolean` | `true` | Mensajes de primera entrada, entrada y salida | `/zn join`, `/zn config`, `/zn reload` |
| `chat.use-lang-format` | `boolean` | `true` | Usa las líneas pulidas de los archivos de idioma (`join.format.*`, EN/ES); un grupo público las reemplaza | `/zn join`, `/zn config`, `/zn reload` |
| `chat.vanilla-passthrough` | `boolean` | `false` | Mantiene la línea vanilla de entrada/salida y no envía línea de Nexus | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.first-join` | `boolean` | `true` | Anuncia en el chat la primera entrada de un jugador | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.join` | `boolean` | `true` | Anuncia en el chat cada entrada | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.quit` | `boolean` | `true` | Anuncia en el chat cada salida | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-first-join` | `string` | `#FFD166` | Color hex del símbolo de la primera entrada | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-join` | `string` | `#7FD18B` | Color hex del símbolo de entrada | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-quit` | `string` | `#E57373` | Color hex del símbolo de salida | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.name` | `string` | `#FFFFFF` | Color hex del nombre del jugador | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.verb` | `string` | `#B8B8C8` | Color hex de la frase del mensaje | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.extra` | `string` | `#6E6E7E` | Color hex de los detalles añadidos | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.first-join` | `list` | `[]` | Lista pública para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.join` | `list` | `[]` | Lista pública para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.quit` | `list` | `[]` | Lista pública para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.first-join` | `list` | `[]` | Lista privada para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.join` | `list` | `[]` | Lista privada para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.quit` | `list` | `[]` | Lista privada para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `title.enabled` | `boolean` | `false` | Títulos en pantalla | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.first-join` | `list` | `[{'priority': 0, 'title': '&6Welcome to the server!', 'subtitle': '&f<player>&7, have fun'}]` | Título público para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.join` | `list` | `[]` | Título público para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.quit` | `list` | `[]` | Título público para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.first-join` | `list` | `[]` | Título privado para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.join` | `list` | `[]` | Título privado para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.quit` | `list` | `[]` | Título privado para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.enabled` | `boolean` | `false` | Líneas de action bar | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.first-join` | `list` | `[{'priority': 0, 'message': '&6Welcome, &f<player>&6!'}]` | Action bar pública para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.join` | `list` | `[]` | Action bar pública para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.quit` | `list` | `[]` | Action bar pública para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.first-join` | `list` | `[]` | Action bar privada para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.join` | `list` | `[]` | Action bar privada para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.quit` | `list` | `[]` | Action bar privada para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.enabled` | `boolean` | `false` | Sonidos de entrada y salida | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.first-join` | `list` | `[{'priority': 0, 'sound': 'entity.player.levelup', 'volume': 1.0, 'pitch': 1.0}]` | Sonido público para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.join` | `list` | `[{'priority': 0, 'sound': 'entity.experience_orb.pickup', 'volume': 1.0, 'pitch': 1.0}]` | Sonido público para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.quit` | `list` | `[{'priority': 0, 'sound': 'entity.item.pickup', 'volume': 1.0, 'pitch': 0.8}]` | Sonido público para `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.first-join` | `list` | `[]` | Sonido privado para `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.join` | `list` | `[]` | Sonido privado para `join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.quit` | `list` | `[]` | Sonido privado para `quit` | `/zn join`, `/zn config`, `/zn reload` |

## `modules/items/kits/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `enchantments.allow-over-max-level` | `boolean` | `false` | `true` deja que un encantamiento de kit pase el nivel máximo de vanilla (hasta 255); `false` mantiene el máximo de vanilla | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `enchantments.allow-any-item` | `boolean` | `false` | `true` deja poner un encantamiento en cualquier objeto (por ejemplo Filo en un pico); `false` solo en los objetos donde es válido | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `first-join-give` | `boolean` | `true` | `true` entrega los kits marcados como "primera entrada" a un jugador la primera vez que entra; `false` hace que esos kits solo se reclamen a mano | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |

## `modules/community/motd/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn motd`, `/zn config`, `/zn reload` |
| `line-1` | `string` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | <yellow>Survival Server</yellow>` | `/zn motd`, `/zn config`, `/zn reload` |
| `line-2` | `string` | `<gray>Welcome to our server!</gray>` | Línea inferior del MOTD en la lista multijugador | `/zn motd`, `/zn config`, `/zn reload` |
| `icon-file` | `string` | `server-icon.png` | Icono PNG de 64x64 ubicado en `modules/community/motd/icons/` | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.maintenance.line-1` | `string` | `<red><bold>Server Maintenance</bold></red>` | Línea 1 del perfil `maintenance` (`presets.maintenance`) | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.maintenance.line-2` | `string` | `<gray>We are currently updating. Back soon!</gray>` | Línea 2 del perfil `maintenance` | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.event.line-1` | `string` | `<gold><bold>Special Weekend Event!</bold></gold>` | Línea 1 del perfil `event` (`presets.event`) | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.event.line-2` | `string` | `<yellow>Double XP active right now! Join in!</yellow>` | Línea 2 del perfil `event` | `/zn motd`, `/zn config`, `/zn reload` |

## `modules/admin/servercontrol/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn servercontrol`, `/zn config` |
| `default-delay-seconds` | `integer` | `30` | Tiempo de cuenta regresiva por defecto antes de detener o reiniciar | `/zn servercontrol`, `/zn config` |
| `broadcast.chat` | `boolean` | `true` | Transmite los avisos de cuenta regresiva al chat público | `/zn servercontrol`, `/zn config` |
| `broadcast.title` | `boolean` | `true` | Muestra alertas de título y subtítulo en pantalla | `/zn servercontrol`, `/zn config` |
| `broadcast.actionbar` | `boolean` | `true` | Envía alertas en la barra de acción | `/zn servercontrol`, `/zn config` |
| `broadcast.bossbar` | `boolean` | `true` | Renderiza el progreso de cuenta regresiva en una barra de jefe | `/zn servercontrol`, `/zn config` |
| `broadcast.bossbar-color` | `string` | `red` | Color de la barra de jefe: pink, blue, red, green, yellow, purple o white | `/zn servercontrol`, `/zn config` |
| `restart_eta_seconds` | `integer` | `60` | Segundos que se muestran como `<eta>` en la pantalla de reinicio | `/zn servercontrol`, `/zn config` |
| `restart-script` | `string` | `""` | Script que se lanza cuando el servidor se apaga con `/zn servercontrol restart` (vacío = `start.bat` en Windows, `start.sh` en el resto; si falta, el script de `spigot.yml`; si no hay ninguno, el servidor solo se detiene) | `/zn servercontrol`, `/zn config` |

## `modules/community/tab/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Etiqueta de clan en la lista de jugadores (<clan>) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping-format` | `string` | ` (<ping>ms)` | Texto del ping junto al nombre (<ping>) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.good-below` | `integer` | `60` | Un ping menor que este valor (ms) se considera bueno | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.ok-below` | `integer` | `140` | Un ping menor que este valor (ms) se considera aceptable | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.good` | `string` | `green` | Color de un ping bueno (nombre o #RRGGBB) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.ok` | `string` | `yellow` | Color de un ping aceptable | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.bad` | `string` | `red` | Color de un ping malo | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.enabled` | `boolean` | `true` | Activa o desactiva el renderizado de encabezado y pie en el tabulador | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.update-interval-ticks` | `integer` | `20` | Intervalo de actualización en ticks del servidor para el tabulador | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.colorize-ping` | `boolean` | `true` | Colorea el marcador `<ping>` según la latencia del jugador | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.sort-by-group-weight` | `boolean` | `true` | Ordena la lista por el peso del grupo principal de LuckPerms y luego por nombre | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.afk-tag` | `string` | `<gray>[AFK]</gray>` | Marca tras el nombre de los ausentes; vacía para ocultarla | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.show-suffix` | `boolean` | `true` | Añade el sufijo de LuckPerms tras el nombre | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.nametag-color-admin` | `string` | `""` | Color del nombre de los administradores sobre la cabeza y en el chat (un nombre de color de Minecraft como `red` o `gold`); vacío = sin color | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.nametag-color-default` | `string` | `""` | Color del nombre de los demás jugadores (un nombre de color de Minecraft como `gray`); vacío = sin color | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.header` | `list` | `[<gold><bold>Zelly's Nexus</bold></gold>, <gray><players_label> <green><online></green>/<white><max></white></gray>]` | Líneas MiniMessage configuradas para el encabezado del tabulador | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.footer` | `list` | `[<gray>Ping: <green><ping>ms</green> <dark_gray>| <gray>TPS: <green><tps></green></gray>]` | Líneas MiniMessage configuradas para el pie del tabulador | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.duration-ticks` | `integer` | `200` | Duración en ticks de los anuncios con `/zn tab bossbar <texto>` | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.color` | `string` | `BLUE` | Color de barra de jefe usado por `/zn tab bossbar <texto>` | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.overlay` | `string` | `PROGRESS` | Estilo de división usado por `/zn tab bossbar <texto>` | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.enabled` | `boolean` | `false` | Muestra siempre una barra de jefe | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.text` | `string` | `<aqua>Welcome, <player></aqua> <gray>\| <white><world></white></gray>` | Texto de la barra fija (admite <player>, <online>, <ping> y más) | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.color` | `string` | `BLUE` | Color de la barra fija | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.overlay` | `string` | `PROGRESS` | Divisiones de la barra fija (PROGRESS, NOTCHED_6, 10, 12 o 20) | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.progress` | `number` | `1.0` | Relleno de la barra fija, de 0.0 a 1.0 | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.worlds` | `object` | `{}` | Ajustes propios de la barra fija por mundo | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.enabled` | `boolean` | `false` | Muestra el marcador lateral (no disponible en Folia) | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.update-interval-ticks` | `integer` | `20` | Ticks entre actualizaciones del marcador y la barra fija (mínimo 10) | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.title` | `string` | `<gold><bold>Zelly's Nexus</bold></gold>` | Título del marcador lateral | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.lines` | `list` | `[<gray>Player: <white><player></white></gray>, <gray>World: <white><world></white></gray>, <gray>Online: <green><online></green>/<white><max></white></gray>, <gray>Ping: <green><ping>ms</green></gray>]` | Líneas del marcador lateral | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.worlds` | `object` | `{}` | Ajustes propios del marcador por mundo | `/zn tab`, `/zn config`, `/zn reload` |

## `modules/travel/toolkit/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn toolkit`, `/zn config` |
| `near-radius` | `integer` | `100` | Radio de la lista de jugadores cercanos | `/zn toolkit`, `/zn config` |
| `burn-ticks` | `integer` | `100` | Duración del efecto de quemadura | `/zn toolkit`, `/zn config` |
| `tpa-timeout-seconds` | `integer` | `120` | Tiempo máximo de una solicitud de teletransporte | `/zn toolkit`, `/zn config` |
| `teleport.warmup-seconds` | `integer` | `3` | Segundos de espera antes de teletransportes a spawn, `/zn back` y `/zn rtp` (`zn.toolkit.bypass.warmup` lo omite) | `/zn toolkit`, `/zn config` |
| `teleport.cancel-on-move` | `boolean` | `true` | Cancela la espera de teletransporte del toolkit si el jugador se mueve de bloque | `/zn toolkit`, `/zn config` |
| `teleport.cancel-on-damage` | `boolean` | `true` | Cancela la espera de teletransporte del toolkit si el jugador recibe daño | `/zn toolkit`, `/zn config` |
| `teleport.safe-landing` | `boolean` | `true` | Activado: antes de teletransportar a una casa, warp, /back o spawn se comprueba el lugar y se mueve al sitio seguro más cercano, o se rechaza el teletransporte. Desactivado: el jugador aparece exactamente donde se guardó | `/zn toolkit`, `/zn config` |
| `teleport.safe-landing-radius` | `integer` | `3` | A cuántos bloques alrededor del lugar guardado se busca un sitio seguro. 0 comprueba solo el lugar exacto; el máximo es 8 | `/zn toolkit`, `/zn config` |
| `spawn.on-first-join` | `boolean` | `false` | Teletransporta al jugador al spawn guardado en su primer ingreso | `/zn toolkit`, `/zn config` |
| `spawn.on-death` | `boolean` | `false` | Establece el punto de reaparición en el spawn guardado al morir | `/zn toolkit`, `/zn config` |
| `back.save-on-death` | `boolean` | `true` | Guarda la ubicación de muerte como destino para `/zn back` | `/zn toolkit`, `/zn config` |
| `back.cooldown-seconds` | `integer` | `10` | Enfriamiento en segundos entre usos de `/zn back` (`zn.toolkit.bypass.cooldown` lo omite) | `/zn toolkit`, `/zn config` |
| `back.open-to-all` | `boolean` | `true` | `true`: todos los jugadores pueden usar `/zn back`; `false`: solo operadores (permiso `zn.teleport.back`). El cambio se aplica al recargar | `/zn toolkit`, `/zn config` |
| `rtp.rtp-min` | `integer` | `-1000` | Coordenada mínima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` | `/zn toolkit`, `/zn config` |
| `rtp.rtp-max` | `integer` | `1000` | Coordenada máxima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` | `/zn toolkit`, `/zn config` |
| `rtp.cooldown-seconds` | `integer` | `60` | Enfriamiento en segundos entre usos de `/zn rtp` (`zn.toolkit.bypass.cooldown` lo omite) | `/zn toolkit`, `/zn config` |
| `afk.auto-minutes` | `integer` | `5` | Minutos sin actividad para marcar a un jugador como ausente; 0 lo desactiva | `/zn toolkit`, `/zn config` |
| `afk.broadcast` | `boolean` | `false` | Anuncia a todos cuando alguien se ausenta o vuelve | `/zn toolkit`, `/zn config` |
| `nick.max-length` | `integer` | `16` | Caracteres máximos de un apodo | `/zn toolkit`, `/zn config` |
| `mail.notify-on-join` | `boolean` | `true` | Avisa al entrar si hay correo sin leer | `/zn toolkit`, `/zn config` |

## `modules/travel/trades/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo de comercio; requiere reiniciar el servidor | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `max_distance` | `number` | `10.0` | Unidad: bloques; 0 = sin límite | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `timeout_seconds` | `integer` | `120` | Segundos antes de cancelar un comercio sin completar | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `confirm_delay_seconds` | `integer` | `3` | Segundos de espera antes de poder confirmar | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `request_cooldown_seconds` | `integer` | `10` | Segundos entre dos solicitudes de comercio | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `allow_money` | `boolean` | `true` | Permite ofrecer dinero en un comercio | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `blocked_items` | `list` | `[BEDROCK, BARRIER, COMMAND_BLOCK, CHAIN_COMMAND_BLOCK, REPEATING_COMMAND_BLOCK, COMMAND_BLOCK_MINECART, STRUCTURE_BLOCK, STRUCTURE_VOID, JIGSAW, DEBUG_STICK]` | Nombres de materiales separados por comas | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `worlds` | `list` | `[*]` | Nombres de mundos separados por comas; * = todos | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `log_view_lines` | `integer` | `20` | Unidad: líneas (1 a 200) | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |

## `modules/admin/updater/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento; la comprobación la controla `check-on-boot` | `/zn updater`, `/zn config` |
| `check-on-boot` | `boolean` | `true` | Comprueba etiquetas nuevas en GitHub al arrancar cuando el módulo está activado | `/zn updater`, `/zn config` |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Nexus` | Repositorio de GitHub donde se buscan las versiones publicadas | `/zn updater`, `/zn config` |

## `modules/travel/warps/config.yml`

| Clave | Tipo | Por defecto | Para que sirve | Comando / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento | `/zn warps`, `/zn config` |
| `warmup-seconds` | `integer` | `3` | Tiempo de espera previo al teletransporte | `/zn warps`, `/zn config` |
| `cancel-on-move` | `boolean` | `true` | Cancela el teletransporte si el jugador se mueve | `/zn warps`, `/zn config` |
| `cancel-on-damage` | `boolean` | `true` | Cancela el teletransporte si el jugador recibe daño | `/zn warps`, `/zn config` |
| `per-warp-permission` | `boolean` | `false` | Exige `zn.warps.<warp>` en lugar de `zn.warps.use` global | `/zn warps`, `/zn config` |
| `holograms.enabled` | `boolean` | `false` | Muestra hologramas en warps y spawns | `/zn warps`, `/zn config` |
| `holograms.warps` | `boolean` | `true` | Holograma sobre cada warp | `/zn warps`, `/zn config` |
| `holograms.spawn` | `boolean` | `true` | Holograma sobre el spawn de cada mundo | `/zn warps`, `/zn config` |
| `holograms.height` | `number` | `2.2` | Altura del holograma en bloques sobre el punto | `/zn warps`, `/zn config` |
