---
title: Auth
zp_module: auth
zp_plugin: nexus
zp_group: "Accounts & Safety"
zp_enabled: "true"
zp_file: modules/accounts/auth/config.yml
zp_where: "/zn config auth"
---

# Auth

## What it does

<div class="zp-quick" markdown="1">

Make players register and log in with a password before they can play, and let them recover a lost account.

Account registration, password login, pre-login quarantine world (`nexus_auth`), Mojang premium auto-register/auto-login, Floodgate Bedrock auto-account with first-join notice, PIN, TOTP, and account recovery with a one-time recovery code or an admin reset code.

</div>

## Permissions

`zn.auth.player` (everyone), `zn.auth.admin` (operators)

## Commands

`/zn auth [action]`, `/zn auth register <pw>`, `/zn auth login <pw> [totp] [pin]`, `/zn auth logout`, `/zn auth setpassword <pw>`, `/zn auth changepassword <old> <new>`, `/zn auth recovery <generate <pw>|reset <code> <newPw>|status>`, `/zn auth recover`, `/zn auth totp <setup|confirm|disable <pw>>`, `/zn auth pin <set|verify|reset <pw>>`, `remember`, `form`, `menu`, `delacc`, `premium`, `cracked`, `freemium`, `getlogs`, `admin <reload|purge|forcelogin|reset|resetcancel|recovery>`

## Menus and dialogs

Pre-login Paper dialog (`form`), Auth user/admin Paper dialogs, Floodgate Bedrock forms, and the client mod login screen.

<figure class="zp-shot" markdown="1">

![Login dialog asking for the password](../../assets/images/shots/en/auth-login.png)

<figcaption>Login dialog asking for the password</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Register dialog with password and confirmation](../../assets/images/shots/en/auth-register.png)

<figcaption>Register dialog with password and confirmation</figcaption>

</figure>

<figure class="zp-shot" markdown="1">

![Account recovery dialog](../../assets/images/shots/en/auth-recovery.png)

<figcaption>Account recovery dialog</figcaption>

</figure>

## Options

