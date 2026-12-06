---
title: Logging
zp_module: logging
zp_plugin: guard
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/logging/config.yml
zp_where: "/zg config logging"
---

# Logging

## What it does

<div class="zp-quick" markdown="1">

Record who did what in the world, look it up and roll the damage back.

Action logging and rollback module (`inspect`, `lookup`, `rollback`) backed by SQLite queue flushing (`queue_batch_size`).

</div>

## Permissions

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Commands

`/zg log <inspect|lookup|rollback>`

## Menus and dialogs

Action log browser dialog when enabled.

## Options

Every option is changed in game with `/zg config logging` (the module's configuration dialog) or by editing `modules/admin/logging/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `retention_days` | `integer` | `30` | Days to retain logged actions in database |
| `queue_batch_size` | `integer` | `100` | In-memory action buffer flush size |
| `rollback_limit` | `integer` | `5000` | Most changes a single rollback can undo |
| `track.containers` | `boolean` | `true` | Logs changes to chests and containers |
| `track.chat` | `boolean` | `true` | Logs chat |
| `track.commands` | `boolean` | `true` | Logs commands used |
| `track.kills` | `boolean` | `true` | Logs players and mobs killed by players |
| `track.signs` | `boolean` | `true` | Logs sign texts |
| `track.fire` | `boolean` | `true` | Logs fire damage |
| `track.explosions` | `boolean` | `true` | Logs explosion damage |
| `track.liquids` | `boolean` | `true` | Logs liquid placement and flow |
| `track.mobs` | `boolean` | `true` | Logs blocks changed by mobs |
| `track.command_redact` | `list` | `[login, l, register, reg, changepassword, changepass, unregister, totp, 2fa, msg, tell, w, whisper, m, t, pm, dm, r, reply, mail]` | Commands whose arguments are stored redacted (passwords and private messages) |

## Where data is kept

`modules/admin/logging/config.yml`, stored in `guard.db`

## Limits and verification

Ships enabled (`enabled: true`); when turned off, `/zg log` reports unavailable. `queue_batch_size` is enforced in `ActionConsumer`; entries older than `retention_days` are purged on start and every six hours (0 keeps everything).

## See also

- Group: **Admin & Tools** ([integrations](integrations.md), [updater](updater.md), [debug](debug.md), [database](database.md))
- [Config reference](../../reference/guard.md)
