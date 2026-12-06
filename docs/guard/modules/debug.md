---
title: Debug
zp_module: debug
zp_plugin: guard
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/debug/config.yml
zp_where: "/zg config debug"
---

# Debug

## What it does

<div class="zp-quick" markdown="1">

Check that Guard works: run its built-in health checks.

Disabled-by-default self-diagnostics runner executing core and per-subsystem health checks.

</div>

## Permissions

`zguard.admin.t3` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Commands

`/zg debug [run] [group]`

## Menus and dialogs

Runs interactively via `/zg debug` or headless in console.

## Options

Every option is changed in game with `/zg config debug` (the module's configuration dialog) or by editing `modules/admin/debug/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for diagnostics; requires a server restart |

## Where data is kept

`modules/admin/debug/config.yml`

## Limits and verification

Starts disabled (`enabled: false`); enable in `modules/admin/debug/config.yml` and restart. Automated smoke runs execute `zg debug run` and parse the diagnostics summary independently of `language_file` (`en`, `es`, or custom translations).

## See also

- Group: **Admin & Tools** ([logging](logging.md), [integrations](integrations.md), [updater](updater.md), [database](database.md))
- [Config reference](../../reference/guard.md)
