---
title: Inventory
zp_module: inventory
zp_plugin: nexus
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/inventory/config.yml
zp_where: "/zn config inventory"
---

# Inventory

## What it does

<div class="zp-quick" markdown="1">

Look at, edit, clear or copy a player's inventory and ender chest, and restore what they had when they died.

Live player inventory and ender chest inspection/editing (`/zn inventory see`, `/zn inventory endersee`), clear/clone/give actions, and death snapshot rollback.

</div>

## Permissions

`zn.inventory.see`, `zn.inventory.clear`, `zn.inventory.clone`, `zn.inventory.give`, `zn.inventory.rollback`, `zn.inventory.admin` (all operators)

## Commands

`/zn inventory [menu|see <player>|endersee <player>|clear [player]|enderclear <player>|clone <src> <dst>|enderclone <src> <dst>|give <player> <mat> [amt]|endergive <player> <mat> [amt]|rollback [player]|reload]`

## Menus and dialogs

Paper Dialog backup browser (`/zn inventory`) and standard chest inventory views strictly for inspecting player inventories and ender chests (`/zn inventory see`, `/zn inventory endersee`).

## Options

Every option is changed in game with `/zn config inventory` (the module's configuration dialog) or by editing `modules/admin/inventory/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `rollback.save-on-death` | `boolean` | `true` | Save an automatic in-memory inventory snapshot when a player dies |
| `rollback.save-on-disconnect` | `boolean` | `true` | Save an automatic in-memory inventory snapshot when a player disconnects |
| `rollback.save-on-join` | `boolean` | `false` | Saves an inventory snapshot on join |
| `rollback.save-on-world-change` | `boolean` | `true` | Saves an inventory snapshot on world change |
| `rollback.max-snapshots-per-player` | `integer` | `20` | Maximum in-memory snapshots retained per player |
| `rollback.retention-days` | `integer` | `7` | Maximum age in days before in-memory snapshots are pruned |
| `inspector.allow-modification` | `boolean` | `false` | Allow taking or placing items inside `/zn inventory see` and `/zn inventory endersee` views |

## Where data is kept

`modules/admin/inventory/config.yml` (death snapshots are kept in memory)

## Limits and verification

All Inventory commands are player-only. Death rollback snapshots do not persist across server restarts.

## See also

- Group: **Admin & Tools** ([servercontrol](servercontrol.md), [integrations](integrations.md), [updater](updater.md), [debug](debug.md))
- [Config reference](../../reference/nexus.md)
