# Zelly's Guard - Full Module Configuration Reference

Auto-generated from `modules/<group>/<module>/config.yml` (14 modules, 202 keys). Every module switch (`enabled`) requires a full server restart; runtime values can be reviewed in `/zg config` / `/zg reload`.

---

## `modules/world/antixray/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg antixray`, `/zg config`, `/zg reload` |
| `alert_staff` | `boolean` | `true` | Alert staff upon suspicious mining patterns | `/zg antixray`, `/zg config`, `/zg reload` |
| `suspicion_threshold` | `integer` | `10` | Ore-mining rate threshold | `/zg antixray`, `/zg config`, `/zg reload` |
| `min_veins` | `integer` | `3` | Separate ore veins needed in the window before an alert | `/zg antixray`, `/zg config`, `/zg reload` |
| `window_minutes` | `integer` | `30` | Minutes of the window comparing ores with stone mined | `/zg antixray`, `/zg config`, `/zg reload` |
| `tracked_ores` | `list` | `[DIAMOND_ORE, DEEPSLATE_DIAMOND_ORE, EMERALD_ORE, DEEPSLATE_EMERALD_ORE, ANCIENT_DEBRIS]` | Ores watched by the anti X-ray | `/zg antixray`, `/zg config`, `/zg reload` |

## `modules/world/blacklist/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg blacklist`, `/zg config`, `/zg reload` |
| `notify_admins` | `boolean` | `true` | Notify admins on blocked item/block actions | `/zg blacklist`, `/zg config`, `/zg reload` |
| `denied_blocks` | `list` | `[]` | List of restricted material names | `/zg blacklist`, `/zg config`, `/zg reload` |

## `modules/land/claims/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `tool_material` | `string` | `GOLDEN_SHOVEL` | Material of the claim creation wand | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `selection_corner_particle` | `string` | `HAPPY_VILLAGER` | Particle displayed at selected corners | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `expiration_days` | `integer` | `0` | Days offline after which a claim expires; 0 never | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.enabled` | `boolean` | `true` | Limits claim size with claim blocks | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.starting` | `integer` | `150` | Claim blocks a new player starts with | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.per_hour` | `integer` | `100` | Claim blocks earned per hour played | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `blocks.max_accrued` | `integer` | `20000` | Most claim blocks that can be earned by playing | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `trust.default_level` | `string` | `BUILD` | Trust level granted when none is given | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.enabled` | `boolean` | `true` | Shows claims on supported web maps | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.label` | `string` | `Claims` | Name of the claim layer on the map | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `map_markers.color` | `string` | `#F2D16B` | Claim colour on the map (#RRGGBB) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `wand.remove_after_use` | `boolean` | `true` | Removes the claim wand after confirming or cancelling the selection | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `wand.selection_action_bar` | `boolean` | `true` | Shows the selection size above the hotbar | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `names.max_length` | `integer` | `32` | Maximum characters of a claim name | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.duration_seconds` | `integer` | `15` | Seconds claim borders stay visible | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.below` | `integer` | `5` | Blocks the border reaches below the player | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.above` | `integer` | `10` | Blocks the border reaches above the player | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.particle` | `string` | `END_ROD` | Particle used to draw the border | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.step` | `integer` | `2` | Spacing in blocks between border particles | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `borders.refresh_ticks` | `integer` | `10` | Ticks between border redraws (20 = 1 s) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.duration_seconds` | `integer` | `20` | Seconds the claim locate marker lasts | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.particle` | `string` | `END_ROD` | Particle of the locate marker | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.step` | `integer` | `2` | Spacing in blocks between marker particles | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.refresh_ticks` | `integer` | `10` | Ticks between marker redraws (20 = 1 s) | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `locate.corners` | `boolean` | `false` | Also marks the claim corners when locating it | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.enabled` | `boolean` | `true` | Allows welcome and farewell messages on claims | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.max_length` | `integer` | `64` | Maximum characters of a greeting | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.allow_colors` | `boolean` | `true` | Allows colours in greetings | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `greetings.cooldown_seconds` | `integer` | `3` | Seconds between two greetings to the same player | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.use_blockprot_lockables` | `boolean` | `true` | Visitors cannot place or lock anything BlockProt Reloaded can lock | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.use_blockprot_entities` | `boolean` | `true` | Visitors cannot place armor stands and item frames BlockProt Reloaded can protect | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.materials` | `list` | `[SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST]` | Extra protected materials, from any plugin | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.groups` | `list` | `[shulker_boxes, containers]` | Block groups; `containers` is every block with an inventory | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.plugin_hooks` | `boolean` | `true` | Let other plugins deny a visitor's block through `GuardProtectedBlockEvent` | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `protected_blocks.notice_cooldown_seconds` | `integer` | `3` | Seconds between two denial notices | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.enabled` | `boolean` | `true` | Locks follow claim trust and the claim menu lists them | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.bind_member_locks` | `boolean` | `false` | A lock made by a member with `build` or more belongs to the owner | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.on_abandon` | `string` | `keep` | `keep` or `unlock` the owner's locks when a claim is abandoned, expires or is deleted | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.count_cache_seconds` | `integer` | `30` | Seconds a claim's lock count is reused | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.locks_per_page` | `integer` | `8` | Rows per page of the claim locks menu | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `block_locks.queue_unloaded` | `boolean` | `true` | Lock changes in unloaded areas wait and run when the area loads | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.build` | `boolean` | `true` | Block visitors from placing and breaking blocks in claims without their own setting. Members follow their trust level. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.protected_blocks` | `boolean` | `true` | Visitors cannot place or lock protected blocks until the claim owner changes the flag | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.interact` | `boolean` | `true` | Block visitors from using doors, buttons and levers. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.use` | `boolean` | `true` | Block visitors from using blocks that are not containers. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.chest_access` | `boolean` | `true` | Block visitors from opening chests, barrels and other containers. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.pvp` | `boolean` | `true` | Stop players from hurting each other inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.explosions` | `boolean` | `true` | TNT, creepers and other explosions break no blocks and hurt no one inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.fire` | `boolean` | `true` | Fire does not spread or burn blocks inside claims. Members can still light fire. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.mob_griefing` | `boolean` | `true` | Endermen, ravagers, withers and other hostile mobs cannot change blocks inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.mob_spawning` | `boolean` | `false` | Hostile mobs do not spawn naturally inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.entry` | `boolean` | `false` | Visitors cannot walk into claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.item_drop` | `boolean` | `false` | Visitors cannot drop items inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |
| `default_protection.item_pickup` | `boolean` | `false` | Visitors cannot pick up items inside claims. | `/zg claim`, `/zg user`, `/zg config`, `/zg recommended claims` |

