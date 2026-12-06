---
title: Blacklist (Lista Negra)
zp_module: blacklist
zp_plugin: guard
zp_group: "Mundo y seguridad"
zp_enabled: "true"
zp_file: modules/world/blacklist/config.yml
zp_where: "/zg config blacklist"
---

# Blacklist (Lista Negra)

## Qué hace

<div class="zp-quick" markdown="1">

Prohíbe bloques y objetos concretos para que los jugadores sin el permiso de excepción no puedan colocarlos ni usarlos.

Bloques y objetos restringidos (`enabled: false` por defecto). Los jugadores sin el permiso de bypass no pueden colocar un bloque, ni usar con clic derecho un objeto, cuyo material esté en `denied_blocks`; se puede avisar al staff.

</div>

## Permisos

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Comandos

`/zg blacklist [list|add <material>|remove <material>|menu]`

## Menús y diálogos

Diálogo Paper de lista negra (`/zg blacklist`).

## Opciones

Todas las opciones se cambian en el juego con `/zg config blacklist` (diálogo de configuración del módulo) o editando `modules/world/blacklist/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `notify_admins` | `boolean` | `true` | Notifica a administradores ante bloqueos |
| `denied_blocks` | `list` | `[]` | Lista de materiales restringidos |

## Dónde se guardan los datos

`modules/world/blacklist/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`) con la lista `denied_blocks: []` vacía; mientras está apagado el comando y el diálogo avisan de que el módulo no está disponible. Una colocación o uso denegado se cancela y se indica al jugador qué material está bloqueado; `notify_admins` avisa además al staff conectado con el jugador, el material y la ubicación.

## Ver también

- Grupo: **Mundo y seguridad** ([worlds](worlds.md), [antixray](antixray.md))
- [Referencia de configuración](../../reference/guard.md)
