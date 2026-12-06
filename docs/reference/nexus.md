# Zelly's Nexus - Full Module Configuration Reference

Auto-generated from `modules/<group>/<module>/config.yml` (21 modules, 317 keys). Every module switch (`enabled`) requires a full server restart; runtime values can be reviewed in `/zn config` / `/zn reload`.

---

## `modules/accounts/antibot/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `window-seconds` | `integer` | `10` | Rate-limit window per address | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `max-joins-per-window` | `integer` | `8` | Connections allowed per window | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.auto-enable` | `boolean` | `true` | Automatically enable attack mode when global join spikes hit the threshold | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.threshold` | `integer` | `8` | Joins-per-window threshold that triggers automatic attack mode | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `attack-mode.duration-seconds` | `integer` | `60` | Duration in seconds that automatic attack mode remains active | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `checks.require-ping` | `boolean` | `false` | Require a recent server-list ping from the IP before accepting login | `/zn antibot`, `/zn config`, `/zn recommended antibot` |
| `checks.alert-staff` | `boolean` | `true` | Notify online staff (`zn.antibot.admin`) when attack mode triggers | `/zn antibot`, `/zn config`, `/zn recommended antibot` |

## `modules/accounts/auth/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `session-hours` | `integer` | `12` | Session memory duration | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `max-accounts-per-ip` | `integer` | `3` | Account limit per address; only accounts whose address is still stored count (`privacy.ip-retention-days`) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `min-password-length` | `integer` | `8` | Minimum password length; 8 or more recommended | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `max-password-length` | `integer` | `64` | Maximum password length | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `max-failed-attempts` | `integer` | `5` | Failed attempts before lockout | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `lockout-seconds` | `integer` | `60` | Lockout duration | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `action-bar-reminder` | `boolean` | `true` | Shows a login reminder above the hotbar | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `form-delay-ticks` | `integer` | `20` | Delay before the auth form opens | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `recovery.offer-after-register` | `boolean` | `true` | Shows a recovery code offer (with a Later button) right after a player registers | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `recovery.code-length` | `integer` | `16` | Characters of a recovery code, 13 to 32; 16 gives 80 random bits | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `recovery.admin-code-minutes` | `integer` | `15` | Minutes an admin reset code stays valid; nothing changes on the account until the player uses it | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `recovery.clear-second-factor` | `boolean` | `true` | Using a recovery code also removes the authenticator and the PIN, so a lost phone cannot lock the player out | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `pin.min-length` | `integer` | `4` | Fewest digits of a PIN, 4 to 16 (numbers only) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `pin.max-length` | `integer` | `8` | Most digits of a PIN, up to 16 (numbers only) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `auto-login-bedrock` | `boolean` | `true` | Auto-login verified Floodgate Bedrock accounts (requires Geyser `auth-type: floodgate`, matching `key.pem`, and `send-floodgate-data: true` on proxies); offline/unverified clients still require Nexus password | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `auto-register-bedrock` | `boolean` | `true` | Auto-create Nexus accounts on first join for verified Floodgate Bedrock sessions when `auto-login-bedrock` is enabled | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `auto-login-premium` | `boolean` | `true` | Auto-login verified Mojang premium accounts | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `auto-register-premium` | `boolean` | `true` | Auto-create Nexus accounts on first join for verified online-mode Mojang premium players when `auto-login-premium` is enabled | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `require-password-for-staff` | `boolean` | `true` | Require manual password authentication for operators (`op`) and staff (`zn.admin`, `zn.auth.admin`) even when Bedrock or Premium auto-login is enabled | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `login-timeout-seconds` | `integer` | `60` | Seconds before an unauthenticated player is kicked | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `security-effects.blindness` | `boolean` | `true` | Apply blindness while unauthenticated | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `security-effects.slowness` | `boolean` | `true` | Apply slowness while unauthenticated | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `security-effects.invulnerability` | `boolean` | `true` | Protect unauthenticated players from damage | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `security-effects.mute-chat` | `boolean` | `true` | Block chat messages from unauthenticated players before login | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `allowed-commands` | `list` | `[/zn auth, /zn help]` | Command prefixes allowed before login (supports multi-word commands alongside `/zn auth` and `/zn help`) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `mojang.timeout-seconds` | `integer` | `4` | Premium verification timeout | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `mojang.cache-seconds` | `integer` | `3600` | Premium verification cache | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `mojang.negative-cache-seconds` | `integer` | `60` | Negative Mojang lookup cache TTL in seconds | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `premium.proxy-trust` | `boolean` | `false` | Trust forwarded Velocity/BungeeCord UUID verification when configured | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `premium.direct-verification` | `boolean` | `true` | Verify premium accounts directly via Mojang session checks (default kept `true` pending live Mojang online-mode playtest step 7; a change applies at once) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `premium.name-protection` | `string` | `kick` | Handling for unverified connections using a premium name (`kick` or `password`) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `premium.fail-closed` | `boolean` | `true` | Deny auto-login if premium verification cannot complete | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `bedrock.linked-accounts` | `boolean` | `true` | Allow Floodgate-linked accounts to auto-login via their Bedrock link | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `isolated-world.enabled` | `boolean` | `true` | Confine unauthenticated players in an isolated void auth world | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `isolated-world.name` | `string` | `nexus_auth` | Isolated auth world name (created at boot; not reloaded dynamically on Folia) | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `admin-access.min-code-length` | `integer` | `6` | Minimum characters of the admin access code | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `admin-access.max-attempts` | `integer` | `3` | Wrong admin code attempts before the lockout | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `admin-access.lockout-seconds` | `integer` | `300` | Seconds locked out after failing the admin code | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |
| `warnings.personal-data` | `boolean` | `true` | Shows a line on the login, register and recovery inputs telling players never to type personal data or reuse a real-life password | `/zn auth`, Auth Dialog / Floodgate Auth Form, `/zn config` |

