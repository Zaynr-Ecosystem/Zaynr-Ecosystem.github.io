---
title: Integrations
zp_module: integrations
zp_plugin: guard
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/integrations/config.yml
zp_where: "/zg config integrations"
---

# Integrations

## What it does

<div class="zp-quick" markdown="1">

See which companion plugins Guard found and get a warning when Block Protection menus are not enabled.

Detects installed ecosystem companions (`BlockProtReloaded`, `ZellysNexus`, `Floodgate`, `PlaceholderAPI`, `LuckPerms`), warns at startup when BPR `use_menus` is false, and renders the integrations summary.

</div>

## Permissions

`zguard.admin.t1` (or `zguard.admin` when `admin_tiers.enabled: false`)

## Commands

`/zg integrations`

## Menus and dialogs

Integrations status Paper Dialog for players; prints status list in console.

## Options

Every option is changed in game with `/zg config integrations` (the module's configuration dialog) or by editing `modules/admin/integrations/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for ecosystem integrations; requires a server restart |

## Where data is kept

`modules/admin/integrations/config.yml`

## Limits and verification

Starts disabled (`enabled: false`) in its module config (`modules/admin/integrations/config.yml`), while `BlockProtLink` and `NexusLink` still bridge core integrations when detected.

## See also

- Group: **Admin & Tools** ([logging](logging.md), [updater](updater.md), [debug](debug.md), [database](database.md))
- [Config reference](../../reference/guard.md)
