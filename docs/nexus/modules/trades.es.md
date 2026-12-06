---
title: Intercambios
zp_module: trades
zp_plugin: nexus
zp_group: "Viajes y economía"
zp_enabled: "true"
zp_file: modules/travel/trades/config.yml
zp_where: "/zn config trades"
---

# Intercambios

Intercambio de objetos y dinero entre jugadores sobre la economía de Nexus. Ambos ven las dos ofertas, se marcan como listos y confirman; el cambio se hace entero o no se hace.

## Resumen

- **Plugin:** `ZellysNexus`
- **Archivo de configuración:** `modules/travel/trades/config.yml`
- **Estado `enabled` por defecto:** `false` (actívalo en el archivo o con `/zn config`)
- **Comandos:** `/zn trade [<jugador>|accept|deny|cancel|toggle|menu|add [cantidad]|remove [all]|money <cantidad>|ready [off]|confirm|log]`
- **Permisos:** `zn.trade` (todos), `zn.trade.admin` (operadores; abre el registro)
- **Interfaces (menús / diálogos / formularios Bedrock):** el botón Intercambio del menú principal, o `/zn trade`
- **Almacenamiento:** `logs/trades.log`, una línea por intercambio completado. Si un jugador rechaza solicitudes se guarda en sus propios datos.
- **Dinero:** necesita el [módulo de economía](economy.md) activo y `allow_money: true`. Sin ellos la pantalla no tiene botón de dinero.

## Ejemplo

1. Alice ejecuta `/zn trade Bob` (o Menú principal > Intercambio > Nuevo intercambio).
2. Bob recibe un diálogo y una línea en el chat con **Aceptar** y **Rechazar**.
3. Ambos añaden pilas con **Añadir objetos** y, si quieren, **Poner dinero**.
4. Ambos pulsan **Listo**. A los 3 segundos se activa **Confirmar**.
5. Ambos pulsan **Confirmar**. Los objetos y el dinero cambian de manos.

## Funcionamiento

- Los objetos ofrecidos siguen en el inventario de su dueño hasta el cambio, así que cancelar, desconectarse o una caída del servidor no pueden perderlos.
- Cualquier cambio en una oferta borra las marcas **Listo** de ambos. Un botón de una pantalla desactualizada se rechaza, así que nadie puede cambiar la oferta justo antes de que pulses Listo o Confirmar.
- El cambio se rechaza, y no se mueve nada, cuando una pila ofrecida ya no está en su casilla (se retira de la oferta: añádela otra vez), cuando quien recibe no tiene espacio (nunca se tira nada al suelo) o cuando falta el dinero o se superaría el saldo máximo de quien lo recibe.
- Solo se mueve la diferencia entre las dos ofertas de dinero, pero cada jugador debe tener la cantidad completa que ofrece.
- Los objetos salen de la barra rápida y del inventario principal, no de la armadura ni de la mano secundaria.
- El intercambio se cancela cuando un jugador se desconecta, recibe daño, se teletransporta, cambia de mundo, se aleja más de `max_distance` o pasan `timeout_seconds`.
- Tras un intercambio completado se guardan al momento los dos inventarios y los saldos.
- Los materiales prohibidos se comprueban en la pila ofrecida, no en lo que contenga una caja de shulker o un saco.
- Cerrar la pantalla no cancela el intercambio: `/zn trade menu` la vuelve a abrir.

## Comandos

| Comando | Equivale al botón | Qué hace |
|---|---|---|
| `/zn trade <jugador>` | Nuevo intercambio | Envía una solicitud a un jugador cercano |
| `/zn trade accept`, `deny` | Aceptar solicitud, Rechazar solicitud | Responde a la solicitud pendiente |
| `/zn trade toggle` | Solicitudes: sí/no | Acepta o rechaza solicitudes |
| `/zn trade` o `menu` | Intercambio | Abre la pantalla de intercambio, o su menú |
| `/zn trade add [cantidad]` | Añadir objetos | Ofrece la pila en la mano, o parte de ella |
| `/zn trade remove [all]` | Añadir objetos (clic otra vez), Vaciar mi oferta | Retira la pila en la mano, o toda la oferta |
| `/zn trade money <cantidad>` | Poner dinero | Indica el dinero que ofreces (`0` para nada) |
| `/zn trade ready [off]` | Listo, No estoy listo | Pone o quita tu marca |
| `/zn trade confirm` | Confirmar | Confirma; el cambio se hace cuando confirman ambos |
| `/zn trade cancel` | Cancelar | Termina el intercambio |
| `/zn trade log` | Registro | Últimos intercambios completados (`zn.trade.admin`; también desde la consola) |

## Claves de configuración (`modules/travel/trades/config.yml`)

Todas se editan en el juego: `/zn config` > Intercambios, o el botón **Ajustes del módulo** del menú de intercambio.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Interruptor del módulo |
| `max_distance` | `decimal` | `10.0` | Distancia máxima entre los jugadores, en bloques; `0` = sin límite (sigue haciendo falta el mismo mundo) |
| `timeout_seconds` | `integer` | `120` | Cuánto dura abierta una solicitud y cuánto puede durar un intercambio (mínimo 10) |
| `confirm_delay_seconds` | `integer` | `3` | Espera entre que ambos estén listos y se active Confirmar |
| `request_cooldown_seconds` | `integer` | `10` | Espera antes de que el mismo jugador envíe otra solicitud |
| `allow_money` | `boolean` | `true` | Permitir dinero en los intercambios (necesita el módulo de economía) |
| `blocked_items` | `list` | `BEDROCK`, `BARRIER`, bloques de comandos, `STRUCTURE_BLOCK`, `STRUCTURE_VOID`, `JIGSAW`, `DEBUG_STICK` | Materiales que nunca se pueden ofrecer |
| `worlds` | `list` | `*` | Mundos donde se puede comerciar; `*` = todos |
| `log_view_lines` | `integer` | `20` | Líneas más recientes que muestra el registro (1 a 200) |
