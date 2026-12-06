---
title: Kits (Paquetes de objetos)
zp_module: kits
zp_plugin: nexus
zp_group: "Objetos y kits"
zp_enabled: "true"
zp_file: modules/items/kits/config.yml
zp_where: "/zn config kits"
---

# Kits (Paquetes de objetos)

## Qué hace

<div class="zp-quick" markdown="1">

Construye kits de objetos en un diálogo y deja que los jugadores los reclamen, con espera, precio y reglas de primera entrada.

Paquetes de objetos listos para reclamar: los administradores los construyen en un diálogo de seis páginas (armadura con adorno y tinte, objetos, encantamientos y reglas como espera, precio, una sola vez y primera entrada) y los jugadores los ven y reclaman.

</div>

## Permisos

`zn.kit.<name>` claims a kit; `zn.kit.admin` (operators) creates, edits and gives kits

## Comandos

`/zn kit [name] [player]`, `/zn kits`, `/zn showkit <name>`, `/zn createkit [name] [cooldown] [preset]`, `/zn editkit <name> [cooldown|price|onetime|firstjoin <value>]`, `/zn delkit <name>`, `/zn kitreset <name> [player]`

## Menús y diálogos

Pantalla de kits y constructor de kits en Paper Dialog (`/zn kits`, `/zn createkit`), formularios Bedrock y el renderizador de Zaynr Client, en el mismo orden.

<figure class="zp-shot" markdown="1">

![Constructor de kits, paso 1 de 6, donde un admin pone nombre a un kit nuevo](../../assets/images/shots/es/kits-builder.png)

<figcaption>Constructor de kits, paso 1 de 6, donde un admin pone nombre a un kit nuevo</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config kits` (diálogo de configuración del módulo) o editando `modules/items/kits/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `enchantments.allow-over-max-level` | `boolean` | `false` | `true` deja que un encantamiento de kit pase el nivel máximo de vanilla (hasta 255); `false` mantiene el máximo de vanilla |
| `enchantments.allow-any-item` | `boolean` | `false` | `true` deja poner un encantamiento en cualquier objeto (por ejemplo Filo en un pico); `false` solo en los objetos donde es válido |
| `first-join-give` | `boolean` | `true` | `true` entrega los kits marcados como "primera entrada" a un jugador la primera vez que entra; `false` hace que esos kits solo se reclamen a mano |

## Dónde se guardan los datos

`modules/items/kits/config.yml`, `data/items/kits/kits.yml`

## Límites y verificación

Los kits se reclaman en el juego; el precio se cobra de la economía de Nexus, así que un kit de pago necesita el módulo `economy` activo. Los encantamientos se quedan en el máximo vanilla y solo van en objetos válidos salvo que actives las dos opciones de encantamientos.

## Ver también

- Grupo: **Objetos y kits** ([itemedit](itemedit.md))
- [Referencia de configuración](../../reference/nexus.md)