## `modules/combat-pvp/combat/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg pvp`, Combat Dialog, `/zg config` |
| `tag_duration_seconds` | `integer` | `15` | Combat tag duration after dealing or receiving damage | `/zg pvp`, Combat Dialog, `/zg config` |
| `disable_elytra` | `boolean` | `true` | Prevent elytra flight while tagged | `/zg pvp`, Combat Dialog, `/zg config` |
| `punish_disconnect` | `boolean` | `true` | Punish combat disconnects | `/zg pvp`, Combat Dialog, `/zg config` |
| `punish_action` | `string` | `WARN` | Action on combat disconnect: `WARN`, `KILL`, `DROP_INVENTORY`, `DROP_ALL`, `COMMANDS` or `NONE` ([details](../guard/modules/combat.md)) | `/zg pvp`, Combat Dialog, `/zg config` |
| `punish_commands` | `list` | `[]` | Console commands for `COMMANDS`; `<player>` is replaced with the player name | `/zg pvp`, Combat Dialog, `/zg config` |
| `actionbar_timer` | `boolean` | `true` | Display combat timer in action bar | `/zg pvp`, Combat Dialog, `/zg config` |
| `blocked_commands` | `list` | `[spawn, home, homes, warp, tpa, tpaccept, tpahere, tp, back, rtp, wild, ec, enderchest]` | Commands that cannot be used during combat | `/zg pvp`, Combat Dialog, `/zg config` |

## `modules/admin/database/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `storage.type` | `string` | `sqlite` | `sqlite` or `mysql` | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.sqlite.file` | `string` | `guard.db` | SQLite file name | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.host` | `string` | `localhost` | MySQL host | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.port` | `integer` | `3306` | MySQL port | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.database` | `string` | `guard` | MySQL database | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.user` | `string` | `guard` | MySQL user | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.password` | `string` | `""` | MySQL password | `/zg config`, `/zg reload` (storage restart required for backend change) |
| `storage.mysql.pool_size` | `integer` | `10` | MySQL pool size | `/zg config`, `/zg reload` (storage restart required for backend change) |

