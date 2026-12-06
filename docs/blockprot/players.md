# For players

What you need to lock your blocks with BlockProt Reloaded.

- [How locking works](index.md#how-locking-works): place a chest, door or furnace and it is yours.
- [Player commands](commands.md#player-commands): `/bp user` opens your menu; `/bp help` lists the rest.

Examples: `/bp friends addall Alex` lets a friend open every block you own, `/bp stats` lists your protected blocks.

Your data: `/bp mydata` (or **My data** in the menu) shows what is stored about you and lets you export or delete it; see [Player data and privacy](privacy.md).

Server owners: see the [administrator section](admins.md).

## Locks inside claims

When a claim plugin that supports BlockProt is installed, the lock menu and block info show a line such
as `Claim: Base · locks in this claim: 3`. While you stand in that claim, your block list under
statistics has a button that switches between "In this claim" and "All".

With Zelly's Guard, claim trust opens the owner's locks, and the claim menu (`/zg claim locks`) lists the
blocks and opens this same lock menu. In someone else's claim, without Build trust, you cannot place or
lock protected blocks. See [Locks inside claims](../integrations.md#locks-inside-claims).

## Menu layout

In the dialog menus, actions that affect the whole list (add a friend, make public, search) are on
the first row. The last row is always `Prev | Home | Next`; a page button with nowhere to go is grey.
Removing a friend asks for confirmation, in Java and Bedrock. In the friend list of a protected
entity, the name switches the manager role and the red button removes that friend.

## Pictures in menus

Block lists and block or entity settings show a picture of the block next to its name, and friend lists
show each player's head. A block without a picture shows its name only. This needs a Java client on
1.21.9 or newer; older clients see the same menus as plain text. Bedrock forms show pictures for
containers and workstations in the lockable block lists. Confirmation screens cannot be closed with
Escape: choose Confirm or Cancel. The menus are laid out for GUI Scale 3.

A menu without pages shows its buttons together in one or two columns, ending with `Home`. Menus with
pages use three columns with the `Prev`, `Home`, `Next` row.

## Chat messages

Chat lines from BlockProt Reloaded start with `[BPR]`; in listings it is on the first line. Short messages
such as "no permission" appear in the action bar unless the server changes the channel, see
[Message delivery](configuration.md#message-delivery).

## Adding a friend by name

On Java, the search button closes the dialog; type the name in chat within 15 seconds, or type the cancel word
shown in the action bar prompt. On Bedrock, a form asks for the name. A close match is enough.

## Bedrock

Players joining through Geyser and Floodgate get forms instead of dialogs. They include making a block public
and the custom permissions of each friend.
