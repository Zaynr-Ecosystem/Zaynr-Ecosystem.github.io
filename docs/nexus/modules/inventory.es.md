---
title: Inventory (Inventarios)
zp_module: inventory
zp_plugin: nexus
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/inventory/config.yml
zp_where: "/zn config inventory"
---

# Inventory (Inventarios)

## Qué hace

<div class="zp-quick" markdown="1">

Mira, edita, vacía o copia el inventario y el cofre de ender de un jugador, y restaura lo que tenía al morir.

Inspección y edición en vivo de inventarios y cofres de Ender (`/zn inventory see`, `/zn inventory endersee`), acciones de limpiar/clonar/entregar y restauración de copias de inventario al morir.

</div>

## Permisos

`zn.inventory.see`, `zn.inventory.clear`, `zn.inventory.clone`, `zn.inventory.give`, `zn.inventory.rollback`, `zn.inventory.admin` (all operators)

## Comandos

`/zn inventory [menu|see <player>|endersee <player>|clear [player]|enderclear <player>|clone <src> <dst>|enderclone <src> <dst>|give <player> <mat> [amt]|endergive <player> <mat> [amt]|rollback [player]|reload]`

## Menús y diálogos

Diálogo Paper para elegir copias (`/zn inventory`) y vistas estándar de cofre únicamente para inspeccionar inventarios y cofres de Ender (`/zn inventory see`, `/zn inventory endersee`).

## Opciones

Todas las opciones se cambian en el juego con `/zn config inventory` (diálogo de configuración del módulo) o editando `modules/admin/inventory/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `rollback.save-on-death` | `boolean` | `true` | Guarda una copia automática del inventario en memoria al morir |
| `rollback.save-on-disconnect` | `boolean` | `true` | Guarda una copia automática del inventario en memoria al desconectarse |
| `rollback.save-on-join` | `boolean` | `false` | Guarda una copia del inventario al entrar |
| `rollback.save-on-world-change` | `boolean` | `true` | Guarda una copia del inventario al cambiar de mundo |
| `rollback.max-snapshots-per-player` | `integer` | `20` | Máximo de copias en memoria retenidas por jugador |
| `rollback.retention-days` | `integer` | `7` | Días máximos de retención antes de purgar copias en memoria |
| `inspector.allow-modification` | `boolean` | `false` | Permite mover o modificar ítems dentro de `/zn inventory see` y `/zn inventory endersee` |

## Dónde se guardan los datos

`modules/admin/inventory/config.yml` (death snapshots are kept in memory)

## Límites y verificación

Todos los comandos de Inventory son exclusivos de jugadores. Las copias de muerte se almacenan en memoria y no sobreviven a un reinicio.

## Ver también

- Grupo: **Administración y herramientas** ([servercontrol](servercontrol.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Referencia de configuración](../../reference/nexus.md)
