---
title: Logging (Registro de Bloques)
zp_module: logging
zp_plugin: guard
zp_group: "Administración y herramientas"
zp_enabled: "true"
zp_file: modules/admin/logging/config.yml
zp_where: "/zg config logging"
---

# Logging (Registro de Bloques)

## Qué hace

<div class="zp-quick" markdown="1">

Registra quién hizo qué en el mundo, consúltalo y deshaz los daños.

Módulo de registro y reversión de acciones (`inspect`, `lookup`, `rollback`) con búfer hacia SQLite (`queue_batch_size`).

</div>

## Permisos

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Comandos

`/zg log <inspect|lookup|rollback>`

## Menús y diálogos

Diálogo explorador del registro cuando está habilitado.

## Opciones

Todas las opciones se cambian en el juego con `/zg config logging` (diálogo de configuración del módulo) o editando `modules/admin/logging/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Interruptor del módulo; requiere reinicio |
| `retention_days` | `integer` | `30` | Días de retención de registros en base de datos |
| `queue_batch_size` | `integer` | `100` | Tamaño del lote de acciones antes de guardar |
| `rollback_limit` | `integer` | `5000` | Cambios máximos que deshace una sola restauración |
| `track.containers` | `boolean` | `true` | Registra cambios en cofres y contenedores |
| `track.chat` | `boolean` | `true` | Registra el chat |
| `track.commands` | `boolean` | `true` | Registra los comandos usados |
| `track.kills` | `boolean` | `true` | Registra los jugadores y criaturas que matan los jugadores |
| `track.signs` | `boolean` | `true` | Registra los textos de los carteles |
| `track.fire` | `boolean` | `true` | Registra los daños del fuego |
| `track.explosions` | `boolean` | `true` | Registra los daños de explosiones |
| `track.liquids` | `boolean` | `true` | Registra la colocación y el flujo de líquidos |
| `track.mobs` | `boolean` | `true` | Registra los bloques que cambian las criaturas |
| `track.command_redact` | `list` | `[login, l, register, reg, changepassword, changepass, unregister, totp, 2fa, msg, tell, w, whisper, m, t, pm, dm, r, reply, mail]` | Comandos cuyos argumentos se guardan ocultos (contraseñas y mensajes privados) |

## Dónde se guardan los datos

`modules/admin/logging/config.yml`, stored in `guard.db`

## Límites y verificación

Viene activado (`enabled: true`); si se apaga, `/zg log` responde que no está disponible. `queue_batch_size` se aplica en `ActionConsumer`; las entradas más antiguas que `retention_days` se purgan al iniciar y cada seis horas (0 conserva todo).

## Ver también

- Grupo: **Administración y herramientas** ([integrations](integrations.md), [updater](updater.md), [debug](debug.md), [database](database.md))
- [Referencia de configuración](../../reference/guard.md)