## `modules/accounts/ban/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |
| `server-name` | `string` | `the server` | Server name shown as `<server>` on every disconnect screen | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |
| `default-suspend-duration` | `string` | `7d` | Duration applied by `/zn suspend` when none is given (`s`, `m`, `h`, `d`, `w` or `perm`) | `/zn ban`, `/zn toolkit ban|tempban|unban|banip|tempbanip|unbanip`, `/zn config` |

## `modules/community/chat/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.default-channel` | `string` | `global` | Default channel for players | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.local-radius` | `integer` | `100` | Radius of local chat | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.shout-prefix` | `string` | `!` | Prefix that sends a message to the whole server | `/zn chat`, `/zn config`, `/zn reload` |
| `channels.shout-permission` | `string` | `zn.chat.shout` | Permission node enforced for the `!` shout prefix and `/zn chat shout` (falls back to `zn.chat.shout`) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Clan tag in chat (MiniMessage; <clan> is the clan name) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.item-display-format` | `string` | `<aqua>[<item> x<amount>]</aqua>` | How [item] shows in chat (<item> and <amount>) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.channel-marker.global` | `string` | `""` | Text shown for <channel> in global chat. Empty by default (clean line); use <gold>[G] </gold> to bring back a [G] marker | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.channel-marker.local` | `string` | `<dark_gray>[L] </dark_gray>` | Text shown for <channel> in local chat (MiniMessage, may be empty) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.local-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | MiniMessage format for local chat | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.global-format` | `string` | `<channel><tag><prefix><player><suffix><gray>: <white><message>` | MiniMessage format for global chat | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-hover` | `list` | `[<gold><bold><player></bold></gold>, <gray>Rank: <yellow><group></yellow>, <gray>Ping: <green><ping>ms</green>, <gray>World: <aqua><world></aqua>, , <yellow>Click to send a private message.]` | Tooltip on player names | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-click.action` | `string` | `SUGGEST_COMMAND` | Click action on player names | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.player-click.value` | `string` | `/msg <player> ` | Click action value | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.priority` | `integer` | `100` | Group priority | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.permission` | `string` | `zn.chat.group.admin` | Group permission | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.local-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | MiniMessage local chat template for the admin group | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.global-format` | `string` | `<channel><tag><prefix><red><player></red><suffix><gray>: <white><message>` | Admin global chat format | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-hover` | `list` | `[<dark_red><bold>ADMINISTRATOR</bold></dark_red>, <gray>Player: <white><player></white>, <gray>Rank: <red><group></red>, <gray>Ping: <green><ping>ms</green>, , <yellow>Click to suggest /msg]` | Group tooltip | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-click.action` | `string` | `SUGGEST_COMMAND` | Click action on admin player names (e.g. SUGGEST_COMMAND) | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.admin.player-click.value` | `string` | `/msg <player> ` | Admin click action value | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.priority` | `integer` | `80` | Match priority for moderator group chat formatting | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.permission` | `string` | `zn.chat.group.mod` | Mod group permission | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.local-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | MiniMessage local chat template for the mod group | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.mod.global-format` | `string` | `<channel><tag><prefix><light_purple><player></light_purple><suffix><gray>: <white><message>` | Mod global chat format | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.priority` | `integer` | `50` | Match priority for VIP group chat formatting | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.permission` | `string` | `zn.chat.group.vip` | VIP group permission | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.local-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | MiniMessage local chat template for the VIP group | `/zn chat`, `/zn config`, `/zn reload` |
| `formatting.groups.vip.global-format` | `string` | `<channel><tag><prefix><gold><player></gold><suffix><gray>: <white><message>` | VIP global chat format | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.item.enabled` | `boolean` | `true` | `[item]` and `[i]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.enabled` | `boolean` | `true` | `[inv]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.format` | `string` | `<gold>[Inventory]</gold>` | Inventory placeholder format | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.hover` | `string` | `<yellow>Click to inspect inventory</yellow>` | Hover text | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.inventory.command` | `string` | `/zn inventory see <player>` | Click command | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.enabled` | `boolean` | `true` | `[ender]` | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.format` | `string` | `<light_purple>[EnderChest]</light_purple>` | Ender chest placeholder format | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.hover` | `string` | `<yellow>Click to inspect ender chest</yellow>` | Hover text | `/zn chat`, `/zn config`, `/zn reload` |
| `placeholders.enderchest.command` | `string` | `/zn inventory endersee <player>` | Click command | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.enabled` | `boolean` | `true` | Player mentions | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.format` | `string` | `<yellow><bold>@<target></bold></yellow>` | Mention format | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.enabled` | `boolean` | `true` | Sound on mention | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.type` | `string` | `block.note_block.bell` | Sound type | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.volume` | `number` | `1.0` | Sound volume | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.sound.pitch` | `number` | `1.5` | Sound pitch | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.actionbar.enabled` | `boolean` | `true` | Action bar notification | `/zn chat`, `/zn config`, `/zn reload` |
| `mentions.actionbar.message` | `string` | `<yellow><bold><player></bold> mentioned you in chat!</yellow>` | Notification text | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.cooldown-seconds` | `number` | `1.5` | Chat cooldown | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.cooldown-bypass-permission` | `string` | `zn.chat.bypass.cooldown` | Bypass permission | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-duplicate.enabled` | `boolean` | `true` | Block repeated messages | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.enabled` | `boolean` | `true` | Block excessive caps | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.min-message-length` | `integer` | `6` | Minimum length for the caps check | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.anti-caps.max-caps-percent` | `integer` | `60` | Maximum share of capital letters | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.enabled` | `boolean` | `false` | Swear filter | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.block-message` | `boolean` | `false` | Block instead of censoring | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.censor-replacement` | `string` | `****` | Censoring replacement | `/zn chat`, `/zn config`, `/zn reload` |
| `moderation.swear-filter.blocked-words` | `list` | `[]` | Blocked word list | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.enabled` | `boolean` | `false` | Scheduled announcements | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.interval-seconds` | `integer` | `180` | Interval between announcements | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.prefix` | `string` | `<gold><bold>Nexus</bold></gold> <dark_gray>»</dark_gray> ` | Announcement prefix | `/zn chat`, `/zn config`, `/zn reload` |
| `announcements.messages` | `list` | `[<gray>Remember to protect your land with <yellow>/zg</yellow>!</gray>, <gray>Need help? Check out <green>/help</green> or contact staff.</gray>]` | Rotating messages | `/zn chat`, `/zn config`, `/zn reload` |
| `death.prefix` | `string` | `<red>☠ </red>` | Text before every death message | `/zn chat`, `/zn config`, `/zn reload` |
| `death.message-color` | `string` | `gray` | Colour of the death message (name or #RRGGBB) | `/zn chat`, `/zn config`, `/zn reload` |
| `death.coords-format` | `string` | `<dark_gray> (<x>, <y>, <z>)</dark_gray>` | Death coordinates text (<x>, <y>, <z>) | `/zn chat`, `/zn config`, `/zn reload` |
| `death.show-coordinates` | `boolean` | `false` | Include death coordinates in player death announcements | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.format` | `string` | `<yellow><player></yellow><white> <action> [</white><title><white>]</white>` | Advancement message (<player>, <action>, <title>) | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.title-color` | `string` | `green` | Colour of the advancement name | `/zn chat`, `/zn config`, `/zn reload` |
| `advancement.challenge-color` | `string` | `dark_purple` | Colour of the challenge name | `/zn chat`, `/zn config`, `/zn reload` |

## `modules/community/clans/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn clans`, `/zn config` |
| `invite-seconds` | `integer` | `120` | Invitation validity | `/zn clans`, `/zn config` |
| `naming.min-name-length` | `integer` | `3` | Minimum clan name length enforced on create and rename | `/zn clans`, `/zn config` |
| `naming.max-name-length` | `integer` | `32` | Maximum clan name length | `/zn clans`, `/zn config` |
| `naming.max-tag-length` | `integer` | `0` | Letters of the clan name shown in the TAB list; `0` shows it whole (the old `6` becomes `0` after a backup) | `/zn clans`, `/zn config` |
| `naming.default-color` | `string` | `gold` | Tag colour of clans without their own colour: a colour name or `#RRGGBB` | `/zn clans`, `/zn config` |
| `membership.max-members` | `integer` | `10` | Maximum members per clan enforced on invite and accept | `/zn clans`, `/zn config` |
| `membership.creation-cost` | `integer` | `0` | Money charged to create a clan, paid from the Nexus economy; `0` = free. Not charged while the economy module is off | `/zn clans`, `/zn config` |
| `gameplay.friendly-fire-default` | `boolean` | `false` | Default friendly fire state | `/zn clans`, `/zn config` |
| `gameplay.home-warmup-seconds` | `integer` | `3` | Warmup delay in seconds before `/zn clans home` teleports (`zn.toolkit.bypass.warmup` skips it) | `/zn clans`, `/zn config` |
| `gameplay.max-allies` | `integer` | `3` | Maximum allied clans allowed per clan on `ally add` | `/zn clans`, `/zn config` |
| `gameplay.max-rivals` | `integer` | `5` | Maximum rival clans allowed per clan on `rival add` | `/zn clans`, `/zn config` |
| `chat.format` | `string` | `<gold>[Clan] </gold><yellow><player>: </yellow><white><message>` | Format of clan chat messages | `/zn clans`, `/zn config` |

