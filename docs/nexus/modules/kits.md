---
title: Kits
zp_module: kits
zp_plugin: nexus
zp_group: "Objects & Kits"
zp_enabled: "true"
zp_file: modules/items/kits/config.yml
zp_where: "/zn config kits"
---

# Kits

## What it does

<div class="zp-quick" markdown="1">

Build ready-made item kits in a dialog and let players claim them, with cooldown, price and first-join rules.

Ready-made item kits: admins build them in a six-page dialog (armour with trim and dye, items, enchantments, rules such as cooldown, price, one time only and first-join), players list and claim them.

</div>

## Permissions

`zn.kit.<name>` claims a kit; `zn.kit.admin` (operators) creates, edits and gives kits

## Commands

`/zn kit [name] [player]`, `/zn kits`, `/zn showkit <name>`, `/zn createkit [name] [cooldown] [preset]`, `/zn editkit <name> [cooldown|price|onetime|firstjoin <value>]`, `/zn delkit <name>`, `/zn kitreset <name> [player]`

## Menus and dialogs

Paper Dialog kits screen and kit builder (`/zn kits`, `/zn createkit`), Bedrock forms and the Zaynr Client renderer, in the same order.

<figure class="zp-shot" markdown="1">

![Kit builder, step 1 of 6, where an admin names a new kit](../../assets/images/shots/en/kits-builder.png)

<figcaption>Kit builder, step 1 of 6, where an admin names a new kit</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config kits` (the module's configuration dialog) or by editing `modules/items/kits/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `enchantments.allow-over-max-level` | `boolean` | `false` | `true` lets a kit enchantment go above the vanilla maximum level (up to 255); `false` keeps the vanilla maximum |
| `enchantments.allow-any-item` | `boolean` | `false` | `true` lets an enchantment go on any item (for example Sharpness on a pickaxe); `false` only on items it is valid for |
| `first-join-give` | `boolean` | `true` | `true` hands kits marked "first join" to a player the first time they ever join; `false` means those kits are only claimed by hand |

## Where data is kept

`modules/items/kits/config.yml`, `data/items/kits/kits.yml`

## Limits and verification

Kits are claimed in game; the price is charged from the Nexus economy, so a paid kit needs the `economy` module on. Enchantments stay at the vanilla maximum and only go on valid items unless the two enchantment options are turned on.

## See also

- Group: **Objects & Kits** ([itemedit](itemedit.md))
- [Config reference](../../reference/nexus.md)
