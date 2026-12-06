# Player data and privacy

What BlockProt Reloaded keeps about a player, how long it is kept, which connections leave the server and how to view, export or delete your own data.
BlockProt Reloaded runs on a server that someone else may operate. The **server operator** decides what is collected and for how long, and is the person to contact about your data. The author of BlockProt Reloaded receives no player data from your server.

## What is stored

| Data | Where |
|---|---|
| Owner and friend UUIDs of protected blocks and entities | block and entity data (NBT) in the world; an optional MySQL index |
| Player UUID and name cache | `plugins/BlockProtReloaded/data/usercache.sqlite` |
| Access audit: player UUID and name, world, position, action, time | `plugins/BlockProtReloaded/data/audit.sqlite` |
| Session logs and backups | `logs/` and `backups/` in the plugin folder |

BlockProt Reloaded has no field for IP addresses, email addresses or passwords in these stores.

## Outside services

`/bp network` lists every call below with its current state, and the same list is printed in the console at every start. Each call has its own off switch in `config.yml` and in `/bp admin` > Config > Notifications.

| Call | Host | What it receives | Switch |
|---|---|---|---|
| Update check | `api.github.com` | the plugin version; no player data | `check_for_updates` |
| Usage statistics (bStats, plugin `31548`) | `bstats.org` | server software and version, Java, operating system, player count and these plugin charts: language, interface mode, integrations, feature usage, lockable block profile, storage backend, protection scale (a range such as 51-250 protected blocks, never a count or a location), whether the recommended setup was applied, Bedrock support, dialog support, build channel | `metrics_enabled` (restart needed) |
| Head skins | `playerdb.co`, `sessionserver.mojang.com`, `api.geysermc.org` | a player name, UUID or Bedrock XUID | `skin_lookups` |
| MySQL index (optional) | `mysql.host` | protection index rows, only to the database you configure | `mysql.enabled` |

The shared bStats file `plugins/bStats/config.yml` (`enabled: false`) turns bStats off for every plugin on the server as well.

## Retention and deletion

| Data | How long | Setting |
|---|---|---|
| Access audit lines (`data/audit.sqlite`) | 365 days, checked at start and every day; the oldest rows also go when the table reaches 50,000 rows | `audit_retention_days` (`0` keeps every line) |
| Session log files (`logs/`) | 30 days, checked at start and every day | `log_retention_days` (`0` keeps every file) |
| Protected blocks and friends | until the owner unlocks them, or `inactivity_cleanup_days` removes the protections of inactive players (off by default) | `inactivity_cleanup_days` |
| Player name cache (`data/usercache.sqlite`) | has no date, so it is not expired; an admin can delete one player's entry | `/bp mydata delete <player> confirm` |

All retention settings are in `/bp admin` > Config > Maintenance, in dialogs and Bedrock forms.

## My data

Each command has a menu entry (button **My data** in the user menu, dialogs and Bedrock forms).

| Command | What it does |
|---|---|
| `/bp mydata` | Shows what is stored about you: protected blocks, access log lines and saved settings |
| `/bp mydata export` | Writes a copy to `plugins/BlockProtReloaded/data/exports/<uuid>-<time>.yml`. The file holds only your own data and never a password or an address, because BlockProt Reloaded stores neither. Switch `mydata_export_enabled`; wait between exports `mydata_export_cooldown_seconds` (`60`) |
| `/bp mydata delete confirm` | Deletes your access log lines and saved searches. Protected blocks and friends stay: they are the protection itself. Unlock them or hand them over with `/bp transferall` |

Admins with the config permission use `/bp mydata view <player>` and `/bp mydata delete <player> confirm`; the second also removes the cached name. The saved searches of a player who is offline are only reachable while that player is online.

## Questions

Write to the publisher, Zar, at vgomez89@outlook.com, without personal data in the message. Never post personal data in a public issue.
