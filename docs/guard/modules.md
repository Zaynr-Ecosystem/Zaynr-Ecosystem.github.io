# Modules

Zelly's Guard is modular: every feature is a module that can be turned on or off on its own. A fresh install writes one `config.yml` per module on the first start.

- **Where settings live.** Global settings are in `config.yml`; each module has `modules/<group>/<module>/config.yml` in the plugin data folder. Data files owned by one module are in `data/<group>/<module>/`.
- **Switches apply at once.** Change `enabled` in `/zg config`; after editing a file by hand, run `/zg reload`. Some module switches need a restart, the editor says so.
- **See what is on.** `/zg modules` lists every module, its group and its state; the console start list shows the same groups in the same order.

## Module groups

<!-- zp-groups:start -->

### Land & Protection

Folder: `modules/land/` (settings), `data/land/` (data).

| Module | What it does |
|---|---|
| [`regions`](modules/regions.md) | Define areas with their own rules (build, interact, PvP, lock) and priorities between overlapping areas. |
| [`claims`](modules/claims.md) | Let players claim and protect land with a golden shovel or commands, and share it with trusted players. |
| [`stones`](modules/stones.md) | Let players protect an area just by placing a special stone, with a limit per player. |
| [`graves`](modules/graves.md) | Keep a dead player's items in a grave they can recover, with an optional compass that points to it. |

### Combat & PvP

Folder: `modules/combat-pvp/` (settings), `data/combat-pvp/` (data).

| Module | What it does |
|---|---|
| [`combat`](modules/combat.md) | Stop players from escaping a fight: tag them in PvP, show a timer and punish logging out in combat. |
| [`pvp`](modules/pvp.md) | Let each player switch their own PvP protection on or off, with a cooldown between changes. |

### World & Safety

Folder: `modules/world/` (settings), `data/world/` (data).

| Module | What it does |
|---|---|
| [`worlds`](modules/worlds.md) | Set the rules of each world: difficulty, PvP, keep-inventory, respawn, border and limits. |
| [`antixray`](modules/antixray.md) | Catch players who mine ores suspiciously fast and alert your staff. |
| [`blacklist`](modules/blacklist.md) | Forbid specific blocks and items so that players without the bypass permission cannot place or use them. |

### Admin & Tools

Folder: `modules/admin/` (settings), `data/admin/` (data).

| Module | What it does |
|---|---|
| [`logging`](modules/logging.md) | Record who did what in the world, look it up and roll the damage back. |
| [`integrations`](modules/integrations.md) | See which companion plugins Guard found and get a warning when Block Protection menus are not enabled. |
| [`updater`](modules/updater.md) | Learn when a newer Guard version is released; it only tells you and never downloads anything. |
| [`debug`](modules/debug.md) | Check that Guard works: run its built-in health checks. |
| [`database`](modules/database.md) | Choose where Guard keeps its data: the built-in SQLite file or an external MySQL/MariaDB server. |

<!-- zp-groups:end -->
