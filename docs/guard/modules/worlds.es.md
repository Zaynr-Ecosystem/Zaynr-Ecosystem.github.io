---
title: Worlds (Perfiles de Mundo)
zp_module: worlds
zp_plugin: guard
zp_group: "Mundo y seguridad"
zp_enabled: "true"
zp_file: modules/world/worlds/config.yml
zp_where: "/zg config worlds"
---

# Worlds (Perfiles de Mundo)

## Qué hace

<div class="zp-quick" markdown="1">

Define las reglas de cada mundo: dificultad, PvP, conservar inventario, reaparición, borde y límites.

Gestiona reglas y perfiles por mundo (`pvp` en `world_pvp` y `peaceful` en `world_peaceful` por defecto): dificultad, PvP, permiso de bromas, conservar inventario, mundo de reaparición, borde de mundo, límites de claims/bloqueos, reglas de transferencia e identificadores de perfil en Nexus.

</div>

## Permisos

`zguard.admin` / `zguard.admin.owner`

## Comandos

Edited in `modules/world/worlds/config.yml`, reloaded via `/zg reload`, and exposed inside `/zg config`.

## Menús y diálogos

Visor de configuración administrativa (`/zg config`) para parámetros de mundos.

## Opciones

Todas las opciones se cambian en el juego con `/zg config worlds` (diálogo de configuración del módulo) o editando `modules/world/worlds/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `config-version` | `integer` | `2` | Versión del esquema de perfiles de mundo |
| `enabled` | `boolean` | `true` | Interruptor principal del servicio de perfiles de mundo |
| `worlds.pvp.enabled` | `boolean` | `true` | Si el perfil se aplica |
| `worlds.pvp.world` | `string` | `world_pvp` | Mundo al que se aplica el perfil |
| `worlds.pvp.alias` | `string` | `PvP` | Nombre visible, usado por Zelly's Nexus |
| `worlds.pvp.pvp` | `boolean` | `true` | PvP entre jugadores (módulo PvP) |
| `worlds.pvp.claims.enabled` | `boolean` | `true` | Se pueden crear parcelas |
| `worlds.pvp.claims.max-claims` | `integer` | `4` | Parcelas por jugador; `0` sin límite |
| `worlds.pvp.claims.max-size` | `integer` | `64` | Lado máximo de parcela en bloques; `0` sin límite |
| `worlds.pvp.keep-inventory` | `boolean` | `false` | Conservar objetos y experiencia al morir (módulo Tumbas) |
| `worlds.pvp.allow-pranks` | `boolean` | `true` | Bromas permitidas (Guard y Zelly's Nexus) |
| `worlds.pvp.explosions` | `boolean` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos |
| `worlds.pvp.mob-spawning` | `boolean` | `true` | `false`: sin aparición natural de criaturas |
| `worlds.pvp.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo |
| `worlds.pvp.game-mode` | `string` | `""` | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada |
| `worlds.pvp.respawn-world` | `string` | `""` | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) |
| `worlds.pvp.spawn.x` | `string` | `""` | X del punto de reaparición; requiere X, Y y Z |
| `worlds.pvp.spawn.y` | `string` | `""` | Y del punto de reaparición |
| `worlds.pvp.spawn.z` | `string` | `""` | Z del punto de reaparición |
| `worlds.pvp.spawn.yaw` | `integer` | `0` | Dirección de la mirada, en grados |
| `worlds.pvp.spawn.pitch` | `integer` | `0` | Inclinación de la mirada, en grados |
| `worlds.pvp.border.size` | `string` | `""` | Lado del borde del mundo en bloques; vacío no cambia el borde |
| `worlds.pvp.border.center-x` | `integer` | `0` | Centro X del borde |
| `worlds.pvp.border.center-z` | `integer` | `0` | Centro Z del borde |
| `worlds.pvp.blockprot-reloaded.enabled` | `boolean` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `integer` | `0` | Bloqueos por jugador en este mundo; `0` sin límite |
| `worlds.peaceful.enabled` | `boolean` | `true` | Si el perfil se aplica |
| `worlds.peaceful.world` | `string` | `world_peaceful` | Mundo al que se aplica el perfil |
| `worlds.peaceful.alias` | `string` | `Peaceful` | Nombre visible, usado por Zelly's Nexus |
| `worlds.peaceful.pvp` | `boolean` | `false` | PvP entre jugadores (módulo PvP) |
| `worlds.peaceful.claims.enabled` | `boolean` | `true` | Se pueden crear parcelas |
| `worlds.peaceful.claims.max-claims` | `integer` | `8` | Parcelas por jugador; `0` sin límite |
| `worlds.peaceful.claims.max-size` | `integer` | `64` | Lado máximo de parcela en bloques; `0` sin límite |
| `worlds.peaceful.keep-inventory` | `boolean` | `true` | Conservar objetos y experiencia al morir (módulo Tumbas) |
| `worlds.peaceful.allow-pranks` | `boolean` | `false` | Bromas permitidas (Guard y Zelly's Nexus) |
| `worlds.peaceful.explosions` | `boolean` | `true` | `false`: las explosiones no destruyen bloques, cuadros ni marcos |
| `worlds.peaceful.mob-spawning` | `boolean` | `true` | `false`: sin aparición natural de criaturas |
| `worlds.peaceful.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; vacío no cambia el mundo |
| `worlds.peaceful.game-mode` | `string` | `""` | Modo al entrar, salvo con `zguard.bypass`; vacío no cambia nada |
| `worlds.peaceful.respawn-world` | `string` | `""` | Mundo donde reaparece quien muere aquí (cama y nexo tienen prioridad) |
| `worlds.peaceful.spawn.x` | `string` | `""` | X del punto de reaparición; requiere X, Y y Z |
| `worlds.peaceful.spawn.y` | `string` | `""` | Y del punto de reaparición |
| `worlds.peaceful.spawn.z` | `string` | `""` | Z del punto de reaparición |
| `worlds.peaceful.spawn.yaw` | `integer` | `0` | Dirección de la mirada, en grados |
| `worlds.peaceful.spawn.pitch` | `integer` | `0` | Inclinación de la mirada, en grados |
| `worlds.peaceful.border.size` | `string` | `""` | Lado del borde del mundo en bloques; vacío no cambia el borde |
| `worlds.peaceful.border.center-x` | `integer` | `0` | Centro X del borde |
| `worlds.peaceful.border.center-z` | `integer` | `0` | Centro Z del borde |
| `worlds.peaceful.blockprot-reloaded.enabled` | `boolean` | `true` | Se pueden bloquear bloques (BlockProt Reloaded) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `integer` | `0` | Bloqueos por jugador en este mundo; `0` sin límite |

## Dónde se guardan los datos

`modules/world/worlds/config.yml`

## Límites y verificación

`WorldProfileService` expone reglas de mundo y enlaces con Nexus; la consulta opcional de alias a Multiverse-Core en Nexus usa reflexión con pruebas simuladas y está **sin verificar frente a un jar real de Multiverse-Core**.

## Ver también

- Grupo: **Mundo y seguridad** ([antixray](antixray.md), [blacklist](blacklist.md))
- [Referencia de configuración](../../reference/guard.md)
