# Player data and privacy

What Guard keeps about a player, how long it is kept, which connections leave the server and how to view, export or delete one person's data.
Open it in game with `/zg admin` > **Privacy and player data**. Permission: `zguard.admin.owner` (operators). Players have their own command, see [My data](#my-data-for-players).

## What is stored

| Data | Use | Kept |
|---|---|---|
| Player UUID, claim names, trust lists, claim blocks, regions and protection stones | claims, regions and protection stones | until removed |
| Player UUID and name, block, action, position and time (logging module) | lookup and rollback | `retention_days` of the logging module (`30` by default) |
| Grave contents and position | graves module | until picked up or expired |
| Log files in `logs/` | reloads and migrations | `logs.keep_days` (`14`) |
| Lines of `logs/data-deletions.log` | proof of each deletion: date, who ran it, UUID | `privacy.audit_days` (`365`, `0` keeps them) |

Guard stores no IP addresses, e-mail addresses or passwords. The logging module stores chat and commands as typed (the commands in `track.command_redact` are stored as `<redacted>`): what a player types there stays until it expires.

## View, export and delete

| Command | Menu | What it does |
|---|---|---|
| `/zg data view <player\|uuid>` | Privacy and player data > **View player data** | Prints what Guard stored about the player |
| `/zg data export <player\|uuid>` | Privacy and player data > **Export player data** | Writes it to `data/exports/<uuid>-<date>.yml` |
| `/zg data delete <player\|uuid> -y` | Privacy and player data > **Delete player data** (red, last, with a confirmation) | Erases it, see [commands](commands.md#zg-data) |
| `/zg data purge` | Privacy and player data > **Purge expired data now** | Runs the retention clean-up at once and prints how many log files and audit lines it removed |

The clean-up also runs by itself every 24 hours. Turn the export off with `privacy.export_enabled` (**Allow data export** in `/zg config`). An export holds the claim name, claim blocks, the regions the player owns (by name) and the number of regions where they are only trusted, the number and dates of logged actions and the number of graves. It never holds a password, an address or another player's data.

## My data (for players)

Every player can see and export their own data: `/zg mydata` (menu: **My data**). No permission is needed (`zguard.user`). `/zg mydata view` prints the summary in chat and `/zg mydata export` writes the file. Only an administrator can erase the data: ask the server operator.

## Outgoing network calls

Guard makes exactly four outgoing calls. Each one is printed in the console at every start and listed in game with `/zg data network` (menu: Privacy and player data > **Outgoing connections**). A test fails the build if the code opens any other connection. No call carries player data.

| Call | Host | What is sent | Switch (default) |
|---|---|---|---|
| Update check | `api.github.com` | A request for the public list of releases | `network.update_checks` (on); applies on `/zg reload`. The `updater` module can also be turned off |
| bStats statistics | `bstats.org` | Anonymous server statistics and these charts: language, interface mode, Bedrock support, build channel, storage backend, enabled modules, detected plugins | `network.metrics_enabled` (on); applies after a restart. `plugins/bStats/config.yml` can also turn it off for the whole server |
| Remote database | The host in `storage.mysql.host` | Everything Guard stores, to the MySQL or MariaDB server you configure | `storage.type` (`sqlite`, which makes no call) |
| Library download | `repo.maven.apache.org` | Nothing about the server or players: Paper downloads the database drivers once and keeps them | None: Paper's library loader runs before Guard starts |

The full list is also in `legal/PRIVACY.md`.
