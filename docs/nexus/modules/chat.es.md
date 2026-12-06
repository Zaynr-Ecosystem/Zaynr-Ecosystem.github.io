---
title: Chat
zp_module: chat
zp_plugin: nexus
zp_group: "Comunidad y chat"
zp_enabled: "true"
zp_file: modules/community/chat/config.yml
zp_where: "/zn config chat"
---

# Chat

## Qué hace

<div class="zp-quick" markdown="1">

Gestiona el chat del servidor: canales local y global, formatos por grupo, menciones, filtros de spam y anuncios programados.

Canales local y global entre mundos, formato MiniMessage por grupo (admin/mod/vip), marcadores interactivos `[item]`/`[inv]`/`[ender]`, avisos de mención `@jugador`, filtros de mayúsculas/duplicados/enfriamiento/palabras bloqueadas, anuncios programados y opción de coordenadas al morir (`death.show-coordinates: false`).

</div>

## Permisos

`zn.chat.toggle` (everyone), `zn.chat.shout`, `zn.chat.admin.clear`, `zn.chat.admin.mute`, `zn.chat.color`, `zn.chat.minimessage`, `zn.chat.bypass.cooldown`, `zn.chat.bypass.mute`, `zn.chat.bypass.clear` (operators)

## Comandos

`/zn chat [menu|shout [on|off]|toggle]`

## Menús y diálogos

Menú de chat mediante Paper Dialog (`/zn chat`) o formulario Floodgate en Bedrock.

<figure class="zp-shot" markdown="1">

![Diálogo de chat con color de nombre y prefijo](../../assets/images/shots/es/chat-format.png)

<figcaption>Diálogo de chat con color de nombre y prefijo</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Vista previa de una línea de chat con etiqueta de clan y nombre de color](../../assets/images/shots/es/chat-preview-line.png)

<figcaption>Vista previa de una línea de chat con etiqueta de clan y nombre de color</figcaption>

</figure>

## Línea de chat y etiqueta de clan

- La línea por defecto es limpia: `[Clan] Nombre: mensaje` para un jugador con clan y `Nombre: mensaje` para el resto. `<tag>` es la etiqueta del clan (con el color de `formatting.clan-tag-format`) y queda vacía sin clan. `<channel>` es el marcador del canal (`formatting.channel-marker.*`), vacío en el chat global por defecto. Los grupos de rango conservan solo un color alrededor de `<player>`.
- En los servidores que vienen de una versión anterior, las plantillas originales (`[G-Admin]`, `[L]`, `[G]` y las de Mod y VIP) se reescriben una vez, con copia en `backups/`. Una plantilla que editaste no se toca nunca.
- **Cambiar el nombre rojo de admin.** Abre `/zn config chat` (Hub de admin > Editor de config > chat) y elige **Admin: formato global**, o edita `modules/community/chat/config.yml`, clave `formatting.groups.admin.global-format`. Por defecto es `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>`: cambia `red` por otro color (`gold`, `#55FFFF`) o quita `<red>` y `</red>` para un nombre simple. Haz lo mismo con **Admin: formato local** y ejecuta `/zn reload` si editaste el archivo. Antes: `[G-Admin] Steve » hola` en rojo. Después: `[Clan] Steve: hola` con el nombre en tu color.

## Opciones