## `modules/admin/debug/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once. Hidden commands stay registered | `/zn debug`, `/zn config` |

## `modules/travel/economy/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Economy module switch; requires a server restart | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `starting-balance` | `string` | `0` | Balance every new account starts with | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `decimal-places` | `integer` | `2` | Number of decimals in amounts | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `max-balance` | `string` | `1000000000000` | Highest balance an account may hold | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `min-pay` | `string` | `0.01` | Smallest payment between players | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `baltop-size` | `integer` | `10` | Places shown by the top balance list | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `vault-provider` | `boolean` | `false` | Registers Nexus as the Vault economy when Vault is installed | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `symbol` | `string` | `""` | Currency symbol for the amount format; empty if unused | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `format` | `string` | `{amount} {currency}` | How an amount is written ({amount} and {currency} placeholders) | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.singular.en` | `string` | `Coin` | Singular currency name for English players | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.singular.es` | `string` | `Moneda` | Singular currency name for Spanish players | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.plural.en` | `string` | `Coins` | Plural currency name for English players | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |
| `currency.plural.es` | `string` | `Monedas` | Plural currency name for Spanish players | `/zn balance`, `/zn pay`, `/zn paytoggle`, `/zn economy`, `/zn config` |

## `modules/travel/homes/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn homes`, `/zn config` |
| `default-max-homes` | `integer` | `3` | Base maximum home count without permissions | `/zn homes`, `/zn config` |
| `warmup-seconds` | `integer` | `3` | Teleportation warmup delay | `/zn homes`, `/zn config` |
| `cooldown-seconds` | `integer` | `5` | Cooldown period between home teleports | `/zn homes`, `/zn config` |
| `cancel-on-move` | `boolean` | `true` | Cancel teleportation if player moves | `/zn homes`, `/zn config` |
| `cancel-on-damage` | `boolean` | `true` | Cancel teleportation if player takes damage | `/zn homes`, `/zn config` |

