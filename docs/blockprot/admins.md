# For administrators

Everything needed to configure and run BlockProt Reloaded.

- [Configuration](configuration.md): every key with its default, editable in game from the admin menu.
- [Admin commands](commands.md#admin-commands), [permissions](commands.md#permissions) and [staff tiers](commands.md#staff-tiers).
- [Storage](index.md#storage) and [integrations](index.md#integrations), including the Zelly's Nexus and Zelly's Guard stack.

Example: `/bp admin` opens the admin menu with settings, statistics and tools.

Players: see the [player section](players.md).

## Outside services

Three switches control what BlockProt Reloaded sends to the internet. They are in `/bp admin` > Config >
Notifications and in `config.yml`. `/bp network` lists every outgoing connection with its state, and the console prints the same list at every start.

| Switch | Contacts | Off |
|---|---|---|
| `check_for_updates` | `api.github.com` | No update check and no update alert; `/bp update` says it is turned off |
| `metrics_enabled` | `bstats.org` (server software, Java, player count, plugin charts) | Nothing is sent to bStats; takes effect after a restart |
| `skin_lookups` | Mojang, `playerdb.co`, `api.geysermc.org` (player name, UUID or Bedrock XUID) | Heads show the skin only when the server already has it (online players, SkinsRestorer) |

Example: run `/bp network skins off`, or set `skin_lookups: false` in `config.yml` and use `/bp reload`. The optional MySQL index only talks to the database you configure. The full list is in the [privacy file](https://github.com/VictorGugug/BlockProt-Reloaded/blob/main/legal/PRIVACY.md).

## Menu layout

List screens of the admin menu (lockables, auto-drop, world settings, staff tiers, world expiry,
unlock, protection removal) put bulk actions first and end with the `Prev | Home | Next` row; `Home`
returns to the admin menu. Actions that delete protections are red, sit last in the admin menu and ask
for confirmation: removing one lock from the unlock list, deleting a world's protections and removing
a staff role.

## Bedrock admin menu

The Bedrock form follows the order of the Java dialog and checks the same permissions: lockables, config,
staff tiers, world expiry, integrations, statistics, player information, reload, update, diagnostics, about,
unlock and protection removal. Staff tiers and world expiry show only when enabled. Screens that act on a
player ask for the name.

## Servers without the dialog API

The menus need Paper 1.21.7 or later. On a server without the dialog API, a menu command answers the player
in chat with what to do: update the server, or set `use_menus: false` and use `/bp help`. The console warns once,
the boot summary and `/bp about` show `Dialog API: Not available`.
