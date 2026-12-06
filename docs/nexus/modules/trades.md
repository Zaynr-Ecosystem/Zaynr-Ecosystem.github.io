---
title: Trades
zp_module: trades
zp_plugin: nexus
zp_group: "Travel & Economy"
zp_enabled: "true"
zp_file: modules/travel/trades/config.yml
zp_where: "/zn config trades"
---

# Trades

Player to player exchange of items and money on the Nexus economy. Both players see both offers, mark themselves ready and confirm; the swap happens all at once or not at all.

## Summary

- **Plugin:** `ZellysNexus`
- **Configuration file:** `modules/travel/trades/config.yml`
- **Default `enabled` state:** `false` (turn it on in the file or with `/zn config`)
- **Commands:** `/zn trade [<player>|accept|deny|cancel|toggle|menu|add [amount]|remove [all]|money <amount>|ready [off]|confirm|log]`
- **Permissions:** `zn.trade` (everyone), `zn.trade.admin` (operators; opens the trade log)
- **Interfaces (Menus / Dialogs / Bedrock Forms):** the Trade button in the main menu, or `/zn trade`
- **Storage:** `logs/trades.log`, one line per completed trade. Whether a player refuses requests is saved with the player's own data.
- **Money:** needs the [economy module](economy.md) on and `allow_money: true`. Without it the trade screen has no money button.

## Example

1. Alice runs `/zn trade Bob` (or Main menu > Trade > New trade).
2. Bob gets a dialog and a chat line with **Accept** and **Deny**.
3. Both add stacks with **Add items** and, if they want, **Set money**.
4. Both press **Ready**. After 3 seconds **Confirm** unlocks.
5. Both press **Confirm**. Items and money change hands.

## Behaviour

- Offered items stay in their owner's inventory until the swap, so cancelling, logging out or a server crash cannot lose them.
- Any change to either offer clears both **Ready** marks. A button on an out-of-date screen is refused, so an offer cannot be switched just before someone presses Ready or Confirm.
- The swap is refused, and nothing moves, when an offered stack is no longer in its slot (it is taken out of the offer: add it again), when a receiver has no room (nothing is ever dropped on the ground), or when the money is missing or would pass the receiver's maximum balance.
- Only the difference between the two money offers moves, but each player must have the full amount they offer.
- Items can come from the hotbar and the main inventory, not from armour or the off hand.
- A trade is cancelled when a player logs out, takes damage, teleports, changes world, moves farther than `max_distance`, or when `timeout_seconds` pass.
- After a completed trade both inventories and the balances are saved immediately.
- Blocked materials are checked on the offered stack itself, not on what a shulker box or bundle holds.
- Closing the trade screen does not cancel the trade: `/zn trade menu` opens it again.

## Commands

| Command | Same as the menu button | What it does |
|---|---|---|
| `/zn trade <player>` | New trade | Sends a request to a nearby player |
| `/zn trade accept`, `deny` | Accept request, Deny request | Answers the pending request |
| `/zn trade toggle` | Requests: on/off | Accepts or refuses requests |
| `/zn trade` or `menu` | Trade | Opens the trade screen, or the trade menu |
| `/zn trade add [amount]` | Add items | Offers the held stack, or part of it |
| `/zn trade remove [all]` | Add items (click again), Clear my offer | Takes back the held stack, or the whole offer |
| `/zn trade money <amount>` | Set money | Sets the money you offer (`0` for none) |
| `/zn trade ready [off]` | Ready, Not ready | Marks or unmarks yourself |
| `/zn trade confirm` | Confirm | Confirms; the swap runs when both have |
| `/zn trade cancel` | Cancel trade | Ends the trade |
| `/zn trade log` | Trade log | Latest completed trades (`zn.trade.admin`; also from the console) |

## Configuration keys (`modules/travel/trades/config.yml`)

Every key is editable in game: `/zn config` > Trades, or the **Module settings** button of the trade menu.

| Key | Type | Default | Description |
|---|---|---|---|
| `enabled` | `boolean` | `false` | Module switch |
| `max_distance` | `decimal` | `10.0` | Farthest the players may be apart, in blocks; `0` = no limit (same world still required) |
| `timeout_seconds` | `integer` | `120` | How long a request stays open and how long a trade may last (at least 10) |
| `confirm_delay_seconds` | `integer` | `3` | Wait between both being ready and Confirm unlocking |
| `request_cooldown_seconds` | `integer` | `10` | Wait before the same player sends another request |
| `allow_money` | `boolean` | `true` | Allow money in trades (needs the economy module) |
| `blocked_items` | `list` | `BEDROCK`, `BARRIER`, command blocks, `STRUCTURE_BLOCK`, `STRUCTURE_VOID`, `JIGSAW`, `DEBUG_STICK` | Materials that can never be offered |
| `worlds` | `list` | `*` | Worlds where trading works; `*` = every world |
| `log_view_lines` | `integer` | `20` | Newest log lines shown by the trade log (1 to 200) |