## `modules/admin/integrations/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn integrations`, `/zn config` |
| `discordsrv.enabled` | `boolean` | `false` | Relays server notices to Discord through DiscordSRV | `/zn integrations`, `/zn config` |
| `discordsrv.channel` | `string` | `global` | DiscordSRV game channel whose Discord channel receives the notices | `/zn integrations`, `/zn config` |
| `discordsrv.events.bans` | `boolean` | `true` | Sends bans to Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.kicks` | `boolean` | `true` | Sends kicks to Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.joins` | `boolean` | `true` | Sends player joins to Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.quits` | `boolean` | `false` | Sends player quits to Discord | `/zn integrations`, `/zn config` |
| `discordsrv.events.clans` | `boolean` | `true` | Sends clan events to Discord | `/zn integrations`, `/zn config` |

## `modules/admin/inventory/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn inventory`, `/zn config` |
| `rollback.save-on-death` | `boolean` | `true` | Save an automatic in-memory inventory snapshot when a player dies | `/zn inventory`, `/zn config` |
| `rollback.save-on-disconnect` | `boolean` | `true` | Save an automatic in-memory inventory snapshot when a player disconnects | `/zn inventory`, `/zn config` |
| `rollback.save-on-join` | `boolean` | `false` | Saves an inventory snapshot on join | `/zn inventory`, `/zn config` |
| `rollback.save-on-world-change` | `boolean` | `true` | Saves an inventory snapshot on world change | `/zn inventory`, `/zn config` |
| `rollback.max-snapshots-per-player` | `integer` | `20` | Maximum in-memory snapshots retained per player | `/zn inventory`, `/zn config` |
| `rollback.retention-days` | `integer` | `7` | Maximum age in days before in-memory snapshots are pruned | `/zn inventory`, `/zn config` |
| `inspector.allow-modification` | `boolean` | `false` | Allow taking or placing items inside `/zn inventory see` and `/zn inventory endersee` views | `/zn inventory`, `/zn config` |

## `modules/items/itemedit/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn itemedit`, `/zn config` |
| `lore-lines` | `integer` | `8` | Maximum lore lines | `/zn itemedit`, `/zn config` |
| `limits.max-name-length` | `integer` | `64` | Maximum character length enforced on custom item names | `/zn itemedit`, `/zn config` |
| `limits.max-lore-line-length` | `integer` | `128` | Maximum character length enforced per item lore line | `/zn itemedit`, `/zn config` |
| `formatting.allow-color-codes` | `boolean` | `true` | Allow legacy `&` and section color codes in item names and lore | `/zn itemedit`, `/zn config` |
| `formatting.allow-minimessage` | `boolean` | `false` | Allow MiniMessage tags in item names and lore | `/zn itemedit`, `/zn config` |
| `economy.repair-cost` | `integer` | `0` | XP levels deducted by `/zn repair` when the sender lacks `zn.admin` (`0` for free) | `/zn itemedit`, `/zn config` |

## `modules/accounts/jail/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `default-duration` | `string` | `15m` | Default sentence duration if unspecified | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `blocked-commands` | `list` | `[/spawn, /home, /homes, /warp, /warps, /tp, /tpa, /tpaccept, /pay, /msg, /tell, /r]` | Commands restricted while jailed | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `block-chat` | `boolean` | `true` | Disallow chat and messages while jailed | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |
| `release-to-previous-location` | `boolean` | `true` | Teleport back to pre-imprisonment location when released | `/zn jail`, `/zn toolkit jail|unjail|jails`, `/zn config` |

