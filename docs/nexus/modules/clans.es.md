---
title: Clans (Clanes)
zp_module: clans
zp_plugin: nexus
zp_group: "Comunidad y chat"
zp_enabled: "true"
zp_file: modules/community/clans/config.yml
zp_where: "/zn config clans"
---

# Clans (Clanes)

## Qué hace

<div class="zp-quick" markdown="1">

Permite que los jugadores formen clanes con invitaciones, rangos, bases, alianzas, rivalidades y guerras.

Creación de clanes, invitaciones, rangos, bases de clan, alianzas, rivalidades, guerras, control de fuego amigo, tablón interno, estandarte, estadísticas/miembros y etiquetas en chat/tabulador.

</div>

## Permisos

`zn.clans.player` (everyone), `zn.admin` (operators, required for `verify`, `ban`, `unban`, `globalff`)

## Comandos

`/zn clans <action>` (`create`, `disband`, `invite`, `accept`, `kick`, `leave`, `ally`, `rival`, `war`, `rank`, `home`, `home-set`, `description`, `verify`, `ban`, `unban`, `ff`, `clanff`, `globalff`, `bb`, `stats`, `roster`, `list`, `lookup`, `regroup`, `trust`, `untrust`, `mute`, `setbanner`, `kills`, `mostkilled`, `coords`, `vitals`, `rivalries`, `profile`, `rename`, `locale`, `help`, `menu`)

## Menús y diálogos

Panel de clan en Paper Dialog (`/zn clans` o `/zn clans menu`), formularios Floodgate y pestaña Clanes del panel `K` del mod de cliente.

<figure class="zp-shot" markdown="1">

![Menú de clanes](../../assets/images/shots/es/clans-menu.png)

<figcaption>Menú de clanes</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo para editar la descripción del clan](../../assets/images/shots/es/clans-description.png)

<figcaption>Diálogo para editar la descripción del clan</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Lista de miembros del clan con rangos](../../assets/images/shots/es/clans-members.png)

<figcaption>Lista de miembros del clan con rangos</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config clans` (diálogo de configuración del módulo) o editando `modules/community/clans/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `invite-seconds` | `integer` | `120` | Validez de la invitación |
| `naming.min-name-length` | `integer` | `3` | Longitud mínima del nombre de clan aplicada al crear y renombrar |
| `naming.max-name-length` | `integer` | `32` | Longitud máxima del nombre |
| `naming.max-tag-length` | `integer` | `0` | Letras del nombre del clan que muestra la lista TAB; `0` lo muestra entero |
| `naming.default-color` | `string` | `gold` | Color de la etiqueta de los clanes sin color propio: nombre de color o `#RRGGBB` |
| `membership.max-members` | `integer` | `10` | Máximo de miembros por clan aplicado al invitar y aceptar |
| `membership.creation-cost` | `integer` | `0` | Dinero cobrado al crear un clan, pagado con la economía de Nexus; `0` = gratis. No se cobra con el módulo de economía apagado |
| `gameplay.friendly-fire-default` | `boolean` | `false` | Fuego amigo por defecto |
| `gameplay.home-warmup-seconds` | `integer` | `3` | Segundos de espera antes de teletransportar a `/zn clans home` (`zn.toolkit.bypass.warmup` lo omite) |
| `gameplay.max-allies` | `integer` | `3` | Máximo de clanes aliados permitido al añadir aliados |
| `gameplay.max-rivals` | `integer` | `5` | Máximo de clanes rivales permitido al añadir rivales |
| `chat.format` | `string` | `<gold>[Clan] </gold><yellow><player>: </yellow><white><message>` | Formato de los mensajes del chat de clan |

## Dónde se guardan los datos

`modules/community/clans/config.yml`, `data/community/clans/clans.yml`

## Límites y verificación

Todos los comandos de `/zn clans` son exclusivos de jugadores. `naming.min-name-length`, `naming.max-tag-length`, `membership.max-members`, `gameplay.home-warmup-seconds`, `gameplay.max-allies` y `gameplay.max-rivals` se aplican desde `modules/community/clans/config.yml` con mensajes de límite localizados; `membership.creation-cost` se valida como entero no negativo y permanece inactivo hasta integrar economía.

## Ver también

- Grupo: **Comunidad y chat** ([chat](chat.md), [join](join.md), [tab](tab.md), [motd](motd.md))
- [Referencia de configuración](../../reference/nexus.md)