## `modules/admin/debug/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for diagnostics; requires a server restart | `/zg debug`, `/zg config` |

## `modules/land/graves/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg graves`, Graves Dialog, `/zg config` |
| `expiration_minutes` | `integer` | `60` | Minutes before an unopened grave breaks and drops its items and experience on the ground; `0` never | `/zg graves`, Graves Dialog, `/zg config` |
| `retain_xp_percent` | `integer` | `80` | Percentage of experience preserved in the grave | `/zg graves`, Graves Dialog, `/zg config` |
| `give_compass` | `boolean` | `true` | Give player a compass pointing to their grave | `/zg graves`, Graves Dialog, `/zg config` |
| `hologram` | `boolean` | `true` | Floating text above the grave with the owner's name | `/zg graves`, Graves Dialog, `/zg config` |
| `block.enabled` | `boolean` | `true` | Place a real grave block where the player died. | `/zg graves`, Graves Dialog, `/zg config` |
| `block.material` | `string` | `PLAYER_HEAD` | Block on top of the grave. Default: a player head. | `/zg graves`, Graves Dialog, `/zg config` |
| `block.base` | `string` | `MOSSY_COBBLESTONE` | Block under the grave block. Leave empty for no base. | `/zg graves`, Graves Dialog, `/zg config` |
| `compass_menu.enabled` | `boolean` | `true` | Sneak and right-click with the grave compass to open the grave menu. | `/zg graves`, Graves Dialog, `/zg config` |
| `path.enabled` | `boolean` | `true` | Offer a particle trail to the grave in the grave menu. | `/zg graves`, Graves Dialog, `/zg config` |
| `path.duration_seconds` | `integer` | `10` | How long the trail stays visible. Unit is seconds. | `/zg graves`, Graves Dialog, `/zg config` |
| `path.particle` | `string` | `END_ROD` | Particle used to draw the trail. | `/zg graves`, Graves Dialog, `/zg config` |
| `path.length_blocks` | `integer` | `48` | Longest stretch of trail drawn in front of the player. Unit is blocks. | `/zg graves`, Graves Dialog, `/zg config` |
| `teleport.enabled` | `boolean` | `false` | Offer teleporting to the grave. Players need zguard.graves.teleport. | `/zg graves`, Graves Dialog, `/zg config` |
| `teleport.cost_levels` | `integer` | `0` | Experience levels a teleport costs. | `/zg graves`, Graves Dialog, `/zg config` |
| `teleport.cooldown_seconds` | `integer` | `300` | Time before the same player can teleport to a grave again. Unit is seconds. | `/zg graves`, Graves Dialog, `/zg config` |

## `modules/admin/integrations/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for ecosystem integrations; requires a server restart | `/zg integrations`, `/zg config` |

## `modules/admin/logging/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `retention_days` | `integer` | `30` | Days to retain logged actions in database | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `queue_batch_size` | `integer` | `100` | In-memory action buffer flush size | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `rollback_limit` | `integer` | `5000` | Most changes a single rollback can undo | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.containers` | `boolean` | `true` | Logs changes to chests and containers | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.chat` | `boolean` | `true` | Logs chat | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.commands` | `boolean` | `true` | Logs commands used | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.kills` | `boolean` | `true` | Logs players and mobs killed by players | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.signs` | `boolean` | `true` | Logs sign texts | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.fire` | `boolean` | `true` | Logs fire damage | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.explosions` | `boolean` | `true` | Logs explosion damage | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.liquids` | `boolean` | `true` | Logs liquid placement and flow | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.mobs` | `boolean` | `true` | Logs blocks changed by mobs | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |
| `track.command_redact` | `list` | `[login, l, register, reg, changepassword, changepass, unregister, totp, 2fa, msg, tell, w, whisper, m, t, pm, dm, r, reply, mail]` | Commands whose arguments are stored redacted (passwords and private messages) | `/zg log` (`lookup`/`inspect`/`rollback`), `/zg config` |

