---
title: Ban (Sanciones)
zp_module: ban
zp_plugin: nexus
zp_group: "Cuentas y seguridad"
zp_enabled: "true"
zp_file: modules/accounts/ban/config.yml
zp_where: "/zn config ban"
---

# Ban (Sanciones)

## Qué hace

<div class="zp-quick" markdown="1">

Banea, banea temporalmente, suspende o expulsa jugadores e IP, con una pantalla clara para el sancionado y un registro de auditoría.

Gestiona baneos permanentes/temporales, baneos de IP, suspensiones temporales, pantallas de desconexión personalizadas y auditoría de sanciones mediante `/zn ban` o comandos de moderación del toolkit.

</div>

## Permisos

`zn.moderation.<action>` (`ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`, `kick`, `kickall`), `zn.toolkit.admin`, `zn.admin` (operators)

## Comandos

`/zn ban` (routes to `/zn toolkit`: `ban`, `tempban`, `unban`, `banip`, `tempbanip`, `unbanip`, `suspend`, `unsuspend`, `kick`, `kickall`)

## Menús y diálogos

Diálogo Paper para suspensiones (`/zn suspend <jugador>` sin motivo) y pantallas formateadas con MiniMessage al expulsar o rechazar ingreso.

<figure class="zp-shot" markdown="1">

![Menú de sanción para banear a un jugador con motivo y duración](../../assets/images/shots/es/ban-screen.png)

<figcaption>Menú de sanción para banear a un jugador con motivo y duración</figcaption>

</figure>

## Opciones

Todas las opciones se cambian en el juego con `/zn config ban` (diálogo de configuración del módulo) o editando `modules/accounts/ban/config.yml` y ejecutando `/zn reload`. `/zn config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; se aplica al momento |
| `server-name` | `string` | `the server` | Nombre del servidor que se muestra como `<server>` en todas las pantallas de desconexión |
| `default-suspend-duration` | `string` | `7d` | Duración de `/zn suspend` cuando no se indica (`s`, `m`, `h`, `d`, `w` o `perm`) |

## Dónde se guardan los datos

`modules/accounts/ban/config.yml`, `data/accounts/ban/ban-audit.yml`

## Límites y verificación

Con `enabled: false`, las acciones de baneo/expulsión/suspensión indican que el módulo Ban está deshabilitado.

## Ver también

- Grupo: **Cuentas y seguridad** ([auth](auth.md), [antibot](antibot.md), [jail](jail.md))
- [Referencia de configuración](../../reference/nexus.md)