## `modules/community/join/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.fade-in` | `integer` | `10` | Title fade-in in ticks | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.stay` | `integer` | `80` | Title stay in ticks | `/zn join`, `/zn config`, `/zn reload` |
| `title-fade.fade-out` | `integer` | `10` | Title fade-out in ticks | `/zn join`, `/zn config`, `/zn reload` |
| `chat.enabled` | `boolean` | `true` | First-join, join and quit chat messages | `/zn join`, `/zn config`, `/zn reload` |
| `chat.use-lang-format` | `boolean` | `true` | Use the polished lines from the language files (`join.format.*`, EN/ES); a public group overrides them | `/zn join`, `/zn config`, `/zn reload` |
| `chat.vanilla-passthrough` | `boolean` | `false` | Keep the vanilla join/quit line and send no Nexus line | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.first-join` | `boolean` | `true` | Announces a player's first join in chat | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.join` | `boolean` | `true` | Announces every join in chat | `/zn join`, `/zn config`, `/zn reload` |
| `chat.events.quit` | `boolean` | `true` | Announces every quit in chat | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-first-join` | `string` | `#FFD166` | Hex colour of the first join symbol | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-join` | `string` | `#7FD18B` | Hex colour of the join symbol | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.symbol-quit` | `string` | `#E57373` | Hex colour of the quit symbol | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.name` | `string` | `#FFFFFF` | Hex colour of the player name | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.verb` | `string` | `#B8B8C8` | Hex colour of the message sentence | `/zn join`, `/zn config`, `/zn reload` |
| `chat.colors.extra` | `string` | `#6E6E7E` | Hex colour of the extra details | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.first-join` | `list` | `[]` | Public chat message list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.join` | `list` | `[]` | Public chat message list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.public.quit` | `list` | `[]` | Public chat message list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.first-join` | `list` | `[]` | Private chat message list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.join` | `list` | `[]` | Private chat message list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `chat.private.quit` | `list` | `[]` | Private chat message list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `title.enabled` | `boolean` | `false` | Screen titles | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.first-join` | `list` | `[{'priority': 0, 'title': '&6Welcome to the server!', 'subtitle': '&f<player>&7, have fun'}]` | Public title list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.join` | `list` | `[]` | Public title list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.public.quit` | `list` | `[]` | Public title list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.first-join` | `list` | `[]` | Private title list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.join` | `list` | `[]` | Private title list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `title.private.quit` | `list` | `[]` | Private title list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.enabled` | `boolean` | `false` | Action-bar lines | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.first-join` | `list` | `[{'priority': 0, 'message': '&6Welcome, &f<player>&6!'}]` | Public action-bar list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.join` | `list` | `[]` | Public action-bar list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.public.quit` | `list` | `[]` | Public action-bar list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.first-join` | `list` | `[]` | Private action-bar list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.join` | `list` | `[]` | Private action-bar list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `actionbar.private.quit` | `list` | `[]` | Private action-bar list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.enabled` | `boolean` | `false` | Join and quit sounds | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.first-join` | `list` | `[{'priority': 0, 'sound': 'entity.player.levelup', 'volume': 1.0, 'pitch': 1.0}]` | Public sound list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.join` | `list` | `[{'priority': 0, 'sound': 'entity.experience_orb.pickup', 'volume': 1.0, 'pitch': 1.0}]` | Public sound list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.public.quit` | `list` | `[{'priority': 0, 'sound': 'entity.item.pickup', 'volume': 1.0, 'pitch': 0.8}]` | Public sound list for `quit` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.first-join` | `list` | `[]` | Private sound list for `first-join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.join` | `list` | `[]` | Private sound list for `join` | `/zn join`, `/zn config`, `/zn reload` |
| `sound.private.quit` | `list` | `[]` | Private sound list for `quit` | `/zn join`, `/zn config`, `/zn reload` |

## `modules/items/kits/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `enchantments.allow-over-max-level` | `boolean` | `false` | `true` lets a kit enchantment go above the vanilla maximum level (up to 255); `false` keeps the vanilla maximum | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `enchantments.allow-any-item` | `boolean` | `false` | `true` lets an enchantment go on any item (for example Sharpness on a pickaxe); `false` only on items it is valid for | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |
| `first-join-give` | `boolean` | `true` | `true` hands kits marked "first join" to a player the first time they ever join; `false` means those kits are only claimed by hand | `/zn kits`, `/zn kit`, `/zn createkit`, `/zn config` |

