---
title: AntiXray
zp_module: antixray
zp_plugin: guard
zp_group: "Mundo y seguridad"
zp_enabled: "true"
zp_file: modules/world/antixray/config.yml
zp_where: "/zg config antixray"
---

# AntiXray

## Qué hace

<div class="zp-quick" markdown="1">

Detecta jugadores que minan minerales con una rapidez sospechosa y avisa a tu staff.

Monitor de minería (`enabled: false` por defecto). Cuenta vetas de mineral frente a piedra picada por jugadores en supervivencia dentro de una ventana de tiempo, guarda una puntuación de sospecha por jugador y avisa al staff conectado y a la consola al superar el umbral.

</div>

## Permisos

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Comandos

`/zg antixray [reports|check <player>|reset <player>|menu]`

## Menús y diálogos

Diálogo Paper de reportes anti-xray y formulario Floodgate.

## Opciones

Todas las opciones se cambian en el juego con `/zg config antixray` (diálogo de configuración del módulo) o editando `modules/world/antixray/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `alert_staff` | `boolean` | `true` | Alerta al personal ante patrones mineros sospechosos |
| `suspicion_threshold` | `integer` | `10` | Umbral de ratio de extracción sospechosa |
| `min_veins` | `integer` | `3` | Vetas distintas necesarias en la ventana antes de avisar |
| `window_minutes` | `integer` | `30` | Minutos de la ventana en la que se compara minería y piedra picada |
| `tracked_ores` | `list` | `[DIAMOND_ORE, DEEPSLATE_DIAMOND_ORE, EMERALD_ORE, DEEPSLATE_EMERALD_ORE, ANCIENT_DEBRIS]` | Minerales que vigila el anti rayos X |

## Dónde se guardan los datos

`modules/world/antixray/config.yml`

## Límites y verificación

Inicia desactivado (`enabled: false`); mientras está apagado el comando y el diálogo avisan de que el módulo no está disponible. No se cuentan los jugadores con el permiso de bypass ni los que no están en supervivencia. `alert_staff` activa o desactiva los avisos, `suspicion_threshold`, `min_veins` y `window_minutes` fijan cuándo se envía uno, y `tracked_ores` lista los minerales que cuentan como vetas. Solo informa de sospechas; nunca castiga ni oculta minerales.

## Ver también

- Grupo: **Mundo y seguridad** ([worlds](worlds.md), [blacklist](blacklist.md))
- [Referencia de configuración](../../reference/guard.md)
