---
title: Join (Ingresos y Salidas)
zp_module: join
zp_plugin: nexus
zp_group: "Comunidad y chat"
zp_enabled: "true"
zp_file: modules/community/join/config.yml
zp_where: "/zn config join"
---

# Join (Ingresos y Salidas)

## Qué hace

<div class="zp-quick" markdown="1">

Elige qué ven y oyen los jugadores cuando alguien entra, sale o llega por primera vez.

Mensajes configurables multicanal para primer ingreso, entrada y salida (chat, títulos, barra de acción y sonidos) con prioridades/permisos y contador persistente de ingresos únicos.

</div>

## Permisos

`zn.admin` (operators) for `/zn join` management; optional `permission` keys inside configured join/quit entries

## Comandos

`/zn join <menu|stats|test>`

## Menús y diálogos

Vista previa y panel de gestión en Paper Dialog (`/zn join menu`).

## Opciones

Todas las opciones se cambian en el juego con `/zn config join` (diálogo de configuración del módulo) o editando `modules/community/join/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `title-fade.fade-in` | `integer` | `10` | Entrada del título, en ticks |
| `title-fade.stay` | `integer` | `80` | Permanencia del título, en ticks |
| `title-fade.fade-out` | `integer` | `10` | Salida del título, en ticks |
| `chat.enabled` | `boolean` | `true` | Mensajes de primera entrada, entrada y salida |
| `chat.use-lang-format` | `boolean` | `true` | Usa las líneas pulidas de los archivos de idioma (`join.format.*`, EN/ES); un grupo público las reemplaza |
| `chat.vanilla-passthrough` | `boolean` | `false` | Mantiene la línea vanilla de entrada/salida y no envía línea de Nexus |
| `chat.events.first-join` | `boolean` | `true` | Anuncia en el chat la primera entrada de un jugador |
| `chat.events.join` | `boolean` | `true` | Anuncia en el chat cada entrada |
| `chat.events.quit` | `boolean` | `true` | Anuncia en el chat cada salida |
| `chat.colors.symbol-first-join` | `string` | `#FFD166` | Color hex del símbolo de la primera entrada |
| `chat.colors.symbol-join` | `string` | `#7FD18B` | Color hex del símbolo de entrada |
| `chat.colors.symbol-quit` | `string` | `#E57373` | Color hex del símbolo de salida |
| `chat.colors.name` | `string` | `#FFFFFF` | Color hex del nombre del jugador |
| `chat.colors.verb` | `string` | `#B8B8C8` | Color hex de la frase del mensaje |
| `chat.colors.extra` | `string` | `#6E6E7E` | Color hex de los detalles añadidos |
| `chat.public.first-join` | `list` | `[]` | Lista pública para `first-join` |
| `chat.public.join` | `list` | `[]` | Lista pública para `join` |
| `chat.public.quit` | `list` | `[]` | Lista pública para `quit` |
| `chat.private.first-join` | `list` | `[]` | Lista privada para `first-join` |
| `chat.private.join` | `list` | `[]` | Lista privada para `join` |
| `chat.private.quit` | `list` | `[]` | Lista privada para `quit` |
| `title.enabled` | `boolean` | `false` | Títulos en pantalla |
| `title.public.first-join` | `list` | `[{'priority': 0, 'title': '&6Welcome to the server!', 'subtitle': '&f<player>&7, have fun'}]` | Título público para `first-join` |
| `title.public.join` | `list` | `[]` | Título público para `join` |
| `title.public.quit` | `list` | `[]` | Título público para `quit` |
| `title.private.first-join` | `list` | `[]` | Título privado para `first-join` |
| `title.private.join` | `list` | `[]` | Título privado para `join` |
| `title.private.quit` | `list` | `[]` | Título privado para `quit` |
| `actionbar.enabled` | `boolean` | `false` | Líneas de action bar |
| `actionbar.public.first-join` | `list` | `[{'priority': 0, 'message': '&6Welcome, &f<player>&6!'}]` | Action bar pública para `first-join` |
| `actionbar.public.join` | `list` | `[]` | Action bar pública para `join` |
| `actionbar.public.quit` | `list` | `[]` | Action bar pública para `quit` |
| `actionbar.private.first-join` | `list` | `[]` | Action bar privada para `first-join` |
| `actionbar.private.join` | `list` | `[]` | Action bar privada para `join` |
| `actionbar.private.quit` | `list` | `[]` | Action bar privada para `quit` |
| `sound.enabled` | `boolean` | `false` | Sonidos de entrada y salida |
| `sound.public.first-join` | `list` | `[{'priority': 0, 'sound': 'entity.player.levelup', 'volume': 1.0, 'pitch': 1.0}]` | Sonido público para `first-join` |
| `sound.public.join` | `list` | `[{'priority': 0, 'sound': 'entity.experience_orb.pickup', 'volume': 1.0, 'pitch': 1.0}]` | Sonido público para `join` |
| `sound.public.quit` | `list` | `[{'priority': 0, 'sound': 'entity.item.pickup', 'volume': 1.0, 'pitch': 0.8}]` | Sonido público para `quit` |
| `sound.private.first-join` | `list` | `[]` | Sonido privado para `first-join` |
| `sound.private.join` | `list` | `[]` | Sonido privado para `join` |
| `sound.private.quit` | `list` | `[]` | Sonido privado para `quit` |

## Dónde se guardan los datos

`modules/community/join/config.yml`, `data/community/join/join-stats.yml`

## Límites y verificación

Admite los marcadores `<player>`, `<displayname>`, `<world>`, `<online>` y `<uniquejoins>`.

## Ver también

- Grupo: **Comunidad y chat** ([chat](chat.md), [clans](clans.md), [tab](tab.md), [motd](motd.md))
- [Referencia de configuración](../../reference/nexus.md)
