---
title: Updater
zp_module: updater
zp_plugin: guard
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/updater/config.yml
zp_where: "/zg config updater"
---

# Updater

## What it does

<div class="zp-quick" markdown="1">

Learn when a newer Guard version is released; it only tells you and never downloads anything.

Compares the installed version with the release tags on GitHub, shortly after start and every `check_interval_hours` hours, and tells the console and joining admins. It never downloads anything.

</div>

## Permissions

`zguard.admin` (operators)

## Commands

`/zg config updater`

## Menus and dialogs

Settings editor (`/zg config updater`).

## Options

Every option is changed in game with `/zg config updater` (the module's configuration dialog) or by editing `modules/admin/updater/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for version update checks; requires a server restart |
| `check_on_start` | `boolean` | `true` | Looks for a newer version shortly after the server starts |
| `check_interval_hours` | `integer` | `24` | Hours between later checks; 0 checks only on start |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Guard` | GitHub repository (owner/name) whose release tags are compared |
| `notify_admins` | `boolean` | `true` | Tells players with zguard.admin on join when a newer version exists |

## Where data is kept

`modules/admin/updater/config.yml`

## Limits and verification

Starts off (`enabled: false`); switching it needs a full server restart. It needs internet access and a publicly readable repository; otherwise the console says the check could not run.

## See also

- Group: **Admin & Tools** ([logging](logging.md), [integrations](integrations.md), [debug](debug.md), [database](database.md))
- [Config reference](../../reference/guard.md)
