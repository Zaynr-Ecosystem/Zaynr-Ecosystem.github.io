# Zelly's Guard { .zp-sr }

<div class="zp-banner" markdown="1">

![Zelly's Guard](../assets/images/guard/banner.png)

</div>

Zelly's Guard is a protection suite for modern Paper and Folia servers (Minecraft 26.x).
It covers regional protection, golden shovel claims, protection stones, block logging,
PvP control, death graves, anti-xray heuristics, and container-lock integration through
BlockProt Reloaded.

## Purpose and philosophy

Zelly's Guard gathers protection into one optimized engine instead of scattering claims, protection stones, regions, graves, PvP control, logging with rollback and anti-xray across many separate plugins. One plugin gives one command route, one configuration layout, one consistent interface and fewer moving parts.

- **One route.** Everything is reachable under `/zg <subcommand>`.
- **Modular.** Each feature is a module with its own `modules/<module>/config.yml`, turned on or off on its own.
- **Modern interfaces.** Native Paper dialogs on Java, Floodgate forms on Bedrock and the optional client mod; never chest-slot menus.
- **Integrate, do not duplicate.** Container locks belong to BlockProt Reloaded; Guard links with it and with Zelly's Nexus when they run together.
- **Built for current Paper.** Java 25, Paper, Purpur and Folia 26.x, English and Spanish inside the jar.

Guard is under active development (0.1.0-alpha). Logging with rollback, the block blacklist and anti-xray ship turned on; turn any module off in its module file or with `/zg config disable <module>`.

## Start here

**Claim your first land (players)**

<div class="zp-steps" markdown="1">

1. Run `/zg claim wand` and take the golden shovel.
2. Right-click one corner, then the opposite corner, then run `/zg claim confirm`.
3. Open `/zg` > Placements to see your claim, its coordinates and dimension; add a friend with `/zg claim trust Steve`.

</div>

**Set up the server (administrators)**

<div class="zp-steps" markdown="1">

1. Run `/zg recommended all` to apply the recommended setup, then `/zg reload`.
2. Open `/zg admin` and change any option from its settings menu; every value in `config.yml` has an entry there.
3. Check the data folder (`config.yml`, `modules/`, `lang/`, `data/`, `logs/`, `backups/`) described in [Configuration](configuration.md#data-folder).

</div>

Every command shows its arguments and an example: `/zg help <command>` (for example `/zg help claim`).

## Requirements

| Item | Needs |
|---|---|
| Server | Paper, Purpur or Folia 26.x |
| Java | 25 |
| Optional | Zelly's Nexus, BlockProt Reloaded, PlaceholderAPI, LuckPerms, Floodgate, WorldEdit, WorldGuard, BlueMap or squaremap |

## How it is built

Zelly's Guard gathers region claims, protection stones, graves, PvP control, block logging and anti-xray
into one plugin, with one command namespace, one configuration layout and one interface. Container locking
is left to BlockProt Reloaded.

- **Unified namespace.** Everything is reachable strictly under `/zg <subcommand>`.
- **Modular subsystems.** 13 feature modules run as independent subsystems with their own
  configurations in `modules/<group>/<module>/config.yml` (antixray, blacklist, claims, combat,
  database, debug, graves, integrations, logging, pvp, regions, stones, updater),
  complemented by `modules/world/worlds/config.yml` for multi-world profile management.
- **Unified interface routing.** Menus render as native Paper dialogs on Java (or a client mod interface when linked with Zelly's Nexus) and native Bedrock forms via Floodgate (custom forms with dropdowns, sliders and toggles where a screen has them). When dialogs are unavailable, Guard sends a translated notice telling players to use `/zg` commands instead, with no chest inventory menu fallback. The user hub and the Regions & Claims, Locks & Protections, Protection Stones, Graves & Recovery and Combat & PvP screens start with a path line (for example `Home > Regions & Claims`) and an icon with a short description; every screen ends with Back (when opened from another screen) or Close; there is no Home button.
- **Integrate, do not duplicate.** Container locking is delegated to BlockProt Reloaded;
  where that plugin is present, Guard detects the link on boot and synchronizes region
  build checks with its lock events. Guard also registers itself inside Zelly's Nexus
  menus when both plugins run together.
- **Built for Paper, Folia, and EN/ES.** Targets Java 25 and Paper, Purpur, and Folia 26.x
  with bundled English and Spanish translations.

## Claiming with the golden shovel

1. Right-click a block while holding a golden shovel to start a selection. The
   interaction itself is cancelled while the shovel is in use.
2. The first click stores the first corner and shows it; the second click completes the
   claim. A further click resets the session and starts a new selection.

Creation rules:

- Both corners must be in the same world.
- The claim expands automatically from the world minimum to the world maximum height.
- Each side must be at least `min_size` blocks long (4 by default, `modules/land/regions/config.yml`).
- The claim must fit in your claim blocks (see [Claims](modules/claims.md)).
- Overlapping an existing region in the same world is rejected.

New claims are stored with a generated name (`claim|<player>|<x>_<z>`) and priority 5.
Corner feedback is a gold block highlight, cleared when you quit or stop holding a golden
shovel.

Claims are managed with `/zg claim` or its settings dialog (`/zg claim menu`): members get
`access`, `container`, `build` or `manage` trust, and flags are set per claim. Management acts
on the claim you are standing in.

## Protection stones

A protection stone is a tagged item given with `/zg stone give` (or bought, when it has a price).
Placing it creates a protected area around it with priority 10; a block mined from the world never
does. Overlapping another player's protected cuboid is rejected, and each player can keep up to
the configured number of stones (5 by default). The owner of the stone, or a player with
`zguard.bypass`, can break it to free the area and get the stone item back; anyone else is blocked.
See [Protection Stones](modules/stones.md).

## Region flags

- `build` - block placement and breaking
- `interact` - block interactions
- `pvp` - player-versus-player damage
- `mob-spawning` - natural monster spawning
- `fire` - fire spread and burning
- `explosions` - explosion block damage
- `entry` - walking in for players without access trust

Owners and members of a region act according to their trust level; everyone else is
denied with a translated message.

## Integrations

- **Zelly's Nexus.** When both plugins run together, Guard registers a "Zelly's Guard" entry
  in the Nexus main menu that opens the Guard user hub (`nexus.integrate_command_and_menu`, on by default).
- **BlockProt Reloaded.** Detected on boot, with the active link reported; `/zg blockprot` opens its
  menus and the console recommends installing it when it is missing.
- **Boot report.** The boot sequence detects Zelly's Nexus, Floodgate, PlaceholderAPI,
  LuckPerms, and BlockProt Reloaded, and reports each one as found or not found.
- **Placeholders.** With PlaceholderAPI installed, Guard registers `%zguard_claims%`,
  `%zguard_region%`, `%zguard_pvp%` and `%zguard_combat%`.
- **WorldGuard.** Claims and protection stones cannot be created over a WorldGuard region
  the player does not own.
- **Citizens.** NPCs are ignored by PvP protection and combat tagging.
- **GriefPrevention and WorldGuard import.** `/zg import griefprevention` turns player claims
  into Guard claims and `/zg import worldguard` turns WorldGuard regions into Guard regions.
- **BlueMap and squaremap.** Claims are drawn on the web map when one of them is installed.
- **WorldEdit.** `/zg region create <name>` without a radius uses your WorldEdit selection.
- **ViaVersion.** Players on clients older than 1.21.6 cannot display dialogs; Guard tells them
  to use the commands instead.
- **LuckPerms.** `/zg` and its subcommands are shown and suggested only to players whose
  permissions allow them, so visibility follows each player's group.
- **bStats.** Anonymous usage statistics; turn them off in `plugins/bStats/config.yml`.
- **Developer API.** A small API service exposes the plugin version, whether a module is
  enabled, opening the user hub, and build/interact checks for other plugins.

Some module and feature names resemble those of other plugins because they cover the same job. They are
original implementations, written for a community server and for public use.

## License

Free software under the GNU GPL v3 (GPL-3.0-or-later). The names and logos are reserved; the requests on forks and money are in the [project policy](../policy.md). More on [About](../about.md).

## Reference

- [Commands](commands.md)
- [Configuration](configuration.md)
- [Config reference](../reference/guard.md)
