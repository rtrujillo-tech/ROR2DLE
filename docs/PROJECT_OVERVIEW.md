ROR2DLE — Project Overview
1. Project Identity

Project name: ROR2DLE
Application type: Browser-based guessing game
Game inspiration: Risk of Rain 2
Primary purpose: Challenge players to identify a hidden Risk of Rain 2 item using descriptions and attribute-based guesses.

2. Core Gameplay

ROR2DLE is an item guessing game.

The player:

Receives a description or riddle describing a hidden item.
Searches for items by name.
Selects an item to submit a guess.
Receives feedback comparing the guessed item against the hidden item.
Repeats until the correct item is identified.

The intended game instructions currently describe six guesses, although the supplied JavaScript has a temporary testing limit of 1,000 guesses. This discrepancy needs to be resolved.

3. Existing Application Features

The supplied source code includes:

Item search and autocomplete.
Item images.
Random item selection for testing.
A daily seeded selection implementation that is currently commented out.
Item descriptions and riddles.
A seven-column comparison grid.
Exact and partial matching.
Rarity-based cell colors.
Higher/lower rarity indicators.
A sliding notification banner.
How to Play modal.
Statistics modal (currently a placeholder).
Duplicate guess prevention.
4. Visual Identity

The established visual direction is a Risk of Rain 2-inspired interface.

Existing design elements include:

Bombardier custom font.
Dark atmospheric background.
Cyan highlights and glowing text.
Custom rarity colors.
Angular or clipped button and grid designs.
Dark translucent panels.
Image-based item cells.
Tailwind CSS utilities.

The original visual identity must be preserved during future development.

5. Existing Data Structure

The application loads item information from:

./assets/items.json

The supplied JavaScript references these item properties:

name
description
image_url
tier
category
stack
dlc
type
unlock

The exact JSON schema and completeness of the dataset have not yet been independently verified.

6. Development Philosophy

The project should be developed incrementally.

Priorities:

Preserve existing functionality.
Maintain the established visual identity.
Ensure accurate gameplay comparisons.
Improve reliability and error handling.
Add new features without introducing regressions.
Maintain clean, understandable code.

Never replace the existing application with a simplified recreation unless explicitly requested.

7. Current Development Status

The project has an existing HTML/CSS/JavaScript implementation.

The supplied source has known issues requiring review and correction.

The application architecture has not yet been formally modularized or documented beyond the supplied source.

Do not assume that planned features are already implemented.