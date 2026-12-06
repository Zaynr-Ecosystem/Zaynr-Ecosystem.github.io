---
title: Claims
zp_module: claims
zp_plugin: guard
zp_group: "Land & Protection"
zp_enabled: "true"
zp_file: modules/land/claims/config.yml
zp_where: "/zg config claims"
---

# Claims

## What it does

<div class="zp-quick" markdown="1">

Let players claim and protect land with a golden shovel or commands, and share it with trusted players.

Golden-shovel and command-based player land claiming with minimum/maximum size bounds, bedrock-to-sky expansion, corner gold-block highlights, trust management, and per-claim flags.

</div>

## Permissions

`zguard.user` (everyone), `zguard.bypass` (operators)

## Commands

`/zg claim <wand|create [radius]|abandon|trust <player>|untrust <player>|flag ...|list>`

## Menus and dialogs

Managed through Player Protection Hub (`/zg user`), claim management screens, Floodgate forms, and the client mod `K` -> Protection tab.

<figure class="zp-shot" markdown="1">

![Claim selector when the player has several claims](../../assets/images/shots/en/g-claim-selector.png)

<figcaption>Claim selector when the player has several claims</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Claim settings dialog in two columns](../../assets/images/shots/en/g-claim-settings.png)

<figcaption>Claim settings dialog in two columns</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Claim members and access](../../assets/images/shots/en/g-members.png)

<figcaption>Claim members and access</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Claim permissions grouped by building, damage and visitors](../../assets/images/shots/en/g-permissions.png)

<figcaption>Claim permissions grouped by building, damage and visitors</figcaption>

</figure>

## Claim screens

- `/zg claim menu` and every claim command without a claim name (`members`, `flags`, `locks`, `borders`, `locate`, `rename`, `transfer`, `abandon`) use the claim you stand in, or the one you chose with `/zg claim select`. Only when there is neither, a selector opens: it lists each claim with its name, dimension, corner coordinates and size, ten per page by default (`dialog.page_size`), and marks the one you stand in. Give a claim name or number to skip it.
- Claim settings are grouped in two columns under headers: Overview (borders, locate, change claim), People and access (members, add member, permissions, locks), Edit and tools, then admin options, and a Danger zone with Abandon last, in red and behind a confirmation.
- Permissions are grouped as Building and use, Damage and combat, and Visitors and items.
- The last button of every screen is **Back** when the screen was opened from another screen (it returns there, keeping the page) and **Close** on a top-level screen. There is no Home button.
- Names, greetings and farewells are checked for e-mail addresses and phone numbers before they are saved (`privacy.pii.mode`: `block`, `mask` or `off`), also when typed as a command.

## Options

