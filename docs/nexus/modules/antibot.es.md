---
title: AntiBot
zp_module: antibot
zp_plugin: nexus
zp_group: "Cuentas y seguridad"
zp_enabled: "true"
zp_file: modules/accounts/antibot/config.yml
zp_where: "/zn config antibot"
---

# AntiBot

## Qué hace

<div class="zp-quick" markdown="1">

Frena las avalanchas de conexiones: vigila los ingresos por IP, activa el modo pánico y mantén una lista de direcciones bloqueadas.

Controla la tasa de conexiones por dirección IP en una ventana de tiempo, ofrece modo pánico para bloquear ingresos nuevos y gestiona una lista de bloqueo de direcciones.

</div>

## Permisos

`zn.antibot.admin` (operators; legacy `zn.antibot` also grants it)

## Comandos

`/zn antibot [menu|status|panic <on|off>|list|add <ip>|block <ip>|remove <ip>|unblock <ip>]`

## Menús y diálogos

Gestor interactivo en Paper Dialog (`/zn antibot menu`) y formulario Floodgate en Bedrock.

## Opciones

Todas las opciones se cambian en el juego con `/zn config antibot` (diálogo de configuración del módulo) o editando `modules/accounts/antibot/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `window-seconds` | `integer` | `10` | Ventana del límite por dirección |
| `max-joins-per-window` | `integer` | `8` | Conexiones permitidas por ventana |
| `attack-mode.auto-enable` | `boolean` | `true` | Activa automáticamente el modo ataque ante picos globales de conexiones |
| `attack-mode.threshold` | `integer` | `8` | Umbral de ingresos en la ventana que dispara automáticamente el modo ataque |
| `attack-mode.duration-seconds` | `integer` | `60` | Segundos que permanece activo el modo ataque automático al dispararse |
| `checks.require-ping` | `boolean` | `false` | Exige un ping previo reciente desde la IP antes de aceptar el ingreso |
| `checks.alert-staff` | `boolean` | `true` | Avisa al personal conectado (`zn.antibot.admin`) cuando se activa el modo ataque |

## Dónde se guardan los datos

`modules/accounts/antibot/config.yml`, `data/accounts/antibot/antibot.yml`

## Límites y verificación

No está disponible antes de iniciar sesión (`LoginGate`). `attack-mode.auto-enable`, `attack-mode.threshold`, `attack-mode.duration-seconds`, `checks.require-ping` y `checks.alert-staff` (`zn.antibot.admin`) se aplican en tiempo de ejecución; la mitigación ante avalanchas se apoya en pruebas unitarias y de módulo.

## Ver también

- Grupo: **Cuentas y seguridad** ([auth](auth.md), [ban](ban.md), [jail](jail.md))
- [Referencia de configuración](../../reference/nexus.md)
