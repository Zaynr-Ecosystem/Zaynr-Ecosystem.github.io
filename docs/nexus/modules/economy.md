---
title: Economy
zp_module: economy
zp_plugin: nexus
zp_group: "Travel & Economy"
zp_enabled: "true"
zp_file: modules/travel/economy/config.yml
zp_where: "/zn config economy"
---

# Economy

Player balances with payments, top balances, staff adjustments and a Vault economy provider, so shops and other plugins that use Vault can read and change balances.

## Summary

- **Plugin:** `ZellysNexus`
- **Configuration file:** `modules/travel/economy/config.yml`
- **Default `enabled` state:** `false` (turn it on in the file or with `/zn config`)
- **Commands:** `/zn economy` (opens the menu), `/zn economy balance [player]`, `/zn economy pay <player> <amount>`, `/zn economy paytoggle [on|off]`, `/zn economy baltop [page]`, `/zn economy eco <give|take|set> <player> <amount>`, `/zn economy help`. With `use-menus` on, the short root forms (`/zn pay`, `/zn balance`...) also work.
- **Permissions:** `zn.economy.balance`, `zn.economy.pay`, `zn.economy.baltop` (everyone); `zn.economy.balance.others`, `zn.economy.admin` (operators)
- **Interfaces (Menus / Dialogs / Bedrock Forms):** Economy dialog (`/zn economy` or the Economy button in the main menu): shows the balance, a Pay form with a dropdown of online players and an amount field, and a Top balances button.
- **Storage:** `data/travel/economy/balances.yml` (written to a temporary file first and then moved into place, so a crash never leaves a half-written file)
- **Placeholders:** `%znexus_balance%` (formatted with the currency name), `%znexus_balance_raw%` (plain number)

## Behaviour

- Every player gets an account with `starting-balance` the first time they join while the module is on.
- `/zn pay` refuses amounts below `min-pay`, payments to yourself, payments larger than the balance and payments that would push the receiver over `max-balance`, and payments to players who turned payments off with `/zn paytoggle` (stored as `accepts-pay: false` in `balances.yml`). The receiver is told when online.
- `/zn eco give` and `take` need a positive amount; `set` accepts zero.
- Amounts accept a dot or a comma as decimal separator.
- With Vault installed and `vault-provider: true` (default `false`), Nexus registers itself as the Vault economy provider at normal priority; banks are not supported.
- The Integrations screen lists the economy and shop plugins it detects (Vault, EssentialsX, CMI, ShopGUIPlus, ChestShop and similar), so you can see what can read or change balances.
- bStats reports whether the module is on through the `economy` chart.

## Configuration keys (`modules/travel/economy/config.yml`)

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Module switch |
| `starting-balance` | `decimal` | `0` | Balance given the first time a player joins while the module is on |
| `decimal-places` | `integer` | `2` | Decimal places kept for every amount (0 to 8); extra digits are cut, never rounded up |
| `max-balance` | `decimal` | `1000000000000` | Highest balance an account may hold |
| `min-pay` | `decimal` | `0.01` | Smallest amount accepted by `/zn pay` |
| `baltop-size` | `integer` | `10` | Entries per page of `/zn baltop` (1 to 100) |
| `vault-provider` | `boolean` | `false` | Register Nexus as the Vault economy provider when Vault is installed |
| `symbol` | `string` | empty | Short symbol used by the `{symbol}` placeholder of `format` (for example `$`) |
| `format` | `string` | `{amount} {currency}` | How an amount is written. Placeholders: `{amount}`, `{symbol}`, `{currency}` |
| `currency.singular.<lang>` | `string` | `en: Coin`, `es: Moneda` | Currency name used for exactly 1, per language code |
| `currency.plural.<lang>` | `string` | `en: Coins`, `es: Monedas` | Currency name used for every other amount |
