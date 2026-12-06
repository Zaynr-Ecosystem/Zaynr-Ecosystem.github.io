---
title: Tab (Lista de Jugadores)
zp_module: tab
zp_plugin: nexus
zp_group: "Comunidad y chat"
zp_enabled: "true"
zp_file: modules/community/tab/config.yml
zp_where: "/zn config tab"
---

# Tab (Lista de Jugadores)

## Qué hace

<div class="zp-quick" markdown="1">

Diseña la lista de jugadores: cabecera, pie, formatos de nombre por grupo, ping, TPS y número de jugadores.

Renderiza encabezado/pie de la lista de jugadores y formatos de nombre/tabulador con prioridades por grupo, latencia, TPS/jugadores, alias de mundo y etiquetas de clan opcionales.

</div>

## Permisos

none (everyone) for `menu`, `info`, `toggle`; `zn.admin.reload` (operators) for `reload`

## Comandos

`/zn tab [menu|info|placeholders|toggle|reload]`

## Menús y diálogos

Panel de tabulador en Paper Dialog (`/zn tab` o `/zn tab menu`).

<figure class="zp-shot" markdown="1">

![Ajustes de color de la lista de jugadores](../../assets/images/shots/es/tab-colors.png)

<figcaption>Ajustes de color de la lista de jugadores</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config tab` (diálogo de configuración del módulo) o editando `modules/community/tab/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `tablist.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Etiqueta de clan en la lista de jugadores (<clan>) |
| `tablist.ping-format` | `string` | ` (<ping>ms)` | Texto del ping junto al nombre (<ping>) |
| `tablist.ping.good-below` | `integer` | `60` | Un ping menor que este valor (ms) se considera bueno |
| `tablist.ping.ok-below` | `integer` | `140` | Un ping menor que este valor (ms) se considera aceptable |
| `tablist.ping.colors.good` | `string` | `green` | Color de un ping bueno (nombre o #RRGGBB) |
| `tablist.ping.colors.ok` | `string` | `yellow` | Color de un ping aceptable |
| `tablist.ping.colors.bad` | `string` | `red` | Color de un ping malo |
| `tablist.enabled` | `boolean` | `true` | Activa o desactiva el renderizado de encabezado y pie en el tabulador |
| `tablist.update-interval-ticks` | `integer` | `20` | Intervalo de actualización en ticks del servidor para el tabulador |
| `tablist.colorize-ping` | `boolean` | `true` | Colorea el marcador `<ping>` según la latencia del jugador |
| `tablist.sort-by-group-weight` | `boolean` | `true` | Ordena la lista por el peso del grupo principal de LuckPerms y luego por nombre |
| `tablist.afk-tag` | `string` | `<gray>[AFK]</gray>` | Marca tras el nombre de los ausentes; vacía para ocultarla |
| `tablist.show-suffix` | `boolean` | `true` | Añade el sufijo de LuckPerms tras el nombre |
| `tablist.nametag-color-admin` | `string` | `""` | Color del nombre de los administradores sobre la cabeza y en el chat (un nombre de color de Minecraft como `red` o `gold`); vacío = sin color |
| `tablist.nametag-color-default` | `string` | `""` | Color del nombre de los demás jugadores (un nombre de color de Minecraft como `gray`); vacío = sin color |
| `tablist.header` | `list` | `[<gold><bold>Zelly's Nexus</bold></gold>, <gray><players_label> <green><online></green>/<white><max></white></gray>]` | Líneas MiniMessage configuradas para el encabezado del tabulador |
| `tablist.footer` | `list` | `[<gray>Ping: <green><ping>ms</green> <dark_gray>| <gray>TPS: <green><tps></green></gray>]` | Líneas MiniMessage configuradas para el pie del tabulador |
| `bossbar.duration-ticks` | `integer` | `200` | Duración en ticks de los anuncios con `/zn tab bossbar <texto>` |
| `bossbar.color` | `string` | `BLUE` | Color de barra de jefe usado por `/zn tab bossbar <texto>` |
| `bossbar.overlay` | `string` | `PROGRESS` | Estilo de división usado por `/zn tab bossbar <texto>` |
| `bossbar.persistent.enabled` | `boolean` | `false` | Muestra siempre una barra de jefe |
| `bossbar.persistent.text` | `string` | `<aqua>Welcome, <player></aqua> <gray>\| <white><world></white></gray>` | Texto de la barra fija (admite <player>, <online>, <ping> y más) |
| `bossbar.persistent.color` | `string` | `BLUE` | Color de la barra fija |
| `bossbar.persistent.overlay` | `string` | `PROGRESS` | Divisiones de la barra fija (PROGRESS, NOTCHED_6, 10, 12 o 20) |
| `bossbar.persistent.progress` | `number` | `1.0` | Relleno de la barra fija, de 0.0 a 1.0 |
| `bossbar.persistent.worlds` | `object` | `{}` | Ajustes propios de la barra fija por mundo |
| `scoreboard.enabled` | `boolean` | `false` | Muestra el marcador lateral (no disponible en Folia) |
| `scoreboard.update-interval-ticks` | `integer` | `20` | Ticks entre actualizaciones del marcador y la barra fija (mínimo 10) |
| `scoreboard.title` | `string` | `<gold><bold>Zelly's Nexus</bold></gold>` | Título del marcador lateral |
| `scoreboard.lines` | `list` | `[<gray>Player: <white><player></white></gray>, <gray>World: <white><world></white></gray>, <gray>Online: <green><online></green>/<white><max></white></gray>, <gray>Ping: <green><ping>ms</green></gray>]` | Líneas del marcador lateral |
| `scoreboard.worlds` | `object` | `{}` | Ajustes propios del marcador por mundo |

## Dónde se guardan los datos

`modules/community/tab/config.yml`

## Límites y verificación

La consulta de alias de mundo vía Multiverse-Core dentro de Tab está implementada por reflexión con pruebas simuladas, sin verificar frente a un jar real de Multiverse-Core.

## Ver también

- Grupo: **Comunidad y chat** ([chat](chat.md), [join](join.md), [clans](clans.md), [motd](motd.md))
- [Referencia de configuración](../../reference/nexus.md)
