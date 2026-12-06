---
title: Homes
zp_module: homes
zp_plugin: nexus
zp_group: "Travel & Economy"
zp_enabled: "true"
zp_file: modules/travel/homes/config.yml
zp_where: "/zn config homes"
---

# Homes

## What it does

<div class="zp-quick" markdown="1">

Give each player named homes they can teleport to, with a limit, a warmup and a cooldown that you set.

Named personal homes with configurable limit, teleport warmup (cancel on move/damage), cooldown, home rename/public flags, and admin inspection of other players' homes.

</div>

## Permissions

`zn.homes.use` (everyone), `zn.homes.admin` (operators, for `player <target>`)

## Commands

`/zn homes [menu|list|set [name]|del [name]|tp [name]|rename <old> <new>|public <name> <true|false>|player <target>]`

## Menus and dialogs

Homes navigator Paper Dialog (`/zn homes`), Floodgate form, and the client mod `K` -> Travel tab.

<figure class="zp-shot" markdown="1">

![List of the player's homes](../../assets/images/shots/en/homes-list.png)

<figcaption>List of the player's homes</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Dialog to edit one home](../../assets/images/shots/en/homes-edit.png)

<figcaption>Dialog to edit one home</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config homes` (the module's configuration dialog) or by editing `modules/travel/homes/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `default-max-homes` | `integer` | `3` | Base maximum home count without permissions |
| `warmup-seconds` | `integer` | `3` | Teleportation warmup delay |
| `cooldown-seconds` | `integer` | `5` | Cooldown period between home teleports |
| `cancel-on-move` | `boolean` | `true` | Cancel teleportation if player moves |
| `cancel-on-damage` | `boolean` | `true` | Cancel teleportation if player takes damage |

## Where data is kept

`modules/travel/homes/config.yml`, `data/travel/homes/homes.yml`

## Limits and verification

Player-only commands for personal home actions.

## See also

- Group: **Travel & Economy** ([warps](warps.md), [toolkit](toolkit.md), [economy](economy.md), [trades](trades.md))
- [Config reference](../../reference/nexus.md)