## `modules/community/motd/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn motd`, `/zn config`, `/zn reload` |
| `line-1` | `string` | `<gold><bold>Zelly's Nexus</bold></gold> <dark_gray>\| <yellow>Survival Server</yellow>` | <yellow>Survival Server</yellow>` | `/zn motd`, `/zn config`, `/zn reload` |
| `line-2` | `string` | `<gray>Welcome to our server!</gray>` | Bottom line of the multiplayer server list MOTD | `/zn motd`, `/zn config`, `/zn reload` |
| `icon-file` | `string` | `server-icon.png` | 64x64 PNG server icon located in `modules/community/motd/icons/` | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.maintenance.line-1` | `string` | `<red><bold>Server Maintenance</bold></red>` | Line 1 for the `maintenance` preset (`presets.maintenance`) | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.maintenance.line-2` | `string` | `<gray>We are currently updating. Back soon!</gray>` | Line 2 for the `maintenance` preset | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.event.line-1` | `string` | `<gold><bold>Special Weekend Event!</bold></gold>` | Line 1 for the `event` preset (`presets.event`) | `/zn motd`, `/zn config`, `/zn reload` |
| `presets.event.line-2` | `string` | `<yellow>Double XP active right now! Join in!</yellow>` | Line 2 for the `event` preset | `/zn motd`, `/zn config`, `/zn reload` |

## `modules/admin/servercontrol/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn servercontrol`, `/zn config` |
| `default-delay-seconds` | `integer` | `30` | Default countdown delay before stopping or restarting | `/zn servercontrol`, `/zn config` |
| `broadcast.chat` | `boolean` | `true` | Broadcast countdown notifications to public chat | `/zn servercontrol`, `/zn config` |
| `broadcast.title` | `boolean` | `true` | Display title and subtitle countdown alerts | `/zn servercontrol`, `/zn config` |
| `broadcast.actionbar` | `boolean` | `true` | Send action bar ticker alerts | `/zn servercontrol`, `/zn config` |
| `broadcast.bossbar` | `boolean` | `true` | Render countdown progress on a boss bar | `/zn servercontrol`, `/zn config` |
| `broadcast.bossbar-color` | `string` | `red` | Countdown boss bar colour: pink, blue, red, green, yellow, purple or white | `/zn servercontrol`, `/zn config` |
| `restart_eta_seconds` | `integer` | `60` | Seconds shown as `<eta>` on the restart disconnect screen | `/zn servercontrol`, `/zn config` |
| `restart-script` | `string` | `""` | Script started after the server shuts down on `/zn servercontrol restart` (empty = `start.bat` on Windows, `start.sh` elsewhere; if missing, the `spigot.yml` restart script; if none exists, the server just stops) | `/zn servercontrol`, `/zn config` |

