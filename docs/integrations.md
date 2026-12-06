# Ecosystem Integrations

Zaynr-Ecosystem connects **BlockProt Reloaded**, **Zelly's Nexus**, **Zelly's Guard**, and an optional client mod while ensuring each component degrades safely when siblings are absent.

## Plugin stack and boot load order

Declared in `paper-plugin.yml`:

1. **`BlockProtReloaded`** loads **before** `ZellysNexus` (`load: BEFORE`, `required: false`).
2. **`Floodgate`** (if installed) loads **before** `ZellysGuard`.
3. **`ZellysNexus`** loads **before** `ZellysGuard` (`load: BEFORE`, `required: false`).
4. **`ZellysGuard`** starts last and connects to `BlockProtReloaded`, `ZellysNexus`, and optional hooks.

## BlockProt Reloaded bridge (`use_menus: true`)

- **Direct menu requirement (`use_menus: true`):** Guard's `/zg blockprot [admin]` command and the client mod's `K` -> Protection -> `BlockProt` button open BlockProt Reloaded's menus through `/bp user` / `/bp admin`, which require `use_menus: true` in `plugins/BlockProtReloaded/config.yml`.
- **Startup warning and `/zn recommended`:**
  - If `use_menus` is `false`, Zelly's Guard's `IntegrationsModule` logs a startup warning: `[ZellysGuard] Los menús de BlockProt están desactivados. Pon use_menus: true en plugins/BlockProtReloaded/config.yml.` (verified in local Paper 26.3 server logs).
  - Running `/zn recommended all` or `/zn recommended modules` (or `/zg recommended`) applies recommended ecosystem defaults and runs `/bp recommended`, which sets `use_menus: true`.
  - Only `/zn recommended` accepts `exclude <plugin ...>` (e.g., `/zn recommended all exclude bpr`); `/zg recommended` cascades directly to Nexus and BlockProt Reloaded without `exclude` and rejects it.

## Behavior when plugins are absent

| Scenario | Observed behavior |
|---|---|
| **Zelly's Guard without BlockProt Reloaded** | Claims, protection stones, regions, combat, PvP, and graves continue working normally. the console shows an installation notice when `blockprot_recommendation: true`; `/zg blockprot` reports BlockProt Reloaded is unavailable. |
| **Zelly's Guard without Zelly's Nexus** | Guard renders all menus natively via Paper Dialogs and Floodgate forms; Nexus language sync (`nexus.follow_language`), the Nexus hub entry (`nexus.integrate_command_and_menu`), and the client mod `ui/v1` bridge are inactive. |
| **Zelly's Nexus without Zelly's Guard** | Auth, AntiBot, Chat, Clans, Inventory, ItemEdit, Homes, Warps, Ban, Join, Tab, and Toolkit work normally; the Guard hub shortcut does not register. |
| **Without Floodgate / Geyser** | Java players use Paper Dialogs (or the client mod over `ui/v1`) and regular auth paths; Floodgate forms and Bedrock auto-login (`auto-login-bedrock`) are never triggered. |
| **Without the client mod (Java)** | Players use standard Paper Dialogs and server commands (`/zn`, `/zg`, `/bp`) with full gameplay parity. |

## Locks inside claims

| Installed | What you get |
|---|---|
| Guard and BlockProt Reloaded | Locks follow the claim, a Locks button in its menu, locks move with a transferred claim, and the `protected-blocks` flag |
| Guard without BlockProt Reloaded | No Locks button; `protected-blocks` covers the configured materials and groups |
| BlockProt Reloaded without Guard | BlockProt shows no claim line; its other integrations are unchanged |
| Guard with an older BlockProt Reloaded | Only the menu link and one console notice |

Claim settings: [Claims](guard/modules/claims.md).

## Multiverse-Core status

Both `ZellysNexus` (`WorldProfileService`) and `IntegrationsDialog` include reflection code to query `Multiverse-Core` world aliases (`v2-4` and `v5` fallback signatures) and unit tests using mock lookup overrides (`WorldProfileServiceTest`, `IntegrationsDialogTest`). Because no `Multiverse-Core` jar exists in the local test environment, Multiverse-Core compatibility is **implemented in code with mock tests, not verified against a real Multiverse-Core jar**.

## Geyser and Floodgate prerequisites

When `auto-login-bedrock: true` is active in `ZellysNexus` (`modules/accounts/auth/config.yml`), verify the following Geyser and Floodgate settings:

- Set `auth-type: floodgate` in Geyser `config.yml` (never `offline`).
- Copy the same Floodgate `key.pem` to Geyser (and across proxy and backend servers).
- On Velocity or BungeeCord proxies, set `send-floodgate-data: true` in Floodgate's proxy configuration so backend servers receive authenticated `FloodgateApi` sessions.
- Keep Floodgate's `username-prefix` (default `.`) consistent so offline Java accounts cannot collide with Bedrock usernames.