Todas las opciones se cambian en el juego con `/zn config chat` (diálogo de configuración del módulo) o editando `modules/community/chat/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `channels.default-channel` | `string` | `global` | Canal por defecto |
| `channels.local-radius` | `integer` | `100` | Radio del chat local |
| `channels.shout-prefix` | `string` | `!` | Prefijo que envía al servidor entero |
| `channels.shout-permission` | `string` | `zn.chat.shout` | Nodo de permiso exigido para el prefijo `!` y `/zn chat shout` (respaldo `zn.chat.shout`) |
| `formatting.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Etiqueta de clan en el chat (MiniMessage; <clan> es el nombre del clan) |
| `formatting.item-display-format` | `string` | `<aqua>[<item> x<amount>]</aqua>` | Cómo se muestra [item] en el chat (<item> y <amount>) |
| `formatting.channel-marker.global` | `string` | `""` | Texto de <channel> en el chat global. Vacío por defecto (línea limpia); usa <gold>[G] </gold> para volver a mostrar [G] |
| `formatting.channel-marker.local` | `string` | `<dark_gray>[L] </dark_gray>` | Texto de <channel> en el chat local (MiniMessage, puede estar vacío) |
| `formatting.local-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | Formato MiniMessage local |
| `formatting.global-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | Formato MiniMessage global |
| `formatting.player-hover` | `list` | `[<gold><bold><player></bold></gold>, <gray>Rank: <yellow><group></yellow>, <gray>Ping: <green><ping>ms</green>, <gray>World: <aqua><world></aqua>, , <yellow>Click to send a private message.]` | Información al pasar el ratón |
| `formatting.player-click.action` | `string` | `SUGGEST_COMMAND` | Acción al hacer clic |
| `formatting.player-click.value` | `string` | `/msg <player> ` | Valor de la acción |
| `formatting.groups.admin.priority` | `integer` | `100` | Prioridad del grupo |
| `formatting.groups.admin.permission` | `string` | `zn.chat.group.admin` | Permiso del grupo |
| `formatting.groups.admin.local-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Formato local |
| `formatting.groups.admin.global-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Formato global |
| `formatting.groups.admin.player-hover` | `list` | `[<dark_red><bold>ADMINISTRATOR</bold></dark_red>, <gray>Player: <white><player></white>, <gray>Rank: <red><group></red>, <gray>Ping: <green><ping>ms</green>, , <yellow>Click to suggest /msg]` | Información del grupo |
| `formatting.groups.admin.player-click.action` | `string` | `SUGGEST_COMMAND` | Acción del grupo |
| `formatting.groups.admin.player-click.value` | `string` | `/msg <player> ` | Valor de la acción |
| `formatting.groups.mod.priority` | `integer` | `80` | Prioridad del grupo |
| `formatting.groups.mod.permission` | `string` | `zn.chat.group.mod` | Permiso del grupo |
| `formatting.groups.mod.local-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Formato local |
| `formatting.groups.mod.global-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Formato global |
| `formatting.groups.vip.priority` | `integer` | `50` | Prioridad del grupo |
| `formatting.groups.vip.permission` | `string` | `zn.chat.group.vip` | Permiso del grupo |
| `formatting.groups.vip.local-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | Formato local |
| `formatting.groups.vip.global-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | Formato global |
| `placeholders.item.enabled` | `boolean` | `true` | `[item]` y `[i]` |
| `placeholders.inventory.enabled` | `boolean` | `true` | `[inv]` |
| `placeholders.inventory.format` | `string` | `<gold>[Inventory]</gold>` | Formato del marcador |
| `placeholders.inventory.hover` | `string` | `<yellow>Click to inspect inventory</yellow>` | Texto de ayuda |
| `placeholders.inventory.command` | `string` | `/zn inventory see <player>` | Comando al hacer clic |
| `placeholders.enderchest.enabled` | `boolean` | `true` | `[ender]` |
| `placeholders.enderchest.format` | `string` | `<light_purple>[EnderChest]</light_purple>` | Formato del marcador |
| `placeholders.enderchest.hover` | `string` | `<yellow>Click to inspect ender chest</yellow>` | Texto de ayuda |
| `placeholders.enderchest.command` | `string` | `/zn inventory endersee <player>` | Comando al hacer clic |
| `mentions.enabled` | `boolean` | `true` | Menciones de jugadores |
| `mentions.format` | `string` | `<yellow><bold>@<target></bold></yellow>` | Formato de mención |
| `mentions.sound.enabled` | `boolean` | `true` | Sonido al mencionar |
| `mentions.sound.type` | `string` | `block.note_block.bell` | Sonido |
| `mentions.sound.volume` | `number` | `1.0` | Volumen |
| `mentions.sound.pitch` | `number` | `1.5` | Tono |
| `mentions.actionbar.enabled` | `boolean` | `true` | Aviso en action bar |
| `mentions.actionbar.message` | `string` | `<yellow><bold><player></bold> mentioned you in chat!</yellow>` | Texto del aviso |
| `moderation.cooldown-seconds` | `number` | `1.5` | Enfriamiento del chat |
| `moderation.cooldown-bypass-permission` | `string` | `zn.chat.bypass.cooldown` | Permiso para saltarlo |
| `moderation.anti-duplicate.enabled` | `boolean` | `true` | Bloquea mensajes repetidos |
| `moderation.anti-caps.enabled` | `boolean` | `true` | Bloquea mayúsculas excesivas |
| `moderation.anti-caps.min-message-length` | `integer` | `6` | Longitud mínima para revisar mayúsculas |
| `moderation.anti-caps.max-caps-percent` | `integer` | `60` | Porcentaje máximo de mayúsculas |
| `moderation.swear-filter.enabled` | `boolean` | `false` | Filtro de palabras |
| `moderation.swear-filter.block-message` | `boolean` | `false` | Bloquear en lugar de censurar |
| `moderation.swear-filter.censor-replacement` | `string` | `****` | Texto de censura |
| `moderation.swear-filter.blocked-words` | `list` | `[]` | Lista de palabras bloqueadas |
| `announcements.enabled` | `boolean` | `false` | Anuncios programados |
| `announcements.interval-seconds` | `integer` | `180` | Intervalo entre anuncios |
| `announcements.prefix` | `string` | `<gold><bold>Nexus</bold></gold> <dark_gray>»</dark_gray> ` | Prefijo del anuncio |
| `announcements.messages` | `list` | `[<gray>Remember to protect your land with <yellow>/zg</yellow>!</gray>, <gray>Need help? Check out <green>/help</green> or contact staff.</gray>]` | Mensajes rotativos |
| `death.prefix` | `string` | `<red>☠ </red>` | Texto delante de cada mensaje de muerte |
| `death.message-color` | `string` | `gray` | Color del mensaje de muerte (nombre o #RRGGBB) |
| `death.coords-format` | `string` | `<dark_gray> (<x>, <y>, <z>)</dark_gray>` | Texto de las coordenadas de muerte (<x>, <y>, <z>) |
| `death.show-coordinates` | `boolean` | `false` | Incluye coordenadas de muerte en los anuncios de fallecimiento |
| `advancement.format` | `string` | `<yellow><player></yellow><white> <action> [</white><title><white>]</white>` | Mensaje de logro (<player>, <action>, <title>) |
| `advancement.title-color` | `string` | `green` | Color del nombre del logro |
| `advancement.challenge-color` | `string` | `dark_purple` | Color del nombre de los desafíos |

## Dónde se guardan los datos

`modules/community/chat/config.yml` (channel toggle and mute state live in memory)

## Límites y verificación

`channels.shout-permission` se comprueba en el prefijo `!` y en `/zn chat shout` (respaldo `zn.chat.shout`). Los marcadores dinámicos (nombres de jugador, nombres y etiquetas de clan, grupos, mundos, alias de mundo, menciones y variables de entrada/baneo/whitelist) se sustituyen como texto literal sin interpretar para evitar la inyección de etiquetas MiniMessage.

## Ver también

- Grupo: **Comunidad y chat** ([join](join.md), [clans](clans.md), [tab](tab.md), [motd](motd.md))
- [Referencia de configuración](../../reference/nexus.md)
