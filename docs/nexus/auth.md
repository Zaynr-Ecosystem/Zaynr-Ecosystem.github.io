# Authentication (`auth` module)

The `auth` module of Zelly's Nexus provides account registration, password login, automatic verified Bedrock and Mojang premium onboarding, pre-login quarantine, and optional two-factor security.

## Pre-login gate

`/zn auth logout`, `unregister` and `delacc` put the player straight back behind this gate: the same message, effects, time limit, action bar reminder and login form.

The login reminder appears in chat once per join; the repeats go to the action bar, so the chat is not flooded.

While `enabled: true` in `modules/accounts/auth/config.yml` (default):

- Unauthenticated players are confined in an isolated void world (`isolated-world.enabled: true`, `isolated-world.name: "nexus_auth"`) and receive configured security effects (`blindness`, `slowness`, `invulnerability`).
- Movement, block breaking/placing, interaction, item drops/pickups, damage, and inventory clicks are blocked until authenticated; chat is blocked while `security-effects.mute-chat: true` (default).
- By default, `/zn`, `/zn menu`, `/zn help`, `/zn auth` work before login alongside any entry in `allowed-commands` (multi-word commands supported). Inside `/zn auth`, only `login`, `register`, `recover`, `recovery reset`, `form`, and `menu` are permitted pre-login.
- Credentials passed to `login`, `register`, `setpassword`, `changepassword`, `recovery`, `pin`, `totp`, and `unregister` under `/zn auth`, and the access code of `admin reset`, `admin resetcancel` and `admin forcelogin`, are masked as `***` in the server console log.
- If the `auth` module fails to load on startup while `enabled: true`, every join is refused until the next restart restores it.

## Verified Bedrock auto-account and notice

With `auto-login-bedrock: true` and `auto-register-bedrock: true` (both default `true`):

1. **First join through Floodgate:** When Floodgate verifies the Bedrock player's session (`FloodgateSupport.isFloodgateId` / `identify`) and no Nexus account exists for that UUID, Nexus creates the account automatically tied to the Bedrock identity and marks it logged in.
2. **First-join notice:** Immediately after auto-creating the Bedrock account, Nexus displays the localized first-join notice (`auth.bedrock_auto_created` in `en` and `es`) telling the player in plain words that an account was created automatically, tied to their Bedrock identity, and how to set an optional password (`/zn auth setpassword <password>` or `/zn -> Account`). The notice is sent on first join only.
3. **Subsequent joins:** Existing Bedrock accounts log in automatically on subsequent joins without repeating the first-join notice.
4. **Linked Bedrock accounts:** Follow `bedrock.linked-accounts: true` (default). When set to `false`, linked accounts fall back to the regular password flow.
5. **Offline impostor isolation and Floodgate absence:** Accounts are keyed strictly by UUID string (`AuthService.users`). Offline Java clients using a Floodgate-style prefix such as `.PlayerName` receive an offline v3 UUID, fail Floodgate verification, fail Mojang premium verification, and stay isolated inside `nexus_auth`. When Floodgate is absent, Bedrock auto-login never runs. Note: unit and integration tests verify this flow cleanly; live Floodgate/Geyser join remains unverified until an owner playtest.
6. **Required Geyser and Floodgate prerequisites:** `auto-login-bedrock: true` is safe only when Geyser authenticates Bedrock sessions through Xbox Live and Floodgate verifies them:
   - Set `auth-type: floodgate` in Geyser `config.yml` (never `offline`).
   - Copy the exact same Floodgate `key.pem` to Geyser (and across proxy and backend servers).
   - On Velocity or BungeeCord proxies, set `send-floodgate-data: true` in Floodgate's proxy configuration so backend servers receive authenticated `FloodgateApi` sessions.
   - Keep Floodgate's `username-prefix` (default `.`) consistent so offline Java accounts cannot collide with Bedrock usernames.
7. **Staff password requirement:** With `require-password-for-staff: true` (default), operators (`isOp()`) and accounts holding `zn.admin` or `zn.auth.admin` are excluded from Bedrock and Mojang premium auto-login and must authenticate with a password.

