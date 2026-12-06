# First-time configuration

This page is for the person who just dropped the jars on a server. It takes about
ten minutes. Nothing here is required reading for players.

## What each plugin does

| Plugin | In short |
|---|---|
| **Zelly's Nexus** (`/zn`) | Everyday services: login, homes, warps, teleport requests, clans, chat, economy, tab list, bans and jail, inventory tools, item editor. |
| **Zelly's Guard** (`/zg`) | Protection: claims, regions, protection stones, block logging, PvP rules, graves, anti-xray. |
| **BlockProt Reloaded** | Locks for chests, doors and other blocks. Guard talks to it when both are installed. |

They work alone, but they share menus and settings when installed together.
Nexus and Guard need Java 25 and Paper (or Purpur, Folia) 26.x.

## Where things live

Each plugin keeps everything in its own folder inside `plugins/`:

```
plugins/
  ZellysNexus/
    config.yml              global settings: language, theme, guide, updater
    modules/<group>/<module>/       one folder per module
      config.yml            that module's settings, starting with enabled: true/false
      (data files)          homes, warps, bans and so on, next to the config
  ZellysGuard/
    config.yml
    modules/<group>/<module>/       same layout; worlds has the per-world profiles
  BlockProtReloaded/
    config.yml
```

Edit files only while you understand the key; every key has a comment, and every key is also
in the in-game editor (`/zn config`, `/zg config`). The full lists are in
[Nexus configuration](nexus/configuration.md) and [Guard configuration](guard/configuration.md).
Module switches need a restart; most other changes apply with `/zn reload` or `/zg reload`.

## The recommended setup

On a fresh install every module is already on. The recommended setup stays for servers that turned
modules off, and sets sensible global values:

- `/zn recommended` (the same as `/zn recommended modules`) enables auth, antibot, ban, inventory,
  clans, itemedit, toolkit, homes, warps and integrations. It does **not** touch the other modules;
  turn any single module on or off with its toggle in `/zn config`.
- `/zn recommended config` sets the global keys `bedrock_forms` and `setup_notice` to `true`, and
  `admin_tiers.enabled` and `apply_recommended_on_start` to `false`.
- `/zn recommended all` does both, and also applies Guard's and BlockProt Reloaded's values if
  they are installed. `/zg recommended all` does the same for Guard.
- Running it twice does nothing unless you add `force`. `undo` restores the previous values.

Nothing is applied by itself. The console notice only tells you it is pending.

## The first-start guide

Every module is on by default on a fresh install, so there is nothing to switch on. The first-start
guide is shown once: in the console on the first start, and in chat to each admin the first time that
admin joins. It points to `/zn modules`, the list of every module by group with its state and a
one-line purpose. Switching modules on or off, reloading or restarting never shows it again. An admin
who has not looked yet gets one short reminder line every `setup_reminder_days` days (default 7, `0` =
never). The guide is finished when an admin opens `/zn modules` or uses Enable all.

**Enable all** (in the config editor and on the Modules screen) switches on every module that is off.
It asks for a confirmation only when auth is off, because auth changes how players join: everyone
must register and log in. The admin who clicked stays signed in when they have an account. The result
is always written in chat.

## Module groups

Nexus shows its modules in one fixed order everywhere: the console boot list, `/zn modules`, the config
editor and the folders under `modules/` and `data/`. The groups are Accounts & Safety (auth, antibot,
ban, jail), Community & Chat (chat, join, clans, tab, motd), Travel & Economy (homes, warps, toolkit,
economy, trades), Objects & Kits (kits, itemedit) and Admin & Tools (inventory, servercontrol, integrations,
updater, debug). Guard uses the same idea with its own groups.

Once the server has finished loading, the console prints one ordered Zaynr Ecosystem block: the Nexus logo
and versions, the integrations found, the modules of Nexus, Guard and BlockProt Reloaded each under its own
heading, one list of outgoing network calls for every Zaynr plugin, and then this first-start guide. With only
Guard or only BlockProt Reloaded installed, the block is that plugin's own. At the same moment each plugin
logs `[reflection-check] OK ...`; a line that says `FAILED` names the server or plugin class it could not find.

## First steps, in order

1. Start the server once with the jars in `plugins/`, then stop it or leave it running.
2. Read the First Start Guide in the console. It links here.
3. Set `language` in `plugins/ZellysNexus/config.yml` (`en` or `es`). Guard has its own `language_file`.
4. Run `/zn recommended all` (and `/zg recommended all` if you did not use `all` from Nexus).
5. Restart the server so the module switches take effect.
6. Turn on the modules you also want (economy, jail, motd...) in `/zn config`.
7. Join, run `/zn menu` and `/zg user`, and check that the buttons you expect are there.
8. Set the player guide delivery (see below) and give permissions to your groups.
9. Run `/zn debug all` once. It should report no failures.

## Permissions

Operators get the admin nodes by default. Players get the everyday ones by default
(`zguard.user`, `zn.guide`). The module nodes such as `zn.homes.use` are listed on each
module page.

The important ones:

| Node | What it allows |
|---|---|
| `zn.admin` | Nexus admin menu, config editor, reload. |
| `zn.admin.t1` to `zn.admin.owner` | Admin tiers; only used when `admin_tiers.enabled: true`. |
| `zguard.admin` | Guard admin menu and commands. |
| `zguard.bypass` | Ignore claim and region protection. |
| `zn.guide` | Read the in-game player guide (default: everyone). |

LuckPerms examples (run in the console):

```
lp group default permission set zn.homes.use true
lp group default permission set zn.warps.use true
lp group default permission set zn.economy.pay true
lp group moderator permission set zn.admin.t1 true
lp group admin permission set zn.admin true
lp group admin permission set zguard.admin true
lp user SomeName permission set zn.guide false
```

If a button or command is missing for a player, the permission is the first thing to check:
menus only show entries the player may use.

## Telling your players

- Point them to `/zn menu` for Nexus and `/zg user` for Guard. Both are plain menus.
- Turn on the [in-game player guide](nexus/guide.md): `guide.mode` in `config.yml` chooses chat
  pages, a dialog or a written book, and `guide.offer_on_first_join: true` offers it to new players.
- `/zn help` and `/zg help` list only what the player can use.
- Bedrock players (with Floodgate) get forms instead of dialogs; nothing to configure.