## `modules/combat-pvp/pvp/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg pvp`, Combat Dialog, `/zg config` |
| `default_enabled` | `boolean` | `true` | Default PvP state for new players | `/zg pvp`, Combat Dialog, `/zg config` |
| `toggle_cooldown_seconds` | `integer` | `30` | Cooldown period between `/zg pvp` toggles | `/zg pvp`, Combat Dialog, `/zg config` |
| `newbie_protection_minutes` | `integer` | `0` | Minutes after first join with no PvP either way; 0 turns it off | `/zg pvp`, Combat Dialog, `/zg config` |

## `modules/land/regions/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg region`, `/zg config` |
| `max_per_player` | `integer` | `3` | Maximum regions or claims per player | `/zg region`, `/zg config` |
| `min_size` | `integer` | `4` | Minimum claim size in X and Z | `/zg region`, `/zg config` |
| `max_size` | `integer` | `500` | Maximum claim size in X and Z | `/zg region`, `/zg config` |
| `default_auto_expand_vertical` | `boolean` | `true` | Expand claims from bedrock to sky | `/zg region`, `/zg config` |
| `entry_titles` | `boolean` | `false` | Titles on region enter and leave | `/zg region`, `/zg config` |
| `visualizer_duration_seconds` | `integer` | `15` | Boundary particle duration | `/zg region`, `/zg config` |
| `visualizer_particle` | `string` | `FLAME` | Boundary particle type | `/zg region`, `/zg config` |

