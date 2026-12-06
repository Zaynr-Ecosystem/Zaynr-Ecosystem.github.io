# Commands

All Zelly's Guard operations run strictly under one command:

- `/zg`

With no arguments, a player opens the user protection hub; the console receives a usage
line. Unknown subcommands return a translated error, player-only subcommands are blocked
from the console, and tab completion only suggests subcommands the sender is allowed
to use.

## Command reference

| Command | Permission | Player only | Description |
|---|---|---|---|
| `/zg` | `zguard.user` | yes | Opens the player hub; console receives usage line |
| `/zg` | `zguard.user` | yes | Opens the player hub when `use-menus` is true (default), prints the help otherwise |
| `/zg menu` | `zguard.user` | yes | Opens the player hub dialog |
| `/zg user` | `zguard.user` | yes | Opens the player hub dialog |
| `/zg admin` | `zguard.admin` | yes | Opens the admin hub with the sections the viewer's tier allows |
| `/zg config` | `zguard.admin` | yes | Opens the interactive global and modular configuration editor (includes colorblind mode). `/zg settings` still works as a shortcut. `/zg config <module>` refuses an unknown module name. |
| `/zg config search <text>` | `zguard.admin` | no | Finds settings by name, key or description and opens the results (the console reads `module.key = value`). Example: `/zg config search cooldown` |
| `/zg config modules`, `enable <module>`, `disable <module>`, `get <module> [setting]`, `set <module> <setting> <value>` | `zguard.admin` | no | Module control without menus, also from the console. Limited by `console_control`: see [Control from the console](configuration.md#control-from-the-console). Example: `zg config disable blacklist` |
| `/zg recommended` | `zguard.admin` | no | `<all\|config\|modules\|<module>> [force]` cascades recommended values (`undo <target>` restores them); rejects `exclude` (Nexus-only) |
| `/zg help` | `zguard.user` | no | Lists every subcommand the sender can use |
| `/zg help <module>` | `zguard.user` | no | Explains a module: what it does, usage and example. Same text as **What is this?** in its menu. Example: `/zg help claims` |
| `/zg reload` | `zguard.admin.owner` | no | Reloads configuration, world profiles, and translations, reporting elapsed time |
| `/zg about` | `zguard.user` | no | About dialog for players; console prints version, tagline and platform. `/zg info` still works as a shortcut |
| `/zg modules` | `zguard.modules` | no | Every module by group (Land & Protection, Combat & PvP, World & Safety, Admin & Tools) with on or off in words and a one-line purpose. Players get a dialog; the console gets chat lines. Also in the main menu (Overview) and the admin menu (Setup) |
| `/zg lang` | `zguard.admin` | no | `<en\|es\|menu>` switches active language or opens language selector dialog |
| `/zg claim` | `zguard.user` | yes | Claims: `menu [claim]`, `wand`, `confirm`, `cancel`, `select`, `list`, `rename`, `borders [claim]`, `locate [claim]`, `flags [claim]`, `flag <flag> <value>`, `members [claim]` (`trustlist`), `trust <player> [level]`, `untrust <player>`, `greeting`, `farewell`, `subdivide`, `blocks [player]`, `transfer <player>`, `abandon [claim]`; `blocks give|take` needs `zguard.admin.t2` |
| `/zg region` | `zguard.user` | no | Region management: `here`, `info [region]`, `list`, `show [region]`, `tp <region>`, `sethome <region>` (`create`, `delete`, `flag` require `zguard.admin.t2`) |
| `/zg stone` | `zguard.user` | yes | Protection stones: `info`, `menu`, `list`, `buy`, `give`, `tier` (no arguments opens the menu) |
| `/zg blockprot [admin]` | `zguard.user` | yes | Opens BlockProt Reloaded user or admin protection menu directly (requires `use_menus: true` in BPR) |
| `/zg pvp` | `zguard.user` | yes | Personal PvP control: `toggle`, `on`, `off`, `status`, `newbie [off]`, `menu` (no args opens PvP menu) |
| `/zg graves` | `zguard.user` | yes | Grave recovery: `info`, `list`, `locate`, `menu` (no args opens graves menu) |
| `/zg blacklist` | `zguard.admin.t1` | no | Block and item blacklist: `menu`, `list`, `add <material>`, `remove <material>` |
| `/zg integrations` | `zguard.admin.t1` | no | Opens integrations menu; console receives detected plugin list |
| `/zg messages delivery` | `zguard.admin` | no | Where players read each message: chat, action bar, title or hidden; no arguments opens the menu |
| `/zg worlds` | `zguard.admin` | no | World profiles: `list`, `enable`, `disable`, `reload`, `info`, `create`, `rename`, `delete`, `set`, `<world> profile`, `<world> flag`; no arguments opens the menu |
| `/zg data` | `zguard.admin.owner` | no | Opens the Privacy and player data menu |
| `/zg data delete <player\|uuid>` | `zguard.admin.owner` | no | Permanently deletes everything Guard stored about one player, online or offline; needs `-y` |
| `/zg data view <player\|uuid>` | `zguard.admin.owner` | no | Prints what Guard stored about one player, online or offline |
| `/zg data export <player\|uuid>` | `zguard.admin.owner` | no | Writes what Guard stored about one player to `data/exports/` |
| `/zg data network` | `zguard.admin.owner` | no | Lists every outgoing network call with its state and switch |
| `/zg data purge` | `zguard.admin.owner` | no | Runs the retention clean-up now and prints how many log files and audit lines it removed |
| `/zg mydata [view\|export]` | `zguard.user` | yes | A player sees or exports what Guard stored about them |
| `/zg log` | `zguard.admin.t1` | no | Action logging: `menu`, `inspect`, `lookup`, `rollback`, `restore`, `apply`, `cancel`; `purge` needs `zguard.admin.t3` |
| `/zg antixray` | `zguard.admin.t1` | no | Anti-xray monitor: `menu`, `reports`, `check <player>`, `reset <player>` |
| `/zg debug` | `zguard.admin.t3` | no | Runs the diagnostics suite |
| `/zg import <griefprevention|worldguard>` | `zguard.admin` | no | Imports GriefPrevention player claims or WorldGuard regions as Guard claims and regions; entries that overlap an existing region are skipped |

## Admin tiers

With `admin_tiers.enabled: false` (the default) `zguard.admin` grants every admin
capability. With it set to `true`, the chain is `zguard.admin.t1` (everyday moderation),
`zguard.admin.t2` (actions on other players and their items), `zguard.admin.t3` (world and
server settings) and `zguard.admin.owner` (reload and owner-tier controls). Each tier also
satisfies the lower ones; `zguard.admin.custom` is declared opt-in (`false`) and is currently reserved/unused (not checked by commands or dialogs).
Every click re-checks its node at click time in Paper dialogs and Bedrock forms.

## Reading usage lines

`<value>` is required, `[value]` is optional and `a|b` means pick one. `/zg help` lists every command you may use with its arguments; hover a line for an example, or run `/zg help <command>` (for example `/zg help claim`, which also explains how to claim land). Every module also answers `help` with its own page: `/zg region help`, `/zg graves help`, `/zg log help` and so on show what the module does, its usage and an example. `/zg claim help` lists every claim subcommand with an example, such as `/zg claim trust Steve build`. Tab completion offers the same commands.

## Command details

### `/zg menu` and `/zg user`

The player hub shows only the modules that are enabled (Regions & Claims, Protection Stones, Graves, Combat & PvP) and the permission-gated Administration button. About, Configuration, Languages, Integrations, Logging, Anti-Xray, Restricted Blocks, Diagnostics and Reload live in the admin hub (`/zg admin`). If Zelly's Nexus opened the menu from the client mod screen, Back on the top screen returns there.

- `/zg menu` - opens the main user protection hub.
- `/zg user` - opens the user protection hub.

### `/zg lang`

- `/zg lang [menu]` - opens the interactive language selection dialog for players (or prints the active language in console).
- `/zg lang <en|es>` - switches the active language directly.
- While `nexus.follow_language` is on and Zelly's Nexus is installed, Guard uses the Nexus language (applied on start and `/zg reload`). Picking a language here turns that setting off, and Guard says so.

### `/zg claim`

Management acts on the claim the player is standing in. Outside a claim, commands that take `[claim]` accept a list number or a claim name (tab completion lists both); without one, a selector opens with each claim's name, coordinates, dimension and size. The owner, players with manage trust and holders of `zguard.bypass` can manage it. Claims show a friendly name, `Claim of <owner> #n` by default.

- `menu [claim]` (or `settings`) - opens the claim settings dialog.
- `wand` (or `create`) - gives the claim wand; right-click two corners, check the preview, then `confirm`. With `wand.remove_after_use` the wand leaves your inventory after confirm or cancel; it cannot be stored in containers, and dropping it removes it.
- `confirm` - creates the previewed claim.
- `cancel` - cancels the wand selection and clears the preview. Sneaking and clicking with the wand does the same.
- `rename <name|reset>` - gives the claim a name; `reset` goes back to the default name.
- `borders [claim]` - draws particle columns at the corners and along the edges, from `borders.below` blocks under you to `borders.above` over you, following you while shown.
- `locate [claim]` - shows a beam at the claim centre up to build height and prints its coordinates, distance and dimension.
- `flags [claim]` - opens the Permissions page of the claim.
- `locks [claim]` - lists the claim's locked blocks and opens their lock menus (needs BlockProt Reloaded).
- `locks open <x> <y> <z> [claim]` - opens the lock menu of the block at those coordinates, the same as clicking its row.
- `locks strangers [claim]` - removes, after a confirmation, the locks of non-members.
- `greeting <text|on|off>` and `farewell <text|on|off>` - message shown when players walk in or out (`&` colours if the server allows them). Example: `/zg claim greeting &aWelcome to my farm`.
- `transfer <player>` - gives the claim to another player, who must have enough claim blocks.
- `abandon [claim]` - abandons a claim you own, after a confirmation.
- `trust <player> [access|container|build|manage]` - sets a member's trust level; without a level it uses `trust.default_level`. Only the owner can grant or change manage.
- `untrust <player>` - removes a member.
- `members [claim]` or `trustlist` - lists members and their levels.
- `subdivide` - switches the wand to subdivision mode; the next two corners inside your claim make a subdivision. Run it again to go back.
- Resize: right-click a corner of your claim with the wand, then the new corner spot.
- `flag <flag> <allow|deny|none>` - sets `pvp`, `mob-spawning`, `fire`, `explosions`, `entry`, `build`, `protected-blocks`, `interact`, `use`, `chest-access`, `item-drop`, `item-pickup` or, on a subdivision, `inherit`.
- `flag <greeting|farewell> <text|none>` - text shown when players walk in or out (`&` colour codes).
- `list` - lists the claims you own.
- `blocks [player]` - shows available, used and total claim blocks; another player's balance needs `zguard.admin.t1`.
- `blocks <give|take> <player> <amount>` - changes bonus claim blocks (`zguard.admin.t2`).

Trust levels add up: access opens doors, gates, buttons and levers; container also opens chests and other containers; build also places and breaks blocks; manage also edits members and flags.

### `/zg region`

- `here` - shows region information for your exact current location.
- `info [region]` - inspects world and priority of a specific region (or current location if omitted).
- `list` - lists regions you own; staff with `zguard.admin.t1` see all server regions.
- `create <name> [radius]` - with a radius, a square around you; without one, your WorldEdit selection (`zguard.admin.t2`).
- `tp <region>` - teleports you to the region's teleport point, or to the top of its centre; needs `access` trust in it or `zguard.admin.t1`.
- `tp`, `show` and `sethome` also accept the name that menus and lists show (`/zg region tp Claim of Steve #1`). A claim appears by its own name or by owner and number, a protection stone by its name or position; internal ids are never shown.
- `show [region]` - draws the region's borders with particles for `visualizer_duration_seconds`.
- `sethome <region>` - sets the teleport point where you stand inside the region; needs `manage` trust or `zguard.admin.t2`.
- `flag <region|__global__[:world]> <flag> <value>` - sets a flag (`zguard.admin.t2`); `__global__` is the whole world you stand in, `__global__:<world>` from the console.

### `/zg stone`

- `info` - shows your protection stone limit.
- `menu` - opens the protection stone management menu.
- `list` - lists the stones with their id, name, area and price.
- `buy <stone>` - buys one stone when it has a price and an economy is installed.
- `give <player> <stone|all> [amount]` - gives 1-640 stone items to an online player (`zguard.admin`; works from the console).
- `tier set <stone> <field> <value>` - changes a stone: `material`, `radius_x`, `radius_y`, `radius_z`, `name`, `lore` (lines separated by `|`), `glow`, `price` or `item_model`; `-` clears a text. Setting `material` on a new name creates the stone (`zguard.admin`).
- `tier delete <stone> confirm` - deletes a stone type (`zguard.admin`).

Example: `/zg stone tier set gold material GOLD_ORE`, then `/zg stone give Alex gold`.

### `/zg pvp`

- `/zg pvp` - opens the combat and PvP toggle menu.
- `/zg pvp toggle` - toggles your personal PvP combat readiness.
- `/zg pvp on` - enables your personal PvP mode.
- `/zg pvp off` - disables your personal PvP mode.
- `/zg pvp status` - displays whether your PvP is currently active.
- `/zg pvp newbie [off]` - shows the minutes of newbie protection left, or ends it with `off`.
- `/zg pvp menu` - opens the combat menu.

### `/zg graves`

- `/zg graves` - opens the interactive graves menu.
- `/zg graves info` - shows your active grave count, the expiration in minutes, the retained XP percentage and whether the compass and hologram are on.
- `/zg graves list` - lists stored grave coordinates.
- `/zg graves locate` - points your compass toward or reports coordinates of your latest grave.
- `/zg graves menu` - opens the graves menu.
- With `teleport.enabled` on, the grave menu offers a teleport to your grave; it needs the `zguard.graves.teleport` permission.

### `/zg blockprot`

Container locks are handled by BlockProt Reloaded.

- `/zg blockprot` - opens the BlockProt Reloaded user protection menu. With BlockProt menus off, a player is told which commands to use (`/bp help`) and an admin how to turn the menus on.
- `/zg blockprot admin` - opens the BlockProt Reloaded administrative panel (`zguard.admin.t1`).

### `/zg blacklist`

- `menu` - opens the blacklist dialog (list, add the item in hand, remove entries).
- `list` - prints the blacklisted materials.
- `add <material>` and `remove <material>` - edit `denied_blocks` in `modules/world/blacklist/config.yml`.
- While the module is off the command answers that the blacklist is turned off.

### `/zg integrations`

- `/zg integrations` - opens the ecosystem integrations menu for players; prints the integration status list in console.

### `/zg messages`

- `/zg messages delivery` opens Admin hub > Message Delivery for players; the console gets the channel of each kind.
- `delivery <kind|message> [chat|actionbar|title|none|default]` shows or changes one channel. Kinds: `denied`, `notice`, `cooldown`, `result`, `error`, `info`. Example: `/zg messages delivery denied chat`.
- `delivery recommended`, `delivery all-chat -y` and `delivery reset -y` apply the bulk actions; `reset` only removes single message choices.
- `delivery throttle <ms>` and `delivery title <fade_in|stay|fade_out> <ticks>` set the repeat limit and the title times.

### `/zg worlds`

- `/zg worlds` opens Admin hub > Worlds for players; the console gets the module state and the profile list.
- `enable`, `disable` and `reload` act on the whole module at once.
- `create <profile> [world]`, `rename <profile> <new>`, `delete <profile> -y` and `info <profile|world>` manage profiles.
- `set <profile> <key> <value>` changes one rule; the keys are listed on the [Worlds page](modules/worlds.md). Type `-` to clear a text, number or choice.
- `<world> profile <profile|none>` assigns a profile; `<world> flag <key> <value>` changes a rule of that world's profile. Example: `/zg worlds world_nether flag pvp false`.

### `/zg log`

- `/zg log` or `menu` opens the logging dialog for players.
- `inspect [on|off]` - toggles the inspector; click a block to see its history (players only).
- `lookup <filters>` - searches the log. Filters: `u:<player>` or `u:#<source>`, `t:<time>` (`30s`, `10m`, `2h`, `3d`, `1w`), `r:<radius>` around you, `a:<action>`, `p:<page>`.
- `rollback <filters>` - undoes matching block changes and container transactions, newest first.
- `restore <filters>` - reapplies changes that were rolled back.
- Add `#preview` to `rollback` or `restore` to see the result as fake blocks only you can see, then `apply` or `cancel`.
- `purge t:<time>` - deletes entries older than the given time (`zguard.admin.t3`).
- Actions: `break`, `place`, `container-add`, `container-remove`, `chat`, `command`, `kill`, `sign`. Commands in `track.command_redact` are stored as `<redacted>`.
- While the module is off every subcommand answers that logging is turned off.

### `/zg antixray`

- `menu` - opens the anti-xray dialog with the current report.
- `reports` - lists the players with the highest ore vein to stone ratio in the current window.
- `check <player>` - shows one player's veins, stone mined and score.
- `reset <player>` - clears that player's statistics.

### `/zg data`

- `/zg data delete <player|uuid>` explains what will be removed; add `-y` to do it. It also works for offline players. Menu: Admin hub > Privacy and player data > Delete player data (red, last, with a confirmation). `view`, `export`, `network` and `purge` are described in [Player data and privacy](privacy.md).
- Removed: claims and protection stones where the player is the only owner (with their subclaims), their ownership and trust in every other region, claim blocks and claim name, logged actions (by UUID or name), graves with the items inside, anti-xray statistics, queued lock transfers and their PvP switches (stored switches only if the player is online).
- Not removed: BlockProt Reloaded locks (use BlockProt Reloaded), the server's own player files and logs, Guard's `logs/` and `backups/` folders (they expire by `logs.keep_days`, `privacy.audit_days` and `backups.keep`), and the player's name inside other players' logged chat or commands.
- Each deletion is recorded in `logs/data-deletions.log` with the date, who ran it and the UUID.
- If the name is unknown, use the UUID.

### `/zg debug`

- `/zg debug` - runs every diagnostic group.
- `/zg debug <group>` - runs a single group.
- `/zg debug run [group]` - runs all groups, or one group.

Menu checks run with a simulated player, so the result is the same with or without players online.

The diagnostics suite covers core, environment, configuration, localization, storage,
persistence, listeners, commands and permissions, the user interface, utilities, player
simulation, and one group per feature subsystem.

## Replies you may see

A command you may not use answers `[ZG] No permission. Ask an admin, or use /zg help.` Denials and waits (such as the PvP toggle cooldown) appear on the **action bar**, above the hotbar. To move them to chat: `/zg messages delivery denied chat` and `/zg messages delivery cooldown chat`.

## Permissions

| Node | Default | Inherits |
|---|---|---|
| `zguard.user` | everyone | - |
| `zguard.admin.t1` | operators | `zguard.user` |
| `zguard.admin.t2` | operators | `zguard.admin.t1` |
| `zguard.admin.t3` | operators | `zguard.admin.t2` |
| `zguard.admin.owner` | operators | `zguard.admin.t3` |
| `zguard.admin.custom` | nobody | `zguard.user` |
| `zguard.bypass` | operators | `zguard.user` |

The admin tiers inherit downward: tier 2 includes tier 1, tier 3 includes tier 2, and the
owner tier includes tier 3. `zguard.bypass` skips region protection checks, protection
stone ownership checks, and the build/interact checks exposed to other plugins.
