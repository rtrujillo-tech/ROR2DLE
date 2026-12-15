ROR2DLE — Technical Architecture
1. Current Architecture

ROR2DLE is currently understood to be a browser-based application using:

HTML for structure.
CSS for styling.
JavaScript for game logic.
Tailwind CSS for utility styling.
JSON for item data.
Local assets for images, fonts and backgrounds.

The supplied implementation places HTML, CSS and JavaScript in a single HTML document.

Whether the actual project has subsequently been split into multiple files must be verified before making architectural changes.

2. Current Resource Structure

The supplied HTML references the following resources:

./assets/items.json
./assets/fonts/BOMBARD_.ttf
./assets/ror2-bg.webp

Item images are referenced through the image_url property in the JSON dataset.

The exact directory structure must be verified against the actual project files.

3. Application Components
User Interface

Responsible for:

Header and title.
Search input.
Autocomplete results.
Guess comparison grid.
Notification banner.
How to Play modal.
Statistics modal.
Item Data Management

Responsible for:

Loading items.json.
Storing the item collection.
Selecting the secret item.
Providing item information to gameplay functions.
Search System

Responsible for:

Reading search input.
Filtering item names.
Displaying autocomplete results.
Submitting selected items as guesses.
Guess Evaluation

Responsible for:

Preventing duplicate guesses.
Comparing item names.
Comparing rarity.
Comparing categories.
Comparing stacking information.
Comparing DLC.
Comparing item activity/type.
Comparing unlock requirements.
Determining exact and partial matches.
Feedback System

Responsible for:

Applying comparison colors.
Displaying rarity indicators.
Updating the guess grid.
Displaying win or loss notifications.
Game State

Currently includes:

itemsData
secretItem
guessCount
previousGuesses

Additional persistent statistics and game-state management have not been verified.

4. Existing Data Dependencies

The supplied implementation expects an item dataset containing:

name
description
image_url
tier
category
stack
dlc
type
unlock

Before changing data structures, inspect the actual items.json file.

Do not rename or remove properties without checking every dependent function.

5. Architecture Rules
Preserve existing application behavior.
Avoid unnecessary dependencies.
Keep gameplay logic separate from presentation where practical.
Avoid duplicating comparison logic.
Keep item data definitions consistent.
Use clear function and variable names.
Ensure all referenced functions and CSS classes exist.
Check all DOM references after changing element IDs.
Avoid introducing incompatible changes to the JSON schema.
6. Proposed Future Architecture

A possible future structure is:

text
ROR2DLE/
├── index.html
├── css/
│   └── styles.css
├── js/
│   ├── app.js
│   ├── game.js
│   ├── search.js
│   ├── comparison.js
│   └── data.js
├── assets/
│   ├── items.json
│   ├── fonts/
│   └── images/
└── docs/
    ├── PROJECT_OVERVIEW.md
    ├── ARCHITECTURE.md
    ├── DESIGN_REQUIREMENTS.md
    └── DEVELOPMENT_LOG.md


IMPORTANT: This is a proposed structure, not the current verified structure.

Do not restructure the project automatically. First evaluate whether modularization is worthwhile and obtain approval.

7. Technical Decisions

The architect must document significant architectural decisions and their reasoning.

The coding assistant must follow approved architectural decisions.

When existing implementation details are unknown, request the relevant source files rather than making assumptions.