## `modules/land/stones/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart | `/zg stone`, `/zg config` |
| `config_version` | `integer` | `2` | Internal file version; do not change it | `/zg stone`, `/zg config` |
| `require_tag` | `boolean` | `true` | Only tagged stone items create an area | `/zg stone`, `/zg config` |
| `drop_on_break` | `boolean` | `true` | Breaking a stone returns its item | `/zg stone`, `/zg config` |
| `max_per_player` | `integer` | `5` | Stones per player | `/zg stone`, `/zg config` |
| `tiers.small.material` | `string` | `COAL_ORE` | Block placed as this stone tier | `/zg stone`, `/zg config` |
| `tiers.small.radius` | `list` | `[10, 10, 10]` | Protected area radius in blocks (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.small.name` | `string` | `""` | Name of the stone item; empty uses the language name | `/zg stone`, `/zg config` |
| `tiers.small.lore` | `list` | `[]` | Lore of the stone item | `/zg stone`, `/zg config` |
| `tiers.small.glow` | `boolean` | `true` | Makes the stone item glint | `/zg stone`, `/zg config` |
| `tiers.small.price` | `integer` | `0` | Stone price in the server economy; 0 is free | `/zg stone`, `/zg config` |
| `tiers.medium.material` | `string` | `IRON_ORE` | Block placed as this stone tier | `/zg stone`, `/zg config` |
| `tiers.medium.radius` | `list` | `[20, 20, 20]` | Protected area radius in blocks (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.medium.name` | `string` | `""` | Name of the stone item; empty uses the language name | `/zg stone`, `/zg config` |
| `tiers.medium.lore` | `list` | `[]` | Lore of the stone item | `/zg stone`, `/zg config` |
| `tiers.medium.glow` | `boolean` | `true` | Makes the stone item glint | `/zg stone`, `/zg config` |
| `tiers.medium.price` | `integer` | `0` | Stone price in the server economy; 0 is free | `/zg stone`, `/zg config` |
| `tiers.large.material` | `string` | `DIAMOND_ORE` | Block placed as this stone tier | `/zg stone`, `/zg config` |
| `tiers.large.radius` | `list` | `[40, 40, 40]` | Protected area radius in blocks (X, Y, Z) | `/zg stone`, `/zg config` |
| `tiers.large.name` | `string` | `""` | Name of the stone item; empty uses the language name | `/zg stone`, `/zg config` |
| `tiers.large.lore` | `list` | `[]` | Lore of the stone item | `/zg stone`, `/zg config` |
| `tiers.large.glow` | `boolean` | `true` | Makes the stone item glint | `/zg stone`, `/zg config` |
| `tiers.large.price` | `integer` | `0` | Stone price in the server economy; 0 is free | `/zg stone`, `/zg config` |

## `modules/admin/updater/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch for version update checks; requires a server restart | `/zg config`, `/zg reload` |
| `check_on_start` | `boolean` | `true` | Looks for a newer version shortly after the server starts | `/zg config`, `/zg reload` |
| `check_interval_hours` | `integer` | `24` | Hours between later checks; 0 checks only on start | `/zg config`, `/zg reload` |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Guard` | GitHub repository (owner/name) whose release tags are compared | `/zg config`, `/zg reload` |
| `notify_admins` | `boolean` | `true` | Tells players with zguard.admin on join when a newer version exists | `/zg config`, `/zg reload` |

## `modules/world/worlds/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `config-version` | `integer` | `2` | World profile schema version | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `enabled` | `boolean` | `true` | Master toggle for world profile service | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.enabled` | `boolean` | `true` | Whether the profile applies | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.world` | `string` | `world_pvp` | World the profile applies to | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.alias` | `string` | `PvP` | Display name, used by Zelly's Nexus | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.pvp` | `boolean` | `true` | PvP between players (PvP module) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.claims.enabled` | `boolean` | `true` | Claims can be created | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.claims.max-claims` | `integer` | `4` | Claims per player; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.claims.max-size` | `integer` | `64` | Largest claim side in blocks; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.keep-inventory` | `boolean` | `false` | Keep items and experience on death (Graves module) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.allow-pranks` | `boolean` | `true` | Pranks allowed (Guard and Zelly's Nexus) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.explosions` | `boolean` | `true` | `false`: explosions destroy no blocks, paintings or item frames | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.mob-spawning` | `boolean` | `true` | `false`: no natural mob spawning | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.game-mode` | `string` | `""` | Mode set on entering, except with `zguard.bypass`; empty changes nothing | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.respawn-world` | `string` | `""` | World where players who die here respawn (bed and anchor win) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.spawn.x` | `string` | `""` | Respawn point X; needs X, Y and Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.spawn.y` | `string` | `""` | Respawn point Y | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.spawn.z` | `string` | `""` | Respawn point Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.spawn.yaw` | `integer` | `0` | Direction faced, degrees | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.spawn.pitch` | `integer` | `0` | Look angle, degrees | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.border.size` | `string` | `""` | World border width in blocks; empty leaves the border | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.border.center-x` | `integer` | `0` | Border centre X | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.border.center-z` | `integer` | `0` | Border centre Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.blockprot-reloaded.enabled` | `boolean` | `true` | Players may lock blocks (BlockProt Reloaded) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.pvp.blockprot-reloaded.max-locks` | `integer` | `0` | Block locks per player in this world; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.enabled` | `boolean` | `true` | Whether the profile applies | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.world` | `string` | `world_peaceful` | World the profile applies to | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.alias` | `string` | `Peaceful` | Display name, used by Zelly's Nexus | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.pvp` | `boolean` | `false` | PvP between players (PvP module) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.claims.enabled` | `boolean` | `true` | Claims can be created | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.claims.max-claims` | `integer` | `8` | Claims per player; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.claims.max-size` | `integer` | `64` | Largest claim side in blocks; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.keep-inventory` | `boolean` | `true` | Keep items and experience on death (Graves module) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.allow-pranks` | `boolean` | `false` | Pranks allowed (Guard and Zelly's Nexus) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.explosions` | `boolean` | `true` | `false`: explosions destroy no blocks, paintings or item frames | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.mob-spawning` | `boolean` | `true` | `false`: no natural mob spawning | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.difficulty` | `string` | `""` | `PEACEFUL`, `EASY`, `NORMAL`, `HARD`; empty leaves the world as it is | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.game-mode` | `string` | `""` | Mode set on entering, except with `zguard.bypass`; empty changes nothing | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.respawn-world` | `string` | `""` | World where players who die here respawn (bed and anchor win) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.spawn.x` | `string` | `""` | Respawn point X; needs X, Y and Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.spawn.y` | `string` | `""` | Respawn point Y | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.spawn.z` | `string` | `""` | Respawn point Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.spawn.yaw` | `integer` | `0` | Direction faced, degrees | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.spawn.pitch` | `integer` | `0` | Look angle, degrees | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.border.size` | `string` | `""` | World border width in blocks; empty leaves the border | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.border.center-x` | `integer` | `0` | Border centre X | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.border.center-z` | `integer` | `0` | Border centre Z | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.blockprot-reloaded.enabled` | `boolean` | `true` | Players may lock blocks (BlockProt Reloaded) | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
| `worlds.peaceful.blockprot-reloaded.max-locks` | `integer` | `0` | Block locks per player in this world; `0` no limit | Edited in `modules/world/worlds/config.yml` + `/zg reload` (also exposed via `/zg config`) |
