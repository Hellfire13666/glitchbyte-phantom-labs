## 048 — BLACK ATLAS FIRST correction
Removed startup JavaScript that moved Atmospheric Pulse above the atlas.

# STRATOSICK 032

- World Search: remove explicit seven-day provider parameter and local age cutoff. Provider coverage may still be limited. Map news unchanged.

# STRATOSICK 031

Both location forms now share recent results. Refresh news bypasses the one-minute cache. Transient news provider failures get one retry. Weather excludes general-interest fallback cards and filters common figurative headlines. Sources opens separately from the stories. World Search is unchanged.

# STRATOSICK 030

World Search adds sentence and exact phrase searches above both maps. Two editable examples, result sorting and a separate reader keep place searches intact.

# STRATOSICK 029

The standalone edition combines the 026 publisher catalog, 027 reader and radar, 028 independent map searches and 029 news engine. It starts directly without the older installer sequence or terminal menu.

- The reader distinguishes source matches, unique stories and visible results. NWS bulletins have a separate count.
- Weather and Local News use shared search across locations and supplemental publisher feeds.
- Full-screen reading supports text resizing and Escape. Returning to the map brings headlines back into view.
- Artwork, data, Leaflet and viewer source are separate files. Python assembles them at launch.

## 033 World Search
- Parallel Wikipedia and Library of Congress reference indexes alongside existing news providers.
- Provider relevance retained for unquoted queries; undated records accepted; year and provider labels shown.
- Offline fixture tests only; live provider availability not verified.

## 046 / Weather Signal Expansion
- Added three weather-only Google News RSS queries.
- Preserved 045 visual themes and existing search paths.

## 047 / Black Atlas First
- Move World Search below the Black Atlas hero; retain it in weather view.
