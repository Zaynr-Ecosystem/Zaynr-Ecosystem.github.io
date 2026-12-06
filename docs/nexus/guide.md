# Player guide

`/zn guide` teaches players how the server works, one topic at a time. It is part of the core
plugin, not a module: there is nothing to enable besides `guide.enabled` in `config.yml`.

Topics: welcome, menu, auth, teleport, homes, warps, clans, chat, economy, trades, tab, jail, ban, claims (only
when Zelly's Guard is installed), your data and wiki. A topic is listed only when the module it describes is active.
The text comes from the language files (`guide.topic_<id>_title` and `guide.topic_<id>_text`,
English and Spanish).

## Fresh install

Only `ban`, `inventory` and `itemedit` start on: staff tools that players do not notice. Login,
homes, warps, clans and the rest stay off until you turn them on in `/zn config` or run
`/zn recommended modules`. Topics for modules that are off are hidden.

## Command

| Command | Does | Permission | Default |
|---|---|---|---|
| `/zn guide` | Opens the guide the way `guide.mode` says. | `zn.guide` | Everyone |
| `/zn guide <topic or number>` | Opens one topic (chat and dialog modes). | `zn.guide` | Everyone |
| `/zn guide done` | Removes the guide book from the player (the link on its last page). | `zn.guide` | Everyone |

The main menu shows a **Server guide** button to players with `zn.guide`.

<figure class="zp-shot" markdown>
![Guide dialog with the index of topics (Vanilla)](../assets/images/shots/en/guide-index.png)
<figcaption>Guide index · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Guide dialog with the index of topics (Mod)](../assets/images/shots/en/guide-index.mod.png)
<figcaption>Guide index · Mod</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Guide dialog showing one topic with the wiki and try buttons (Vanilla)](../assets/images/shots/en/guide-topic.png)
<figcaption>Guide topic · Vanilla</figcaption>
</figure>

<figure class="zp-shot" markdown>
![Guide dialog showing one topic with the wiki and try buttons (Mod)](../assets/images/shots/en/guide-topic.mod.png)
<figcaption>Guide topic · Mod</figcaption>
</figure>

## Delivery

`guide.mode` in `config.yml`:

- `dialog` (default): an index screen, then one short screen per topic (Bedrock gets forms). Each topic has a **Try it now** button that runs the matching command (when there is one), a **Read more on the wiki** button that opens the matching wiki page in the server language (`/es/` for Spanish), and Previous, Next and Index buttons.
- `chat`: an index of clickable topics; each topic has previous, index and next links.
- `book`: a written book with an index page and a page per topic. The player keeps it until
  they remove it.

## Settings

| Key | Default | Notes |
|---|---|---|
| `guide.enabled` | `true` | Turns the guide off completely. |
| `guide.mode` | `dialog` | `dialog`, `chat` or `book`. |
| `guide.wiki_buttons` | `true` | Shows the **Read more on the wiki** button. |
| `links.wiki-base` | `https://zaynr-ecosystem.github.io/` | Wiki address the buttons build their links from. |
| `guide.offer_on_first_join` | `true` | Shows the guide once to a player who joins for the first time (a dialog; a clickable line in chat mode). It is remembered in `data/setup-state.yml`, so restarts, module changes and rejoining never show it again. |
| `guide.offer_delay_ticks` | `100` | Wait before the offer (20 ticks = 1 second). |
| `guide.book.lock` | `true` | The book cannot be dropped, put in containers or item frames, and is not kept on death. |
| `guide.book.remove_when_finished` | `true` | The last page gets a link that removes the book. |
| `guide.book.max_requests` | `3` | Books one player can be given. `0` is unlimited. |
| `guide.book.cooldown_seconds` | `300` | Wait between two books. |

A player who already holds the book gets it reopened without using a request. The book request count is stored on the player, so it survives restarts.

All of these are also in the config editor (`/zn config`, Global Settings).
