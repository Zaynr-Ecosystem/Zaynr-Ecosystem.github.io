---
title: Debug
zp_module: debug
zp_plugin: nexus
zp_group: "Admin & Tools"
zp_enabled: "true"
zp_file: modules/admin/debug/config.yml
zp_where: "/zn config debug"
---

# Debug

## What it does

<div class="zp-quick" markdown="1">

Check that the plugin works: run the built-in diagnostics and read the dated reports.

Disabled-by-default self-diagnostics suite running automated checks across 16 plugin areas and saving dated diagnostic reports under `debug/`.

</div>

## Permissions

`zn.debug` (operators)

## Commands

`/zn debug [area|menu]`

## Menus and dialogs

Interactive Paper Dialog launcher (`/zn debug menu`) for players when dialogs are enabled; console runs headless checks directly.

<figure class="zp-shot" markdown="1">

![Debug dialog](../../assets/images/shots/en/debug.png)

<figcaption>Debug dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config debug` (the module's configuration dialog) or by editing `modules/admin/debug/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once. Hidden commands stay registered |

## Where data is kept

`modules/admin/debug/config.yml`, `logs/debug/debug-<date>.log`

## Limits and verification

Starts disabled (`enabled: false`). Enable in `modules/admin/debug/config.yml` and restart before running runtime diagnostics.

## See also

- Group: **Admin & Tools** ([inventory](inventory.md), [servercontrol](servercontrol.md), [integrations](integrations.md), [updater](updater.md))
- [Config reference](../../reference/nexus.md)