Every option is changed in game with `/zn config auth` (the module's configuration dialog) or by editing `modules/accounts/auth/config.yml` and running `/zn reload`. `/zn config search <text>` finds an option by name.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `true` | Module switch; applies at once |
| `session-hours` | `integer` | `12` | Session memory duration |
| `max-accounts-per-ip` | `integer` | `3` | Account limit per address; only accounts whose address is still stored count (`privacy.ip-retention-days`) |
| `min-password-length` | `integer` | `8` | Minimum password length; 8 or more recommended |
| `max-password-length` | `integer` | `64` | Maximum password length |
| `max-failed-attempts` | `integer` | `5` | Failed attempts before lockout |
| `lockout-seconds` | `integer` | `60` | Lockout duration |
| `action-bar-reminder` | `boolean` | `true` | Shows a login reminder above the hotbar |
| `form-delay-ticks` | `integer` | `20` | Delay before the auth form opens |
| `recovery.offer-after-register` | `boolean` | `true` | Shows a recovery code offer (with a Later button) right after a player registers |
| `recovery.code-length` | `integer` | `16` | Characters of a recovery code, 13 to 32; 16 gives 80 random bits |
| `recovery.admin-code-minutes` | `integer` | `15` | Minutes an admin reset code stays valid; nothing changes on the account until the player uses it |
| `recovery.clear-second-factor` | `boolean` | `true` | Using a recovery code also removes the authenticator and the PIN, so a lost phone cannot lock the player out |
| `pin.min-length` | `integer` | `4` | Fewest digits of a PIN, 4 to 16 (numbers only) |
| `pin.max-length` | `integer` | `8` | Most digits of a PIN, up to 16 (numbers only) |
| `auto-login-bedrock` | `boolean` | `true` | Auto-login verified Floodgate Bedrock accounts (requires Geyser `auth-type: floodgate`, matching `key.pem`, and `send-floodgate-data: true` on proxies); offline/unverified clients still require Nexus password |
| `auto-register-bedrock` | `boolean` | `true` | Auto-create Nexus accounts on first join for verified Floodgate Bedrock sessions when `auto-login-bedrock` is enabled |
| `auto-login-premium` | `boolean` | `true` | Auto-login verified Mojang premium accounts |
| `auto-register-premium` | `boolean` | `true` | Auto-create Nexus accounts on first join for verified online-mode Mojang premium players when `auto-login-premium` is enabled |
| `require-password-for-staff` | `boolean` | `true` | Require manual password authentication for operators (`op`) and staff (`zn.admin`, `zn.auth.admin`) even when Bedrock or Premium auto-login is enabled |
| `login-timeout-seconds` | `integer` | `60` | Seconds before an unauthenticated player is kicked |
| `security-effects.blindness` | `boolean` | `true` | Apply blindness while unauthenticated |
| `security-effects.slowness` | `boolean` | `true` | Apply slowness while unauthenticated |
| `security-effects.invulnerability` | `boolean` | `true` | Protect unauthenticated players from damage |
| `security-effects.mute-chat` | `boolean` | `true` | Block chat messages from unauthenticated players before login |
| `allowed-commands` | `list` | `[/zn auth, /zn help]` | Command prefixes allowed before login (supports multi-word commands alongside `/zn auth` and `/zn help`) |
| `mojang.timeout-seconds` | `integer` | `4` | Premium verification timeout |
| `mojang.cache-seconds` | `integer` | `3600` | Premium verification cache |
| `mojang.negative-cache-seconds` | `integer` | `60` | Negative Mojang lookup cache TTL in seconds |
| `premium.proxy-trust` | `boolean` | `false` | Trust forwarded Velocity/BungeeCord UUID verification when configured |
| `premium.direct-verification` | `boolean` | `true` | Verify premium accounts directly via Mojang session checks (default kept `true` pending live Mojang online-mode playtest step 7; a change applies at once) |
| `premium.name-protection` | `string` | `kick` | Handling for unverified connections using a premium name (`kick` or `password`) |
| `premium.fail-closed` | `boolean` | `true` | Deny auto-login if premium verification cannot complete |
| `bedrock.linked-accounts` | `boolean` | `true` | Allow Floodgate-linked accounts to auto-login via their Bedrock link |
| `isolated-world.enabled` | `boolean` | `true` | Confine unauthenticated players in an isolated void auth world |
| `isolated-world.name` | `string` | `nexus_auth` | Isolated auth world name (created at boot; not reloaded dynamically on Folia) |
| `admin-access.min-code-length` | `integer` | `6` | Minimum characters of the admin access code |
| `admin-access.max-attempts` | `integer` | `3` | Wrong admin code attempts before the lockout |
| `admin-access.lockout-seconds` | `integer` | `300` | Seconds locked out after failing the admin code |
| `warnings.personal-data` | `boolean` | `true` | Shows a line on the login, register and recovery inputs telling players never to type personal data or reuse a real-life password |

## Where data is kept

`modules/accounts/auth/config.yml`, `data/accounts/auth/auth.yml`, `data/accounts/auth/auth_locations.yml`

## Limits and verification

Player-only commands (except credential masking in console logs). `security-effects.mute-chat` and `allowed-commands` (including multi-word entries alongside `/zn auth` and `/zn help`) are enforced pre-login; `premium.name-protection` YAML default is `kick` (code fallback `password`). `paper-plugin.yml` declares optional `floodgate` (`join-classpath: true`) so `CumulusDialogBridge` resolves Cumulus forms at runtime and reads auth inputs via cursor (`asInput()`) without label-index offsets. Live Bedrock client rendering and Mojang online-mode joins remain `NO VERIFICADO` in local headless tests; see the [Auth guide](../auth.md).

## See also

- Group: **Accounts & Safety** ([antibot](antibot.md), [ban](ban.md), [jail](jail.md))
- [Config reference](../../reference/nexus.md)