## `modules/community/tab/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.clan-tag-format` | `string` | `<clan_color>[<clan>] </clan_color>` | Clan tag in the player list (<clan>) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping-format` | `string` | ` (<ping>ms)` | Ping text after the name (<ping>) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.good-below` | `integer` | `60` | A ping below this value (ms) counts as good | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.ok-below` | `integer` | `140` | A ping below this value (ms) counts as fair | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.good` | `string` | `green` | Colour of a good ping (name or #RRGGBB) | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.ok` | `string` | `yellow` | Colour of a fair ping | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.ping.colors.bad` | `string` | `red` | Colour of a bad ping | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.enabled` | `boolean` | `true` | Enable or disable the tablist header and footer renderer | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.update-interval-ticks` | `integer` | `20` | Refresh interval in server ticks for the tablist and header/footer | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.colorize-ping` | `boolean` | `true` | Colorize the `<ping>` placeholder based on player latency | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.sort-by-group-weight` | `boolean` | `true` | Orders the list by LuckPerms primary group weight, then by name | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.afk-tag` | `string` | `<gray>[AFK]</gray>` | Tag after the name of AFK players; empty to hide it | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.show-suffix` | `boolean` | `true` | Appends the LuckPerms suffix after the name | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.nametag-color-admin` | `string` | `""` | Name tag colour of admins above the head and in chat (a Minecraft colour name such as `red` or `gold`); empty = no colour | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.nametag-color-default` | `string` | `""` | Name tag colour of everyone else (a Minecraft colour name such as `gray`); empty = no colour | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.header` | `list` | `[<gold><bold>Zelly's Nexus</bold></gold>, <gray><players_label> <green><online></green>/<white><max></white></gray>]` | Configured MiniMessage header lines rendered above the player list | `/zn tab`, `/zn config`, `/zn reload` |
| `tablist.footer` | `list` | `[<gray>Ping: <green><ping>ms</green> <dark_gray>| <gray>TPS: <green><tps></green></gray>]` | Configured MiniMessage footer lines rendered below the player list | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.duration-ticks` | `integer` | `200` | Display duration in ticks for `/zn tab bossbar <text>` announcements | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.color` | `string` | `BLUE` | Boss bar color used by `/zn tab bossbar <text>` | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.overlay` | `string` | `PROGRESS` | Boss bar overlay style used by `/zn tab bossbar <text>` | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.enabled` | `boolean` | `false` | Shows an always visible boss bar | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.text` | `string` | `<aqua>Welcome, <player></aqua> <gray>\| <white><world></white></gray>` | Text of the permanent bar (accepts <player>, <online>, <ping> and more) | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.color` | `string` | `BLUE` | Colour of the permanent bar | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.overlay` | `string` | `PROGRESS` | Segments of the permanent bar (PROGRESS, NOTCHED_6, 10, 12 or 20) | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.progress` | `number` | `1.0` | Fill of the permanent bar, from 0.0 to 1.0 | `/zn tab`, `/zn config`, `/zn reload` |
| `bossbar.persistent.worlds` | `object` | `{}` | Per world overrides of the permanent bar | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.enabled` | `boolean` | `false` | Shows the sidebar scoreboard (not available on Folia) | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.update-interval-ticks` | `integer` | `20` | Ticks between sidebar and permanent bar refreshes (minimum 10) | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.title` | `string` | `<gold><bold>Zelly's Nexus</bold></gold>` | Title of the sidebar | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.lines` | `list` | `[<gray>Player: <white><player></white></gray>, <gray>World: <white><world></white></gray>, <gray>Online: <green><online></green>/<white><max></white></gray>, <gray>Ping: <green><ping>ms</green></gray>]` | Lines of the sidebar | `/zn tab`, `/zn config`, `/zn reload` |
| `scoreboard.worlds` | `object` | `{}` | Per world overrides of the sidebar | `/zn tab`, `/zn config`, `/zn reload` |

