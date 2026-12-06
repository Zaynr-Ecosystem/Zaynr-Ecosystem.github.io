---
title: Warps (Puntos de Viaje)
zp_module: warps
zp_plugin: nexus
zp_group: "Viajes y economía"
zp_enabled: "true"
zp_file: modules/travel/warps/config.yml
zp_where: "/zn config warps"
---

# Warps (Puntos de Viaje)

## Qué hace

<div class="zp-quick" markdown="1">

Crea destinos de todo el servidor a los que los jugadores pueden teletransportarse, con permiso opcional.

Destinos globales del servidor con tiempo de espera (cancelación por movimiento o daño), inspección/renombrado y permisos granulares opcionales por warp.

</div>

## Permisos

`zn.warps.use` (everyone, or `zn.warps.<warp>` when `per-warp-permission: true`), `zn.warps.admin` (operators)

## Comandos

`/zn warps [menu|list|set <name>|del <name>|tp <name>|info <name>|rename <old> <new>]`

## Menús y diálogos

Navegador de warps en Paper Dialog (`/zn warps`), formulario Floodgate y pestaña Viajes del menú `K` del mod de cliente.

<figure class="zp-shot" markdown="1">

![Lista de warps del servidor](../../assets/images/shots/es/warps-list.png)

<figcaption>Lista de warps del servidor</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config warps` (diálogo de configuración del módulo) o editando `modules/travel/warps/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `warmup-seconds` | `integer` | `3` | Tiempo de espera previo al teletransporte |
| `cancel-on-move` | `boolean` | `true` | Cancela el teletransporte si el jugador se mueve |
| `cancel-on-damage` | `boolean` | `true` | Cancela el teletransporte si el jugador recibe daño |
| `per-warp-permission` | `boolean` | `false` | Exige `zn.warps.<warp>` en lugar de `zn.warps.use` global |
| `holograms.enabled` | `boolean` | `false` | Muestra hologramas en warps y spawns |
| `holograms.warps` | `boolean` | `true` | Holograma sobre cada warp |
| `holograms.spawn` | `boolean` | `true` | Holograma sobre el spawn de cada mundo |
| `holograms.height` | `number` | `2.2` | Altura del holograma en bloques sobre el punto |

## Dónde se guardan los datos

`modules/travel/warps/config.yml`, `data/travel/warps/warps.yml`

## Límites y verificación

Crear un warp (`set`) requiere un jugador con ubicación en el mundo.

## Ver también

- Grupo: **Viajes y economía** ([homes](homes.md), [toolkit](toolkit.md), [economy](economy.md), [trades](trades.md))
- [Referencia de configuración](../../reference/nexus.md)