## Mojang premium auto-register

With `auto-login-premium: true` and `auto-register-premium: true` (both default `true`):

- Online-mode servers, trusted proxies (`premium.proxy-trust: true`), and verified Mojang session lookups (`premium.direct-verification: true`, `premium.fail-closed: true`) automatically create an account on first join and log the player in, showing a first-join notice explaining how to set an optional password (`/zn auth setpassword`).
- Unverified connections claiming a known Mojang premium username follow `premium.name-protection`: `kick` in default `modules/accounts/auth/config.yml` (internal fallback `password` if omitted). With `password`, a player who has no account yet is asked to register, and one who has it is asked to log in. Live Mojang online-mode joins are only verifiable on an online-mode playtest server.
- Note on `premium.direct-verification`: the shipped default remains `true` pending live Mojang online-mode playtest verification (playtest step 7 decides whether it stays enabled by default). A change applies at once.

## Player security features

The registration screen and the "Password too short" message show the current minimum, so players know what to type.

| Feature | Command | Summary |
|---|---|---|
| Register / Login | `/zn auth register <pw>`, `/zn auth login <pw> [totp] [pin]` | Password length `min-password-length: 8` to `max-password-length: 64`, max failures `5`, lockout `60s` |
| Set / Change password | `/zn auth setpassword <pw>`, `/zn auth changepassword <old> <new>` | Sets a password on auto-created accounts or changes an existing password |
| Session memory | `/zn auth remember <on\|off>` | Remembers login sessions for `session-hours: 12` by matching address |
| Recovery code | `/zn auth recovery generate <password>`, `recovery reset <code> <newPassword>`, `recovery status`, `/zn auth recover` | One-time recovery code; see [Account recovery](#account-recovery) |
| Secondary PIN | `/zn auth pin set <pin>`, `/zn auth pin verify <pin>`, `/zn auth pin reset <password>` | Optional second step, digits only (`pin.min-length` 4 to `pin.max-length` 8) |
| TOTP 2FA | `/zn auth totp setup`, `/zn auth totp confirm <code>`, `/zn auth totp disable <password>` | Time-based one-time password authenticator; a code works once |

## Account recovery

Two ways back in when a password is forgotten. Neither needs an e-mail address or an outside service.

| Method | Who | How |
|---|---|---|
| Recovery code | The player, beforehand | `/zn auth` > Recovery code (asks the current password), or `/zn auth recovery generate <password>`. A 16-character code is shown once with a **Copy code** button. Write it down. |
| Admin code | An admin, on request | `/zn auth admin reset <player> <accessCode>`, or `/zn auth` > Reset access. A code valid for 15 minutes is shown to the admin once, who gives it to the account owner. |

To use a code the player picks **I cannot sign in** on the login form (also on the client mod login screen), or types `/zn auth recover`, then enters the code, a new password and its repeat on one screen. The command form is `/zn auth recovery reset <code> <newPassword>`. Dashes, spaces and capital letters in the code do not matter.

What a used code does:

- Sets the new password, removes the authenticator (TOTP) and the PIN (`recovery.clear-second-factor`), turns "remember me" off and ends the session.
- Works once. A wrong, used or expired code gets the same answer, and failed tries count toward the same lock as wrong passwords (`max-failed-attempts`, `lockout-seconds`).
- Changing the password cancels every code, so create a new one afterwards.
- At the next sign-in the player is told when the account was reset and, for an admin code, by whom.

The Account menu shows whether a code exists, when it was created and when one was last used (`/zn auth recovery status` in chat). Creating a new code replaces the old one. With `recovery.offer-after-register: true` a new player is offered a first code (with a **Later** button).

The recovery code is shown in a dialog, never in chat, except on clients that cannot show dialogs: there it appears in chat with a warning, because the chat may be kept in the client log. Sensitive actions (create a code, turn off the authenticator, remove the PIN) ask for the current password first.

### Delete your own account

`/zn auth` > **Delete my account** (last button, in red) asks your current password, then asks you to confirm. It does the same as `/zn auth unregister <password>`: your account is removed, you are signed out and you register again to come back. A wrong password changes nothing and counts toward the usual lock. To remove everything the server stores about you, an admin runs [`/zn data delete`](privacy.md).

### If you lose everything

You forgot the password and also lost the recovery code. Nexus has no e-mail recovery yet, so the way back is an admin of the server:

1. Ask an admin to reset your access, through a channel they already trust (in person, or your known Discord account).
2. The admin runs `/zn auth admin reset <your name> <accessCode>` (or **Reset access** in the Auth menu) and gives you the code. It is valid 15 minutes by default (`recovery.admin-code-minutes`).
3. At the login form press **I cannot sign in**, enter that code and a new password twice. Your authenticator and PIN are removed.
4. Sign in, then create a new recovery code from the Account menu and save it.

If no admin can help, the server owner can reset an operator account from the console. Without a code from an admin the account stays locked: nobody can read your old password.

### For admins

- Confirm who is asking through a channel you already trust before you issue a code, for example the player's own Discord account or someone who knows them in person. Anyone who holds the code can take the account.
- The code is shown once and is valid `recovery.admin-code-minutes` minutes. Nothing changes on the account until the player uses it; `/zn auth admin resetcancel <player> <accessCode>` removes it. Issuing another code cancels the previous one.
- The admin access code of [`/zn authdata`](privacy.md) is required. From the console no access code is needed. Operator accounts (op or `zn.auth.admin`) can be reset only from the console, nobody can reset their own account, and offline players can be reset.
- `/zn auth admin recovery [page]` (or Account > Recovery overview) lists which accounts have a code, when it was created and last used, and pending resets. It never shows a code.
- Every issue, cancel, use and failed access code is written to `logs/audit/auth-access-<date>.log` with the time, actor, target and outcome. Codes and passwords are never written to any log, and the server console masks the access code.

<figure class="zp-shot" markdown>
![Chat message refusing an access reset because the admin access code was not accepted (Vanilla)](../assets/images/shots/en/auth-reset-denied.png)
<figcaption>Reset refused · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Chat message refusing an access reset because the admin access code was not accepted (Mod)](../assets/images/shots/en/auth-reset-denied.mod.png)
<figcaption>Reset refused · Mod</figcaption>
</figure>

