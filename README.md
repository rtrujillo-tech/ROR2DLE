# ROR2DLE

> A daily, browser-based item guessing game fusion of *Risk of Rain 2* and *Wordle*. Every day,
> a hidden item is selected at random from the ROR2 item database, scraped from the [ror2wiki](https://riskofrain2.wiki.gg/).
> Take a guess and use the attributes available to you to find the hidden item!

[![Live](https://img.shields.io/badge/live-ror2dle.duckdns.org-brightgreen)](https://ror2dle.duckdns.org)
![Stack](https://img.shields.io/badge/stack-vanilla_JS_·_Tailwind_CSS-blue)
![Deployment](https://img.shields.io/badge/deploy-Docker_·_Traefik-lightgrey)

![screenshot](assets/images/ror2dle-screenshot.png)

## What It Is

[ROR2DLE](https://ror2dle.duckdns.org/) challenges players to identify a hidden *Risk of Rain 2* item. Every day, a random
item is chosen from json produced by a SQL database. The user is given **five
attributes** — rarity tier, item color, stack behavior, DLC source, and item category — every 
time they input a guess. Exact matches, partial matches, higher/lower rarity
arrows, and rarity-colored cells give visual feedback after each attempt.

- 🧠 **Daily-seeded challenge** — one shared puzzle per day
- 🔍 **Item search with autocomplete** — find items by name as you play
- 🎨 **Custom visual identity** — Bombardier display font, dark atmospheric
  background, cyan glow effects, and rarity-tiered color coding modeled after
  the game's own UI
- ⚙️ **Zero framework dependencies** — pure HTML, CSS, and JavaScript; Tailwind
  CSS utilities only for styling

## ⚠️ Disclaimer

ROR2DLE was a fun passion project me and my friends made, and was largely architected by my self-hosted instance of Qwen4-35B-A3B on my RTX 4070. The website itself is hosted via a docker container behind my traefik reverse proxy. I was guiding the model and not letting it run rampant, and often had to get hands on with the code myself as a 35 billion parameter model is not perfect at programming, although mostly passable. That said, the code isn't perfectly polished; bug reports and PRs are welcome and genuinely appreciated!

## Highlights (for reviewers)

| Area | What Was Built |
|---|---|
| **Frontend** | Vanilla JavaScript game engine: search/autocomplete, guess evaluation, exact & partial matching logic, duplicate-guess prevention, animated comparison grid |
| **Data** | Curated JSON dataset (name, description, image, tier, category, stack, DLC, type, unlock) powering search, comparison, and UI rendering |
| **DevOps** | Containerized with Docker (`nginx:alpine`), orchestrated with `docker-compose`, served publicly through a self-hosted **Traefik** reverse proxy with automatic Let's Encrypt TLS |
| **UI/UX** | Risk of Rain inspired font and rarity colors (Void, Legendary, Lunar, Boss, Elite…), staggered grid animations, notification banner, How-to-Play and Statistics modals |

## 📁 Project Structure

- **[index.html](./index.html)** — markup + game UI
- **[script.js](./script.js)** — search, seeding, guess evaluation
- **[style.css](./style.css)** — Tailwind utilities + custom styling
- **[data/items.json](./data/items.json)** — item dataset (name, tier, category, stack, DLC…)
- **[assets/](./assets)** — Bombardier font, item art, background
- **[Dockerfile](./Dockerfile)** — nginx:alpine image build
- **[docker-compose.yml](./docker-compose.yml)** — Traefik-integrated deployment

## ✨ Features

- 🧠 **Daily-seeded challenge** — one shared puzzle per day
- 🔍 **Autocomplete item search** over a curated JSON dataset
- 🎨 **ROR2-inspired visual identity** — Bombardier font, dark atmospheric theme, cyan glow
- ⚙️ **Zero frameworks** — pure HTML/CSS/JS with Tailwind utilities only

## 🎮 How to Play

1. **Guess an item!** — every day, a hidden item is chosen. Guess one at random to start yourself off and get some clues. 
2. **Search** — type in more item names based on what breadcrumbs the game gives you, trying to deduce the secret item in as few guesses as possible.
3. **Read the feedback** — each guess is scored across **five attributes**: rarity tier, item color, stack behavior, DLC source, and category.
   - ✅ green = exact match
   - 🟠 orange = partial match
   - ↕ arrows = the true item's value is higher or lower than your guess (only applies to Common, Uncommon, Legendary, and Boss items. Boss items and Legendary items are given equal rarity weight, and void items keep the rarity of the item they corrupt.)
4. **Deduce & repeat** — narrow it down until the grid lights up. Win in as few guesses as you can. If you get stuck, use the hints available to you to solve it!

## 🧰 WIP

- 📊 **Guess statistics** - tracking per player guess history, average guesses, etc.
- 🎼 **Guess that soundtrack** - Guess the title of the given soundtrack based on snippets of the song
- 👹 **Guess that silhouette** - Guess which enemy is hidden in shadow
- 👥 **Size it up!** - [magnitudle](https://magnitudle.com/) inspired size-it-up type game
- ...and more!

## 🚧 Known Problems

- In their current form, Hints are fairly weak and useless. Switching out unlock hint for rarity and adding a color hint
- Some items have edge case problems when scraping from the wiki, this is why the [scraper](.assets/scraper) folder is a mess of python scripts, and often time requires manual intervention. Database parsing is fragile.
- 'Lunar Equipment' should not be a rarity as it only applies to Spinel Tonic as of right now, and is either too easy or too hard to guess depending on the situation.
- As the 'Unlock' hint gets removed, the database and json need to be updated to remove the now deprecated 'Unlock' column of their info tables.
- Need to add colored backgrounds for Elite Aspects, Pages, and other obscure items
- Need to update the docs directory with more present-day information about the game, docs are still in early iterations of the game
- Need to add a 'You Win!' screen that does not allow item searching after victory
- Need to add adjustments to the 'How to Play' section of the game
- Change the game guessing logic to no longer require a guess limit of 1000 that was previously there for testing purposes

---

<div align="center">

*Built by [Raul Trujillo](https://www.linkedin.com/in/raul-trujillo-487924428/) — EE student at FIU*

⭐ Star the repo if ROR2DLE helps you brush up on your RoR2 knowledge!

</div>
