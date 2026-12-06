---
title: Homes (Hogares)
zp_module: homes
zp_plugin: nexus
zp_group: "Viajes y economía"
zp_enabled: "true"
zp_file: modules/travel/homes/config.yml
zp_where: "/zn config homes"
---

# Homes (Hogares)

## Qué hace

<div class="zp-quick" markdown="1">

Da a cada jugador hogares con nombre a los que teletransportarse, con límite, espera y enfriamiento que tú defines.

Hogares personales con nombre, límite configurable, espera previa con cancelación por movimiento o daño, enfriamiento, renombrado/hogares públicos e inspección administrativa.

</div>

## Permisos

`zn.homes.use` (everyone), `zn.homes.admin` (operators, for `player <target>`)

## Comandos

`/zn homes [menu|list|set [name]|del [name]|tp [name]|rename <old> <new>|public <name> <true|false>|player <target>]`

## Menús y diálogos

Navegador de hogares en Paper Dialog (`/zn homes`), formulario Floodgate y pestaña Viajes del menú `K` del mod de cliente.

<figure class="zp-shot" markdown="1">

![Lista de hogares del jugador](../../assets/images/shots/es/homes-list.png)

<figcaption>Lista de hogares del jugador</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Diálogo para editar un hogar](../../assets/images/shots/es/homes-edit.png)

<figcaption>Diálogo para editar un hogar</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config homes` (diálogo de configuración del módulo) o editando `modules/travel/homes/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `default-max-homes` | `integer` | `3` | Límite base de hogares personales sin permisos extra |
| `warmup-seconds` | `integer` | `3` | Tiempo de espera previo al teletransporte |
| `cooldown-seconds` | `integer` | `5` | Tiempo de recarga entre teletransportes a hogares |
| `cancel-on-move` | `boolean` | `true` | Cancela el teletransporte si el jugador se mueve |
| `cancel-on-damage` | `boolean` | `true` | Cancela el teletransporte si el jugador recibe daño |

## Dónde se guardan los datos

`modules/travel/homes/config.yml`, `data/travel/homes/homes.yml`

## Límites y verificación

Los comandos personales de hogar son exclusivos de jugadores.

## Ver también

- Grupo: **Viajes y economía** ([warps](warps.md), [toolkit](toolkit.md), [economy](economy.md), [trades](trades.md))
- [Referencia de configuración](../../reference/nexus.md)