### Security notes

- A code has 80 random bits (16 characters, `recovery.code-length` 13 to 32) from a secure random source. It is stored only as a bcrypt hash, like a password, and compared in constant time.
- Every login, register, password, PIN and recovery input shows a short line telling players never to type their real name, address or phone number and never to reuse a real-life password (`warnings.personal-data`, on by default).
- The first version has no e-mail recovery. A player who lost both the password and the code asks an admin.

## Administration

Operators (`zn.auth.admin`) can run `/zn auth delacc <player>`, `premium [player]`, `passwordonly <player>`, `autodetect <player>`, `getlogs <player>`, `admin reload`, `admin purge [days]`, `admin forcelogin <player> <accessCode>`, `admin reset <player> <accessCode>`, `admin resetcancel <player> <accessCode>` and `admin recovery [page]`. All mode transitions write audit entries with the acting administrator and previous/new mode; forced sign-ins and resets are written to the access audit log. If the target player is offline, `premium`, `passwordonly`, `autodetect`, `getlogs` and `admin forcelogin` say so and change nothing.

### Account modes

Each account has a mode that controls how the extra connection check works. The password is always the base layer; a verified connection can be accepted as an additional convenience.

| Command | Effect |
|---|---|
| `premium [player]` | The connection is verified with Mojang, so the player skips the password. |
| `autodetect <player>` | Default. The server decides at each join whether the connection is verified. |
| `passwordonly <player>` | Always asks for the password, even for a verifiable connection. |


`delacc` removes only the account, online or offline. To delete everything about one person, use [`/zn data delete`](privacy.md).