## `modules/travel/toolkit/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn toolkit`, `/zn config` |
| `near-radius` | `integer` | `100` | Radius of the "near" player list | `/zn toolkit`, `/zn config` |
| `burn-ticks` | `integer` | `100` | Burn duration applied by the burn action | `/zn toolkit`, `/zn config` |
| `tpa-timeout-seconds` | `integer` | `120` | Teleport request timeout | `/zn toolkit`, `/zn config` |
| `teleport.warmup-seconds` | `integer` | `3` | Warmup delay in seconds before spawn, back, and random teleports (`zn.toolkit.bypass.warmup` skips it) | `/zn toolkit`, `/zn config` |
| `teleport.cancel-on-move` | `boolean` | `true` | Cancel pending toolkit teleport warmup when the player moves blocks | `/zn toolkit`, `/zn config` |
| `teleport.cancel-on-damage` | `boolean` | `true` | Cancel pending toolkit teleport warmup when the player takes damage | `/zn toolkit`, `/zn config` |
| `teleport.safe-landing` | `boolean` | `true` | On: before a home, warp, /back or spawn teleport the place is checked and moved to the closest safe spot, or the teleport is refused. Off: players land exactly where it was saved | `/zn toolkit`, `/zn config` |
| `teleport.safe-landing-radius` | `integer` | `3` | How far around the saved place a safe spot is searched, in blocks. 0 checks only the exact place; the maximum is 8 | `/zn toolkit`, `/zn config` |
| `spawn.on-first-join` | `boolean` | `false` | Teleport players to the saved spawn on their first join | `/zn toolkit`, `/zn config` |
| `spawn.on-death` | `boolean` | `false` | Set player respawn location to the saved spawn on death | `/zn toolkit`, `/zn config` |
| `back.save-on-death` | `boolean` | `true` | Save the death location for `/zn back` | `/zn toolkit`, `/zn config` |
| `back.cooldown-seconds` | `integer` | `10` | Cooldown in seconds between `/zn back` uses (`zn.toolkit.bypass.cooldown` skips it) | `/zn toolkit`, `/zn config` |
| `back.open-to-all` | `boolean` | `true` | `true`: every player can use `/zn back`; `false`: only operators (permission `zn.teleport.back`). A change applies on reload | `/zn toolkit`, `/zn config` |
| `rtp.rtp-min` | `integer` | `-1000` | Minimum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` | `/zn toolkit`, `/zn config` |
| `rtp.rtp-max` | `integer` | `1000` | Maximum coordinate in blocks for `/zn rtp`; updated and persisted with `/zn settpr` | `/zn toolkit`, `/zn config` |
| `rtp.cooldown-seconds` | `integer` | `60` | Cooldown in seconds between `/zn rtp` uses (`zn.toolkit.bypass.cooldown` skips it) | `/zn toolkit`, `/zn config` |
| `afk.auto-minutes` | `integer` | `5` | Idle minutes before a player is marked AFK; 0 turns it off | `/zn toolkit`, `/zn config` |
| `afk.broadcast` | `boolean` | `false` | Tells everyone when a player goes AFK or returns | `/zn toolkit`, `/zn config` |
| `nick.max-length` | `integer` | `16` | Maximum characters of a nickname | `/zn toolkit`, `/zn config` |
| `mail.notify-on-join` | `boolean` | `true` | Notifies on join about unread mail | `/zn toolkit`, `/zn config` |

## `modules/travel/trades/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Trading module switch; requires a server restart | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `max_distance` | `number` | `10.0` | Unit: blocks; 0 = no limit | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `timeout_seconds` | `integer` | `120` | Seconds before an unfinished trade is cancelled | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `confirm_delay_seconds` | `integer` | `3` | Seconds to wait before a trade can be confirmed | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `request_cooldown_seconds` | `integer` | `10` | Seconds between two trade requests | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `allow_money` | `boolean` | `true` | Allows offering money in a trade | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `blocked_items` | `list` | `[BEDROCK, BARRIER, COMMAND_BLOCK, CHAIN_COMMAND_BLOCK, REPEATING_COMMAND_BLOCK, COMMAND_BLOCK_MINECART, STRUCTURE_BLOCK, STRUCTURE_VOID, JIGSAW, DEBUG_STICK]` | Material names separated by commas | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `worlds` | `list` | `[*]` | World names separated by commas; * = every world | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |
| `log_view_lines` | `integer` | `20` | Unit: lines (1 to 200) | `/zn trade`, `/zn trade menu`, `/zn trade log`, `/zn config` |

## `modules/admin/updater/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once. The update check is controlled by `check-on-boot` | `/zn updater`, `/zn config` |
| `check-on-boot` | `boolean` | `true` | Run the GitHub tag check asynchronously at boot when the module is enabled | `/zn updater`, `/zn config` |
| `repository` | `string` | `Zaynr-Ecosystem/Zelly-s-Nexus` | GitHub repository searched for published releases | `/zn updater`, `/zn config` |

## `modules/travel/warps/config.yml`

| Key | Type | Default | Description | Command / Menu |
|---|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once | `/zn warps`, `/zn config` |
| `warmup-seconds` | `integer` | `3` | Teleportation warmup delay | `/zn warps`, `/zn config` |
| `cancel-on-move` | `boolean` | `true` | Cancel teleportation if player moves | `/zn warps`, `/zn config` |
| `cancel-on-damage` | `boolean` | `true` | Cancel teleportation if player takes damage | `/zn warps`, `/zn config` |
| `per-warp-permission` | `boolean` | `false` | Require `zn.warps.<warp>` rather than global `zn.warps.use` | `/zn warps`, `/zn config` |
| `holograms.enabled` | `boolean` | `false` | Shows holograms at warps and spawns | `/zn warps`, `/zn config` |
| `holograms.warps` | `boolean` | `true` | Hologram above each warp | `/zn warps`, `/zn config` |
| `holograms.spawn` | `boolean` | `true` | Hologram above each world spawn | `/zn warps`, `/zn config` |
| `holograms.height` | `number` | `2.2` | Hologram height in blocks above the point | `/zn warps`, `/zn config` |