Every option is changed in game with `/zg config claims` (the module's configuration dialog) or by editing `modules/land/claims/config.yml` and running `/zg reload`. `/zg config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; requires a restart |
| `tool_material` | `string` | `GOLDEN_SHOVEL` | Material of the claim creation wand |
| `selection_corner_particle` | `string` | `HAPPY_VILLAGER` | Particle displayed at selected corners |
| `expiration_days` | `integer` | `0` | Days offline after which a claim expires; 0 never |
| `blocks.enabled` | `boolean` | `true` | Limits claim size with claim blocks |
| `blocks.starting` | `integer` | `150` | Claim blocks a new player starts with |
| `blocks.per_hour` | `integer` | `100` | Claim blocks earned per hour played |
| `blocks.max_accrued` | `integer` | `20000` | Most claim blocks that can be earned by playing |
| `trust.default_level` | `string` | `BUILD` | Trust level granted when none is given |
| `map_markers.enabled` | `boolean` | `true` | Shows claims on supported web maps |
| `map_markers.label` | `string` | `Claims` | Name of the claim layer on the map |
| `map_markers.color` | `string` | `#F2D16B` | Claim colour on the map (#RRGGBB) |
| `wand.remove_after_use` | `boolean` | `true` | Removes the claim wand after confirming or cancelling the selection |
| `wand.selection_action_bar` | `boolean` | `true` | Shows the selection size above the hotbar |
| `names.max_length` | `integer` | `32` | Maximum characters of a claim name |
| `borders.duration_seconds` | `integer` | `15` | Seconds claim borders stay visible |
| `borders.below` | `integer` | `5` | Blocks the border reaches below the player |
| `borders.above` | `integer` | `10` | Blocks the border reaches above the player |
| `borders.particle` | `string` | `END_ROD` | Particle used to draw the border |
| `borders.step` | `integer` | `2` | Spacing in blocks between border particles |
| `borders.refresh_ticks` | `integer` | `10` | Ticks between border redraws (20 = 1 s) |
| `locate.duration_seconds` | `integer` | `20` | Seconds the claim locate marker lasts |
| `locate.particle` | `string` | `END_ROD` | Particle of the locate marker |
| `locate.step` | `integer` | `2` | Spacing in blocks between marker particles |
| `locate.refresh_ticks` | `integer` | `10` | Ticks between marker redraws (20 = 1 s) |
| `locate.corners` | `boolean` | `false` | Also marks the claim corners when locating it |
| `greetings.enabled` | `boolean` | `true` | Allows welcome and farewell messages on claims |
| `greetings.max_length` | `integer` | `64` | Maximum characters of a greeting |
| `greetings.allow_colors` | `boolean` | `true` | Allows colours in greetings |
| `greetings.cooldown_seconds` | `integer` | `3` | Seconds between two greetings to the same player |
| `protected_blocks.use_blockprot_lockables` | `boolean` | `true` | Visitors cannot place or lock anything BlockProt Reloaded can lock |
| `protected_blocks.use_blockprot_entities` | `boolean` | `true` | Visitors cannot place armor stands and item frames BlockProt Reloaded can protect |
| `protected_blocks.materials` | `list` | `[SPAWNER, BEACON, CONDUIT, RESPAWN_ANCHOR, ENDER_CHEST]` | Extra protected materials, from any plugin |
| `protected_blocks.groups` | `list` | `[shulker_boxes, containers]` | Block groups; `containers` is every block with an inventory |
| `protected_blocks.plugin_hooks` | `boolean` | `true` | Let other plugins deny a visitor's block through `GuardProtectedBlockEvent` |
| `protected_blocks.notice_cooldown_seconds` | `integer` | `3` | Seconds between two denial notices |
| `block_locks.enabled` | `boolean` | `true` | Locks follow claim trust and the claim menu lists them |
| `block_locks.bind_member_locks` | `boolean` | `false` | A lock made by a member with `build` or more belongs to the owner |
| `block_locks.on_abandon` | `string` | `keep` | `keep` or `unlock` the owner's locks when a claim is abandoned, expires or is deleted |
| `block_locks.count_cache_seconds` | `integer` | `30` | Seconds a claim's lock count is reused |
| `block_locks.locks_per_page` | `integer` | `8` | Rows per page of the claim locks menu |
| `block_locks.queue_unloaded` | `boolean` | `true` | Lock changes in unloaded areas wait and run when the area loads |
| `default_protection.build` | `boolean` | `true` | Block visitors from placing and breaking blocks in claims without their own setting. Members follow their trust level. |
| `default_protection.protected_blocks` | `boolean` | `true` | Visitors cannot place or lock protected blocks until the claim owner changes the flag |
| `default_protection.interact` | `boolean` | `true` | Block visitors from using doors, buttons and levers. |
| `default_protection.use` | `boolean` | `true` | Block visitors from using blocks that are not containers. |
| `default_protection.chest_access` | `boolean` | `true` | Block visitors from opening chests, barrels and other containers. |
| `default_protection.pvp` | `boolean` | `true` | Stop players from hurting each other inside claims. |
| `default_protection.explosions` | `boolean` | `true` | TNT, creepers and other explosions break no blocks and hurt no one inside claims. |
| `default_protection.fire` | `boolean` | `true` | Fire does not spread or burn blocks inside claims. Members can still light fire. |
| `default_protection.mob_griefing` | `boolean` | `true` | Endermen, ravagers, withers and other hostile mobs cannot change blocks inside claims. |
| `default_protection.mob_spawning` | `boolean` | `false` | Hostile mobs do not spawn naturally inside claims. |
| `default_protection.entry` | `boolean` | `false` | Visitors cannot walk into claims. |
| `default_protection.item_drop` | `boolean` | `false` | Visitors cannot drop items inside claims. |
| `default_protection.item_pickup` | `boolean` | `false` | Visitors cannot pick up items inside claims. |

## Where data is kept

`modules/land/claims/config.yml`, regions stored in `guard.db`

## Limits and verification

Player-only command; corners must be in the same world and non-overlapping. Per-world claim caps also respect `modules/world/worlds/config.yml` profiles when active. Corner feedback is a temporary gold block plus a burst of the particle set in `selection_corner_particle`.

## See also

- Group: **Land & Protection** ([regions](regions.md), [stones](stones.md), [graves](graves.md))
- [Config reference](../../reference/guard.md)
