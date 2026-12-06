---
title: Database (Base de Datos)
zp_module: database
zp_plugin: guard
zp_group: "Administración y herramientas"
zp_enabled: "false"
zp_file: modules/admin/database/config.yml
zp_where: "/zg config database"
---

# Database (Base de Datos)

## Qué hace

<div class="zp-quick" markdown="1">

Elige dónde guarda Guard sus datos: el archivo SQLite incluido o un servidor MySQL/MariaDB externo.

Configura el motor de persistencia de Guard: SQLite embebido (`guard.db`, por defecto) o MySQL/MariaDB externo mediante HikariCP.

</div>

## Permisos

`zguard.admin` (operators)

## Comandos

Managed through `/zg config` and `/zg reload` (switching engines requires a full server restart).

## Menús y diálogos

Campos editables desde el editor de configuración (`/zg config`); sin pantalla de módulo independiente.

## Opciones

Todas las opciones se cambian en el juego con `/zg config database` (diálogo de configuración del módulo) o editando `modules/admin/database/config.yml` y ejecutando `/zg reload`. `/zg config search <texto>` encuentra una opción por nombre.

| Clave | Tipo | Por defecto | Descripción |
|---|---|---|---|
| `storage.type` | `string` | `sqlite` | `sqlite` o `mysql` |
| `storage.sqlite.file` | `string` | `guard.db` | Archivo SQLite |
| `storage.mysql.host` | `string` | `localhost` | Host MySQL |
| `storage.mysql.port` | `integer` | `3306` | Puerto MySQL |
| `storage.mysql.database` | `string` | `guard` | Base de datos |
| `storage.mysql.user` | `string` | `guard` | Usuario |
| `storage.mysql.password` | `string` | `""` | Contraseña |
| `storage.mysql.pool_size` | `integer` | `10` | Tamaño del pool |

## Dónde se guardan los datos

`modules/admin/database/config.yml`, `guard.db` (at plugin data folder root)

## Límites y verificación

Sin interruptor `enabled`: el almacenamiento siempre está activo y `storage.type` elige SQLite o MySQL. Una clave `enabled` antigua se elimina tras una copia con fecha en `backups/`. Un `database.yml` antiguo en la raíz se copia aquí y se renombra a `database.yml.migrated`.

## Ver también

- Grupo: **Administración y herramientas** ([logging](logging.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Referencia de configuración](../../reference/guard.md)
