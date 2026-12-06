# BlockProt Reloaded { .zp-sr }

<div class="zp-banner" markdown="1">

![BlockProt Reloaded](../assets/images/bpr/banner.png)

</div>

Locks for chests, furnaces, barrels, doors, trapdoors, item frames, vehicles and workstations on Paper servers. Players lock a block from a menu (native Paper dialog or Bedrock form) and do not need commands. It is a GPL-3.0 fork of [spnda/BlockProt](https://github.com/spnda/BlockProt), maintained by Zar. Current release: {{ bpr.main }}.

## Purpose and philosophy

One plugin for every lock on the server: chests, doors, item frames, vehicles and workstations share one menu instead of one plugin each.

- **Menus, not commands.** Players lock and share a block from a native Paper dialog (a form on Bedrock); `/bp` covers the same actions for those who prefer typing.
- **Friends with levels.** Trust a friend to open, deposit or manage, block by block or for everything you own.
- **Built for current Paper.** Paper, Purpur and Folia, with separate editions for older Minecraft versions.
- **Translated.** English and Spanish included, every text editable.

## Start here

<div class="zp-steps" markdown="1">

1. **Install.** Put the jar in `plugins/`, start the server once, stop it. See [First-time configuration](../ftc.md) if you also run Nexus or Guard.
2. **Try it.** Place a chest, then sneak and right-click it. The lock menu opens and the chest is already yours.
3. **Check commands and permissions.** [Commands and permissions](commands.md) covers `/bp` and its subcommands.
4. **Tune it.** [Configuration](configuration.md) lists every key, including `use_menus` and the per-plugin integration toggles.

</div>

## Requirements

| Item | Needs |
|---|---|
| Server | Paper, Purpur or Folia, `1.21.7` - `26.3` (older versions: see [Editions and platform](#editions-and-platform)) |
| Java | 21 or newer, 25 for `26.x` |
| Optional | PlaceholderAPI, ViaVersion, Geyser and Floodgate, and the [protection plugins](#integrations) |

## How locking works

- **Opening the menu.** Sneak and right-click a lockable block. The menu has a lock toggle, redstone and hopper settings, friends, a display name, ownership transfer and, on workstations, a locator for the linked villager.
- **Automatic locks.** Blocks lock when placed (default). Double chests share one lock state, and the owner's default friend list is copied to new locks.
- **Friends and levels.** Add friends per block or as a default list. Levels: Basic (deposit and take), Operator (also block settings), Full Manager (also friends) and Custom.
- **Custom level.** Toggles single abilities per friend: open, deposit, withdraw, manage friends, open settings, change settings, rename, inspect contents, view the audit log, redstone.
- **Audit log.** Each block records when a friend opens it, takes or places items, or is denied. Owners can get notified.
- **Other protections.** Locked blocks resist explosions, pistons and unwanted hopper and redstone input. Shulker boxes keep their lock inside the dropped item. Item frames, chest boats and storage or hopper minecarts use the same sneak and right-click. Villagers whose job site is a protected workstation inherit its protection.
- **Cleanup.** World expiry and inactivity cleanup remove stale locks, and a world's locks can be deleted with undo.

Out of scope: Fabric, Forge and NeoForge mods, unstable APIs, overwriting your configuration on update, and hardcoded player-facing text.

## Interfaces

Two presentation engines, chosen automatically per player:

- **Native Paper Dialogs** on Paper 1.21.7 or later, with a pastel palette. Without the dialog API, menu
  commands tell the player what to do and the console warns.
- **Bedrock forms** for players joining through Geyser and Floodgate, that follow the dialogs.

BlockProt Reloaded (`main`) uses no chest menus.

## Editions and platform

| Edition | Branch | Version | Minecraft | Java | Folia | UI engines | Subcommands & Audit |
|---|---|---|---|---|---|---|---|
| BlockProt Reloaded | `main` | {{ bpr.main }} | `1.21.7` - `26.3` | `21+` (`25` for `26.x`) | Yes | Paper Dialogs + Bedrock Forms | `20` subcommands including `/bp logs` |
| BlockProt Reloaded Legacy | `BlockProt-Reloaded-Legacy` | {{ bpr.reloaded_legacy }} (`bprl-`) | `1.20.5` - `1.21.6` | `21+` | Yes | Chest + Bedrock Forms (no Paper Dialogs) | `19` subcommands (no `/bp logs`; per-block Clock button audit in chest GUI) |
| BlockProt Legacy | `BlockProt-Legacy` | {{ bpr.legacy }} (`bpl-`) | `1.18.2` - `1.20.4` | `17+` | `1.19.4+` | Chest + Bedrock Forms (no Paper Dialogs) | `19` subcommands (no `/bp logs`; per-block Clock button audit in chest GUI) |

Legacy editions receive bug fixes and compatibility only, never new features; native Paper Dialogs and `/bp logs` exist only in BlockProt Reloaded (`main`), while legacy editions use chest inventory menus and Bedrock forms (with per-block access audit via the chest GUI Clock button). All three editions share the plugin name `BlockProtReloaded` (sharing one data folder and permission set), default `notify_op_of_updates: true`, query `Zaynr-Ecosystem/BlockProt-Reloaded` for updates, and log a red unsupported-version banner before disabling the plugin when booted on an older or newer unsupported Minecraft version. The legacy editions are not tested on a running `1.18.2` - `1.21.6` server; unit tests and edition integrity checks cover them. The published release table is on the [Releases](../releases.md) page.

- Supported and tested: Paper, Purpur, and Folia (`26.1.2` - `26.3`, `main` {{ bpr.main }}).
- Recognized but not tested: Pufferfish, Leaf, Leaves, and Gale.
- Plain Spigot starts with an unsupported warning; plain CraftBukkit is refused.
- Hybrid server software (Mohist, Magma, CatServer, Arclight) is out of scope.

## Storage

File-based NBT on each protected block is the primary source of truth. Player
preferences and friend data live in the player's persistent data container. SQLite
stores the per-block audit log and the offline player cache, and an optional
MySQL/MariaDB index mirrors block locations and default friend lists for external queries. Plugin
updates never overwrite existing administrator configuration files.

## Integrations

| Plugin | Behavior |
|---|---|
| WorldGuard | Evaluates region flags and the `allow-blockprot` custom flag |
| Towny | Respects town and plot boundaries; cleans unclaims; optional ruined-town bypass |
| Lands | Honors claim permissions and wilderness protection options |
| ClaimChunk | Restricts locking and container access to chunk owners |
| GriefPrevention | Honors claim ownership |
| Residence | Restricts locking and container interaction to residence owners |
| WorldEdit | Optional auto-lock for newly pasted structures |
| PlaceholderAPI | Exposes block counts and default friend placeholders |
| ViaVersion | Client protocol version detection |
| Geyser / Floodgate | Bedrock name resolution and native Bedrock forms |

Integrations are configured centrally in `integrations.yml`, and each one has an
`enabled` toggle. A developer API is published through JitPack with documented query
methods (`BlockProtAPI`) and five cancellable events for other plugins.

### Area API for other plugins

Added to `BlockProtAPI` in 1.4.7, for claim and region plugins:

| Method | Behaviour |
|---|---|
| `locksInArea(String world, BoundingBox box)` | Future with the recorded locks (`owner`, `location`) inside `min <= block < max`. Runs off the main thread and loads no chunk, so a record may point to a block without a lock |
| `lockedBlocks(UUID owner)` | Recorded lock locations of a player in loaded worlds; loads no chunk |
| `countLocks(UUID owner, Predicate<Location> inside)` | How many of those records match; loads no chunk |
| `unlock(Block block)` | Removes a lock without a player and fires no event; use `unlockBlock(Block, Player)` when listeners must hear it. Call it on the block's region thread with the chunk loaded. `false` when there is no lock |
| `moveLock(Block block, UUID from, UUID to)` | Same as `transferLock`, returning `true` or `false`. The previous owner stays as a friend; loads the chunk, fires no event and ignores the new owner's limit |
| `openLockDialog(Player player, Block block)` | Opens the lock menu from anywhere; `false` when the block is not lockable or the player may not open it |

### Ecosystem stack (Zelly's Nexus, Zelly's Guard)

When deployed alongside [Zelly's Nexus](../nexus/index.md) and [Zelly's Guard](../guard/index.md):

- **Role:** BlockProt Reloaded manages per-block, container, workstation, and entity locking, while Zelly's Guard handles land claims, regions, protection stones, graves, and world rules, and Zelly's Nexus provides core server utilities, auth, chat, and player hubs.
- **Load order:** `BlockProtReloaded` loads before `ZellysNexus`, and both load before `ZellysGuard` (`load: BEFORE` in `paper-plugin.yml`).
- **Menu bridge (`use_menus: true`):** Enabling `use_menus: true` in BlockProt Reloaded's `config.yml` is required for `/zg blockprot` and the client mod `K` -> Protection -> `BlockProt` button to open `/bp user` or `/bp admin`.
- **Recommended cascade:** Running `/zn recommended [all|config|modules|<module>] [force] [exclude <plugin> ...]` cascades to installed ecosystem plugins (`guard`, `bpr`) and applies `/bp recommended` (which sets `use_menus: true`). The `exclude` parameter exists only in `/zn recommended`; `/zg recommended` cascades without `exclude` and rejects it.

## License

Licensed under the GNU General Public License v3.0, based on BlockProt by spnda, with
the original copyright notices preserved as required by GPL v3.

## Reference

- [Commands and permissions](commands.md)
- [Configuration](configuration.md)
