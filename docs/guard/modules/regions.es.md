---
title: Regions (Regiones)
zp_module: regions
zp_plugin: guard
zp_group: "Terreno y protección"
zp_enabled: "true"
zp_file: modules/land/regions/config.yml
zp_where: "/zg config regions"
---

# Regions (Regiones)

## Qué hace

<div class="zp-quick" markdown="1">

Define áreas con sus propias reglas (construir, interactuar, PvP, bloqueo) y prioridades entre áreas superpuestas.

Motor de regiones con cuboides, prioridades y flags (`build`, `interact`, `pvp`, `lock`).

</div>

## Permisos

`zguard.user` (everyone for `here`, `info`, `list`), `zguard.admin.t2` (for `create`, `delete`, `flag`), `zguard.bypass`

## Comandos

`/zg region <here|info [region]|list|create <name> <radius>|delete <name>|flag ...>`

## Menús y diálogos

Diálogo inspector en Paper Dialog, pantalla de ajustes (`/zg settings`) y formularios Floodgate.

## Opciones

Todas las opciones se cambian en el juego con `/zg config regions` (diálogo de configuración del módulo) o editando `modules/land/regions/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `max_per_player` | `integer` | `3` | Máximo de regiones o claims por jugador |
| `min_size` | `integer` | `4` | Tamaño mínimo en X y Z |
| `max_size` | `integer` | `500` | Tamaño máximo en X y Z |
| `default_auto_expand_vertical` | `boolean` | `true` | Expande de bedrock al cielo |
| `entry_titles` | `boolean` | `false` | Títulos al entrar y salir de regiones |
| `visualizer_duration_seconds` | `integer` | `15` | Duración de las partículas de borde |
| `visualizer_particle` | `string` | `FLAME` | Tipo de partícula visualizadora |

## Dónde se guardan los datos

`modules/land/regions/config.yml`, persisted in `guard.db`

## Límites y verificación

Crear regiones requiere un jugador con ubicación; consola puede inspeccionar (`info`, `list`) y borrar regiones. `default_auto_expand_vertical` hace que las regiones nuevas abarquen toda la altura del mundo, `entry_titles` muestra un título al entrar en una, y `visualizer_duration_seconds` y `visualizer_particle` fijan cuánto tiempo y con qué partícula dibuja sus bordes `/zg region show`.

## Ver también

- Grupo: **Terreno y protección** ([claims](claims.md), [stones](stones.md), [graves](graves.md))
- [Referencia de configuración](../../reference/guard.md)
