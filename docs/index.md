---
title: Zaynr-Ecosystem
hide:
  - navigation
  - toc
---

# Zaynr-Ecosystem { .zp-sr }

<div class="zp-banner" markdown="1">

![Zaynr Ecosystem](assets/images/ecosystem/banner.png)

<p class="zp-lead">Two Paper plugins and a container-locking plugin. Use them together or one at a time.</p>

</div>

## Purpose and philosophy

One plugin instead of many. A server usually stacks a dozen separate plugins for login, homes, claims, locks and chat, each with its own commands, files and menus. The Zaynr Ecosystem replaces that stack with a few plugins that share one way of working:

- **Modular.** Every feature is a module you turn on or off on its own, with its own settings file.
- **One command route.** `/zn`, `/zg` and `/bp` hold everything, so vanilla and other plugins keep their commands.
- **Modern dialogs.** Native Paper dialogs on Java and Floodgate forms on Bedrock, never chest-slot menus.
- **Built for current Paper.** Java 25, Paper, Purpur and Folia 26.x.
- **Translated.** English and Spanish included, every text editable.

<div class="zp-cards" markdown="1">

<div class="zp-card zp-nexus" markdown="1">

![](assets/images/nexus/icon.png)

## Zelly's Nexus

Everyday server services under `/zn`: login, homes, warps, clans, chat, bans, tab list and more. Menus are native dialogs on Java and Floodgate forms on Bedrock.

[Nexus docs](nexus/index.md)

</div>

<div class="zp-card zp-guard" markdown="1">

![](assets/images/guard/icon.png)

## Zelly's Guard

Protection under `/zg`: land claims, regions, protection stones, block logging with rollback, graves, PvP rules and per-world profiles.

[Guard docs](guard/index.md)

</div>

<div class="zp-card zp-bpr" markdown="1">

![](assets/images/bpr/icon.png)

## BlockProt Reloaded

Locks for chests, doors, workstations and vehicles. A GPL-3.0 fork of BlockProt, public on GitHub.

[BlockProt Reloaded docs](blockprot/index.md)

</div>

</div>

## See it

Guard dialogs, as players see them in game.

<div class="zp-gallery" markdown="1">

<figure class="zp-shot" markdown="1">

![Guard hub dialog with the main sections](assets/images/shots/en/g-hub.png)

<figcaption>Guard hub dialog with the main sections</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Claim settings dialog in two columns](assets/images/shots/en/g-claim-settings.png)

<figcaption>Claim settings dialog in two columns</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Combat and PvP settings dialog](assets/images/shots/en/g-combat.png)

<figcaption>Combat and PvP settings dialog</figcaption>

</figure>

</div>

## Players and administrators

<div class="zp-paths" markdown="1">

<div class="zp-path" markdown="1">

### I am a player

Learn the commands and menus you can use.

[Nexus for players](nexus/players.md) · [Guard for players](guard/players.md)

</div>

<div class="zp-path" markdown="1">

### I run the server

Install, turn modules on and change every option.

[First-time configuration](ftc.md) · [Nexus for admins](nexus/admins.md) · [Guard for admins](guard/admins.md)

</div>

</div>

## Modules by group

Groups follow the same order as the console, chat and in-game menus.

### Zelly's Nexus

<div class="zp-groups zp-nexus" markdown="1">

<div class="zp-group" markdown="1">

**Accounts & Safety**

- [auth](nexus/modules/auth.md)
- [antibot](nexus/modules/antibot.md)
- [ban](nexus/modules/ban.md)
- [jail](nexus/modules/jail.md)

</div>

<div class="zp-group" markdown="1">

**Community & Chat**

- [chat](nexus/modules/chat.md)
- [join](nexus/modules/join.md)
- [clans](nexus/modules/clans.md)
- [tab](nexus/modules/tab.md)
- [motd](nexus/modules/motd.md)

</div>

<div class="zp-group" markdown="1">

**Travel & Economy**

- [homes](nexus/modules/homes.md)
- [warps](nexus/modules/warps.md)
- [toolkit](nexus/modules/toolkit.md)
- [economy](nexus/modules/economy.md)
- [trades](nexus/modules/trades.md)

</div>

<div class="zp-group" markdown="1">

**Objects & Kits**

- [kits](nexus/modules/kits.md)
- [itemedit](nexus/modules/itemedit.md)

</div>

<div class="zp-group" markdown="1">

**Admin & Tools**

- [inventory](nexus/modules/inventory.md)
- [servercontrol](nexus/modules/servercontrol.md)
- [integrations](nexus/modules/integrations.md)
- [updater](nexus/modules/updater.md)
- [debug](nexus/modules/debug.md)

</div>

</div>

### Zelly's Guard

<div class="zp-groups zp-guard" markdown="1">

<div class="zp-group" markdown="1">

**Land & Protection**

- [regions](guard/modules/regions.md)
- [claims](guard/modules/claims.md)
- [stones](guard/modules/stones.md)
- [graves](guard/modules/graves.md)

</div>

<div class="zp-group" markdown="1">

**Combat & PvP**

- [combat](guard/modules/combat.md)
- [pvp](guard/modules/pvp.md)

</div>

<div class="zp-group" markdown="1">

**World & Safety**

- [worlds](guard/modules/worlds.md)
- [antixray](guard/modules/antixray.md)
- [blacklist](guard/modules/blacklist.md)

</div>

<div class="zp-group" markdown="1">

**Admin & Tools**

- [logging](guard/modules/logging.md)
- [integrations](guard/modules/integrations.md)
- [updater](guard/modules/updater.md)
- [debug](guard/modules/debug.md)
- [database](guard/modules/database.md)

</div>

</div>

## Where to start

<div class="zp-steps" markdown="1">

1. **Install the jars.** Read [First-time configuration](ftc.md): where files live, what `recommended` does, the first steps in order.
2. **Learn the commands you will use.** Each plugin has a Commands page with the syntax, permission and console behavior of every command.
3. **Change settings.** Each plugin has a Configuration page, and a [config reference](reference/nexus.md) with every key and its default.
4. **Combine them.** [Integrations](integrations.md) explains what changes when two or three of the plugins are installed together.

</div>

## Requirements

| Item | Needs |
|---|---|
| Server | Paper, Purpur or Folia 26.x |
| Java | 25 (BlockProt Reloaded: 21 or newer, 25 for 26.x) |
| Source | Guard and Nexus are private while in development; BlockProt Reloaded and this site are public |

Each plugin works on its own. Versions and download notes are on [Releases](releases.md).

## Legal

[Licences and credits](licences.md): licences, third-party components, and credits.

Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.
