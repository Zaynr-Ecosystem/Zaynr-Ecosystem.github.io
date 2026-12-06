---
title: Toolkit (Herramientas)
zp_module: toolkit
zp_plugin: nexus
zp_group: "Viajes y economía"
zp_enabled: "true"
zp_file: modules/travel/toolkit/config.yml
zp_where: "/zn config toolkit"
---

# Toolkit (Herramientas)

## Qué hace

<div class="zp-quick" markdown="1">

Usa los comandos diarios del servidor para teletransporte, curación, vuelo, hora, clima, kits y moderación.

Conjunto principal de comandos de supervivencia y moderación en 6 dominios bajo `/zn`: teletransporte (`spawn`, `tpa`, `rtp`, `back`), jugador (`heal`, `fly`, `speed`, `prank`, `mail`, `nick`), servidor (`time`, `weather`, `broadcast`), moderación (`kick`, `mute`, `vanish`, `sudo`, `whois`), kits (`kit`, `createkit`) e ítems.

</div>

## Permisos

`zn.<domain>.<action>` (`teleport`, `player`, `server`, `moderation`, `kit`, `items`), `zn.toolkit.<action>`, `zn.toolkit.mod`, `zn.toolkit.admin`, `zn.admin`

## Comandos

`/zn toolkit <action>` and direct `/zn <action>` shortcuts for registered convenience actions (e.g. `/zn spawn`, `/zn prank`). Full list in [Commands](../commands.md).

## Menús y diálogos

Navegador de herramientas en Paper Dialog (`/zn toolkit`), diálogo de bromas (`/zn prank`) y formularios Floodgate.

## Opciones

Todas las opciones se cambian en el juego con `/zn config toolkit` (diálogo de configuración del módulo) o editando `modules/travel/toolkit/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `near-radius` | `integer` | `100` | Radio de la lista de jugadores cercanos |
| `burn-ticks` | `integer` | `100` | Duración del efecto de quemadura |
| `tpa-timeout-seconds` | `integer` | `120` | Tiempo máximo de una solicitud de teletransporte |
| `teleport.warmup-seconds` | `integer` | `3` | Segundos de espera antes de teletransportes a spawn, `/zn back` y `/zn rtp` (`zn.toolkit.bypass.warmup` lo omite) |
| `teleport.cancel-on-move` | `boolean` | `true` | Cancela la espera de teletransporte del toolkit si el jugador se mueve de bloque |
| `teleport.cancel-on-damage` | `boolean` | `true` | Cancela la espera de teletransporte del toolkit si el jugador recibe daño |
| `teleport.safe-landing` | `boolean` | `true` | Activado: antes de teletransportar a una casa, warp, /back o spawn se comprueba el lugar y se mueve al sitio seguro más cercano, o se rechaza el teletransporte. Desactivado: el jugador aparece exactamente donde se guardó |
| `teleport.safe-landing-radius` | `integer` | `3` | A cuántos bloques alrededor del lugar guardado se busca un sitio seguro. 0 comprueba solo el lugar exacto; el máximo es 8 |
| `spawn.on-first-join` | `boolean` | `false` | Teletransporta al jugador al spawn guardado en su primer ingreso |
| `spawn.on-death` | `boolean` | `false` | Establece el punto de reaparición en el spawn guardado al morir |
| `back.save-on-death` | `boolean` | `true` | Guarda la ubicación de muerte como destino para `/zn back` |
| `back.cooldown-seconds` | `integer` | `10` | Enfriamiento en segundos entre usos de `/zn back` (`zn.toolkit.bypass.cooldown` lo omite) |
| `back.open-to-all` | `boolean` | `true` | `true`: todos los jugadores pueden usar `/zn back`; `false`: solo operadores (permiso `zn.teleport.back`). El cambio se aplica al recargar |
| `rtp.rtp-min` | `integer` | `-1000` | Coordenada mínima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` |
| `rtp.rtp-max` | `integer` | `1000` | Coordenada máxima en bloques para `/zn rtp`; se actualiza y guarda con `/zn settpr` |
| `rtp.cooldown-seconds` | `integer` | `60` | Enfriamiento en segundos entre usos de `/zn rtp` (`zn.toolkit.bypass.cooldown` lo omite) |
| `afk.auto-minutes` | `integer` | `5` | Minutos sin actividad para marcar a un jugador como ausente; 0 lo desactiva |
| `afk.broadcast` | `boolean` | `false` | Anuncia a todos cuando alguien se ausenta o vuelve |
| `nick.max-length` | `integer` | `16` | Caracteres máximos de un apodo |
| `mail.notify-on-join` | `boolean` | `true` | Avisa al entrar si hay correo sin leer |

## Dónde se guardan los datos

`modules/travel/toolkit/config.yml`, `data/travel/toolkit/{spawn,mail,lastseen,nicknames}.yml` (plus shared YAML helpers)

## Límites y verificación

Todas las acciones se invocan vía `/zn toolkit <acción>` (y las rutas directas compatibles `/zn <acción>`). Las acciones de baneo y suspensión requieren el módulo `ban` activado; los nombres retirados como `/zn toolkit tpoffline` responden con un aviso que indica el comando que los sustituye (`/zn toolkit tp`), mientras que `/zn toolkit rtoggle` fija el objetivo de `/zn toolkit reply`.

## Ver también

- Grupo: **Viajes y economía** ([homes](homes.md), [warps](warps.md), [economy](economy.md), [trades](trades.md))
- [Referencia de configuración](../../reference/nexus.md)
