---
title: Combat (Combate)
zp_module: combat
zp_plugin: guard
zp_group: "Combate y PvP"
zp_enabled: "true"
zp_file: modules/combat-pvp/combat/config.yml
zp_where: "/zg config combat"
---

# Combat (Combate)

## Qué hace

<div class="zp-quick" markdown="1">

Evita que los jugadores escapen de una pelea: márcalos en PvP, muestra un temporizador y castiga desconectarse en combate.

Etiqueta jugadores en combate PvP (`tag_duration_seconds: 15`), muestra contador en barra de acción, deshabilita élitros en combate y sanciona desconexiones en combate (`KILL` o `NONE`).

</div>

## Permisos

`zguard.user` (everyone)

## Comandos

Exposed alongside personal PvP toggles in `/zg pvp` and `/zg config`.

## Menús y diálogos

Diálogo Paper de combate (`/zg pvp`) y formularios Floodgate.

<figure class="zp-shot" markdown="1">

![Diálogo de combate y PvP](../../assets/images/shots/es/g-combat.png)

<figcaption>Diálogo de combate y PvP</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zg config combat` (diálogo de configuración del módulo) o editando `modules/combat-pvp/combat/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `tag_duration_seconds` | `integer` | `15` | Duración de la marca de combate tras daño |
| `disable_elytra` | `boolean` | `true` | Bloquea el vuelo con élitros en combate |
| `punish_disconnect` | `boolean` | `true` | Castiga desconexiones durante el combate |
| `punish_action` | `string` | `WARN` | Acción al desconectarse: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` o `NONE` ([detalles](combat.md)) |
| `punish_commands` | `list` | `[]` | Comandos de consola para `COMMANDS`; `<player>` se sustituye por el nombre del jugador |
| `actionbar_timer` | `boolean` | `true` | Muestra temporizador en la action bar |
| `blocked_commands` | `list` | `[spawn, home, homes, warp, tpa, tpaccept, tpahere, tp, back, rtp, wild, ec, enderchest]` | Comandos que no se pueden usar durante el combate |

## Dónde se guardan los datos

`modules/combat-pvp/combat/config.yml` (active combat tags are held in memory)

## Límites y verificación

Las etiquetas de combate expiran por tiempo o al reiniciar el servidor.

## Ver también

- Grupo: **Combate y PvP** ([pvp](pvp.md))
- [Referencia de configuración](../../reference/guard.md)
