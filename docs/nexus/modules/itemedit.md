---
title: ItemEdit
zp_module: itemedit
zp_plugin: nexus
zp_group: "Objects & Kits"
zp_enabled: "true"
zp_file: modules/items/itemedit/config.yml
zp_where: "/zn config itemedit"
---

# ItemEdit

## What it does

<div class="zp-quick" markdown="1">

Edit the item in your hand: name, lore, enchantments, attributes and flags, and save items for later.

Edits held items (name, lore, enchantments, unbreakable flag, attributes, custom model data, item flags), inspects metadata, imports Base64 items, and manages saved/server items.

</div>

## Permissions

`zn.itemedit.admin` (operators; legacy `zellysnexus.itemedit` grants it)

## Commands

`/zn itemedit [menu|rename <name>|lore <add|set|clear>|enchant <ench> <lvl>|unbreakable [bool]|attribute ...|custommodeldata <num>|flags ...|info|import <b64>|storage ...|serveritem ...]`

## Menus and dialogs

Interactive Paper Dialog item editor (`/zn itemedit`) and Floodgate forms.

## Options

Every option is changed in game with `/zn config itemedit` (the module's configuration dialog) or by editing `modules/items/itemedit/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `lore-lines` | `integer` | `8` | Maximum lore lines |
| `limits.max-name-length` | `integer` | `64` | Maximum character length enforced on custom item names |
| `limits.max-lore-line-length` | `integer` | `128` | Maximum character length enforced per item lore line |
| `formatting.allow-color-codes` | `boolean` | `true` | Allow legacy `&` and section color codes in item names and lore |
| `formatting.allow-minimessage` | `boolean` | `false` | Allow MiniMessage tags in item names and lore |
| `economy.repair-cost` | `integer` | `0` | XP levels deducted by `/zn repair` when the sender lacks `zn.admin` (`0` for free) |

## Where data is kept

`modules/items/itemedit/config.yml`, `data/items/itemedit/items.yml`

## Limits and verification

All ItemEdit commands are player-only.

## See also

- Group: **Objects & Kits** ([kits](kits.md))
- [Config reference](../../reference/nexus.md)
