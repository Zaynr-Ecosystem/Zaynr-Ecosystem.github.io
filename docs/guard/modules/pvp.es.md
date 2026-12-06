---
title: PvP
zp_module: pvp
zp_plugin: guard
zp_group: "Combate y PvP"
zp_enabled: "true"
zp_file: modules/combat-pvp/pvp/config.yml
zp_where: "/zg config pvp"
---

# PvP

## Qué hace

<div class="zp-quick" markdown="1">

Permite que cada jugador active o desactive su propia protección PvP, con enfriamiento entre cambios.

Interruptor personal de PvP (`default_enabled`, enfriamiento `toggle_cooldown_seconds: 30`) coordinado con los perfiles de mundo y el flag `pvp` regional.

</div>

## Permisos

`zguard.user` (everyone)

## Comandos

`/zg pvp [toggle|on|off|status|menu]`

## Menús y diálogos

Diálogo Paper de PvP (`/zg pvp`), formulario Floodgate y pestaña Protección del mod de cliente.

<figure class="zp-shot" markdown="1">

![Diálogo de combate y PvP](../../assets/images/shots/es/g-combat.png)

<figcaption>Diálogo de combate y PvP</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zg config pvp` (diálogo de configuración del módulo) o editando `modules/combat-pvp/pvp/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `default_enabled` | `boolean` | `true` | Estado de PvP por defecto para jugadores nuevos |
| `toggle_cooldown_seconds` | `integer` | `30` | Enfriamiento entre cambios con `/zg pvp` |
| `newbie_protection_minutes` | `integer` | `0` | Minutos desde la primera entrada sin PvP en ningún sentido; 0 lo desactiva |

## Dónde se guardan los datos

`modules/combat-pvp/pvp/config.yml`, `guard.db`

## Límites y verificación

Comando exclusivo para jugadores; si el perfil del mundo tiene `pvp: false` (`world_peaceful`), no hay combate aunque el jugador tenga PvP personal activo.

## Ver también

- Grupo: **Combate y PvP** ([combat](combat.md))
- [Referencia de configuración](../../reference/guard.md)
