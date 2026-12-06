# For administrators

Everything needed to install, configure and run Zelly's Guard.

- **Read before you need it:** [Control from the console](configuration.md#control-from-the-console): turn modules on or off and change settings when nobody can join.
- [First-time configuration](../ftc.md): install, first boot and `/zg recommended`.
- [Configuration](configuration.md) and the [config reference](../reference/guard.md): every key with its default. All of them are editable in game from `/zg config`.
- [Commands](commands.md): syntax, permissions, admin tiers and console behavior.
- Modules: [Regions](modules/regions.md), [Protection Stones](modules/stones.md), [Logging](modules/logging.md), [AntiXray](modules/antixray.md), [Blacklist](modules/blacklist.md), [Worlds](modules/worlds.md) and the rest in the menu on the left.
- Admin hub: `/zg admin` holds config, logging, antixray, blacklist, languages, integrations, reload and About, with the connected plugins at the bottom.

- Modules by group: `/zg modules` (also in the main menu and the admin hub) lists every module with on or off in words and what it does. The console prints the same groups, in the same order, when the server starts:

```text
Land & Protection
  • regions............. loaded in 14ms
  • claims.............. loaded in 4ms
  • stones.............. loaded in 12ms
  • graves.............. loaded in 2ms
Combat & PvP
  • combat.............. loaded in 0ms
  • pvp................. loaded in 0ms
World & Safety
  • worlds.............. loaded in 0ms
  • antixray............ loaded in 0ms
  • blacklist........... loaded in 0ms
Admin & Tools
  • logging, integrations, updater, debug, database
14/14 modules loaded in 39ms (0 disabled, 0 failed)
```

  A module that is off shows `o name... disabled`. Config and data folders use the same groups: `modules/<group>/<module>/`, see [Configuration](configuration.md#data-folder).

Example: `/zg debug` runs every check and reports the failures with what to do next.

Players: see the [player section](players.md).
