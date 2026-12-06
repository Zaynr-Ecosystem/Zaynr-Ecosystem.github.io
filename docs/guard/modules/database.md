---
title: Database
zp_module: database
zp_plugin: guard
zp_group: "Admin & Tools"
zp_enabled: "false"
zp_file: modules/admin/database/config.yml
zp_where: "/zg config database"
---

# Database

## What it does

<div class="zp-quick" markdown="1">

Choose where Guard keeps its data: the built-in SQLite file or an external MySQL/MariaDB server.

Configures Guard persistence engine: embedded SQLite (`guard.db`, default) or external MySQL/MariaDB via HikariCP.

</div>

## Permissions

`zguard.admin` (operators)

## Commands

Managed through `/zg config` and `/zg reload` (switching engines requires a full server restart).

## Menus and dialogs

Editable fields exposed inside Admin Config Editor (`/zg config`); no standalone module hub screen.

## Options

Every option is changed in game with `/zg config database` (the module's configuration dialog) or by editing `modules/admin/database/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `storage.type` | `string` | `sqlite` | `sqlite` or `mysql` |
| `storage.sqlite.file` | `string` | `guard.db` | SQLite file name |
| `storage.mysql.host` | `string` | `localhost` | MySQL host |
| `storage.mysql.port` | `integer` | `3306` | MySQL port |
| `storage.mysql.database` | `string` | `guard` | MySQL database |
| `storage.mysql.user` | `string` | `guard` | MySQL user |
| `storage.mysql.password` | `string` | `""` | MySQL password |
| `storage.mysql.pool_size` | `integer` | `10` | MySQL pool size |

## Where data is kept

`modules/admin/database/config.yml`, `guard.db` (at plugin data folder root)

## Limits and verification

No `enabled` switch: storage is always on and `storage.type` chooses SQLite or MySQL. An old `enabled` key is removed after a timestamped backup in `backups/`. A legacy root `database.yml` is copied here and renamed to `database.yml.migrated`.

## See also

- Group: **Admin & Tools** ([logging](logging.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Config reference](../../reference/guard.md)
