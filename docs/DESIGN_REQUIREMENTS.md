ROR2DLE — Design and Gameplay Requirements
1. Visual Design Philosophy

ROR2DLE should maintain a dark, atmospheric, futuristic interface inspired by Risk of Rain 2.

The interface should feel cohesive, polished and game-like.

The original design must not be simplified into a generic HTML guessing game.

2. Typography

Primary font:

Bombardier

Font resource:

./assets/fonts/BOMBARD_.ttf

Fallback:

sans-serif

Headings and buttons use uppercase styling and prominent text shadows.

3. Color Palette

The original CSS defines the following rarity colors:

Rarity	Background	Border
Common	#3b4b59	#7a8d9f
Uncommon	#157a3c	#4ade80
Legendary	#b91c1c	#f87171
Boss	#fcf821	#f2d541
Void	#d503ff	#000000
Lunar	#0284c7	#38bdf8
Equipment	#c2410c	#fb923c
Hallowed	#7403ff	#fd85ff

Additional colors:

Correct match: #15803d
Partial match: #b45309 background
Cyan accent: #05d9e8
Default background: #435462

These colors should remain configurable through CSS custom properties.

4. Background and Panels

Original background resource:

./assets/ror2-bg.webp

The body uses a dark overlay over the background image.

Panels use:

Dark translucent backgrounds.
Subtle blue borders.
Inset cyan shadows.
5. Buttons and Grid Cells

Buttons and grid cells share a custom visual design.

Requirements:

Angular clipped corners.
Solid colored outer borders.
Darker inner backgrounds.
Centered text.
Responsive font sizing.
Text shadows.
Hover brightness effects on buttons.

Grid cells also display item images where applicable.

6. Gameplay Grid

The original game uses seven comparison columns:

Item
Rarity
Category
Stacking
DLC
Activity
Unlock

Do not remove, rename or reorder these columns without explicit approval.

7. Matching Behavior
Exact Match

An exact match should use the green correct-match styling.

Partial Match

A partial match should use orange styling.

The original category comparison supports comma-separated categories and checks for overlapping category values.

The original rarity comparison treats Common, Uncommon and Legendary as base rarity groups.

The precise matching rules for other fields must be verified against the current source before modification.

8. Rarity Indicators

The original implementation assigns approximate rarity weights:

Common: 1
Uncommon: 2
Legendary: 3
Boss: 3
Other tiers: 0

Higher and lower indicators are shown when both compared items have supported rarity weights.

Do not change this behavior without approval.

9. Responsive Design

The application should work on desktop and mobile screens.

Maintain readable grid cells, item images and text.

Do not sacrifice the original design when implementing responsive improvements.

10. Interface Elements

The existing interface includes:

ROR2DLE title.
How to Play button.
Stats button.
Target description panel.
Item search.
Autocomplete dropdown.
Seven-column comparison grid.
Notification banner.
How to Play modal.
Statistics modal.
11. Design Preservation Rule

Any proposed redesign must be discussed with the project owner before implementation.

The coding assistant must preserve the original visual identity unless explicitly instructed otherwise.

Never silently remove styles, fonts, backgrounds, rarity colors, animations or interface elements.