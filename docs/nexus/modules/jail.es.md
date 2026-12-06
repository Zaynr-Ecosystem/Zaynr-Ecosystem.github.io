---
title: Jail (Cárcel)
zp_module: jail
zp_plugin: nexus
zp_group: "Cuentas y seguridad"
zp_enabled: "true"
zp_file: modules/accounts/jail/config.yml
zp_where: "/zn config jail"
---

# Jail (Cárcel)

## Qué hace

<div class="zp-quick" markdown="1">

Envía jugadores a una celda con nombre durante un tiempo y libéralos de vuelta donde estaban.

Celdas con nombre, condenas temporales (`15m`, `1h`, `1d`), bloqueo de comandos y chat mientras el jugador está preso, y devolución a su ubicación previa al cumplir la pena.

</div>

## Permisos

`zn.admin.t1` / `zn.jail.admin` (operators)

## Comandos

`/zn jail [menu|list|set <name>|del <name>|player <player> <jail> [duration] [reason]|unjail <player>|jailed]`

## Menús y diálogos

Gestor de cárcel en Paper Dialog (`/zn jail`) y formularios Floodgate.

<figure class="zp-shot" markdown="1">

![Menú de cárcel con la lista de cárceles](../../assets/images/shots/es/jail-menu.png)

<figcaption>Menú de cárcel con la lista de cárceles</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config jail` (diálogo de configuración del módulo) o editando `modules/accounts/jail/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `default-duration` | `string` | `15m` | Duración de condena por defecto si no se especifica |
| `blocked-commands` | `list` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Comandos bloqueados durante el encarcelamiento |
| `block-chat` | `boolean` | `true` | Impide hablar y enviar mensajes mientras se esté encarcelado |
| `release-to-previous-location` | `boolean` | `true` | Devuelve a la ubicación previa al encarcelamiento al ser liberado |

## Dónde se guardan los datos

`modules/accounts/jail/config.yml`, `data/accounts/jail/jails.yml`, `data/accounts/jail/jailed-players.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`). Actívalo en `modules/accounts/jail/config.yml` y reinicia para habilitarlo.

## Ver también

- Grupo: **Cuentas y seguridad** ([auth](auth.md), [antibot](antibot.md), [ban](ban.md))
- [Referencia de configuración](../../reference/nexus.md)
