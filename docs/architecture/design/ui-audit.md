---
title: "UI/UX audit: the board and the Dashboard against the design system"
aliases: [UI audit, UX audit]
tags: [architecture, design, ui]
status: accepted
updated: 2026-12-11
---

# UI/UX audit, December 2026

Both UIs checked against [[design-system]] at 390×844 (phone) and 1440×900 (desktop), dark and light.
**Fixed** means fixed in the design-system PR in the code repo. **Next** items are tickets to raise.

## Across both
| # | Finding | Severity | Status |
| --- | --- | --- | --- |
| 1 | Two unrelated looks: the board was Atlassian blue on grey, the Dashboard Apple-like with an indigo accent. No shared colours, type or radii | High | Fixed: one `design/tokens.css`, copied to both by `make tokens`, checked by a test |
| 2 | System fonts only, so the board looked different on Mac, Windows and phones | Medium | Fixed: Geist and Geist Mono bundled (OFL) |
| 3 | No visible keyboard focus style | Medium | Fixed: `:focus-visible` ring in the tokens' base |
| 4 | Colour used for decoration (blue buttons, green switches, coloured assignee pills), so state colours didn't stand out | Medium | Fixed: monochrome UI, colour only for state |
| 5 | No `prefers-reduced-motion` handling | Low | Fixed |

## Board (`host/board/static/`)
| # | Finding | Severity | Status |
| --- | --- | --- | --- |
| 6 | Not usable on a phone: seven top-bar controls overflow at 390px, columns 200 to 300px wide, the ticket panel a fixed 500px, the create dialog a fixed 400px | High | Fixed: hamburger menu, one column per screen with scroll snap, full-screen ticket panel, bottom-sheet create form |
| 7 | Projects, Team, Scorecard and sign-in pages were hard-coded white (`#fff`/`#111` in JS), a white flash in dark mode | High | Fixed: they use tokens |
| 8 | Fields under 16px on phones, so iOS zooms into every field | Medium | Fixed: 16px on phones, 13px on desktop |
| 9 | No `box-sizing`, so full-width fields with padding overflowed their panel | Medium | Fixed |
| 10 | Detail tabs used `--accent` and `--text-primary`, which didn't exist: the active tab had no style. Several rules were defined twice | Medium | Fixed |
| 11 | "Urgent" priority was blue, the same as the primary button, so it read as calmer than "high" (orange) | Medium | Fixed: low grey, medium amber, high orange, urgent red |
| 12 | Close button "×" and the menu had no accessible name | Low | Fixed: `aria-label`, `aria-expanded` |
| 13 | The approve-a-code page was unstyled | Low | Fixed |
| 14 | Moving a ticket is drag and drop only; it doesn't work on touch. On a phone the only way is the Status field in the ticket | High | **Next:** a "Move to…" action on the card and in the ticket |
| 15 | The move reason uses `window.prompt`, unstyled and blocking | Medium | **Next:** a small bottom sheet with the reason field |
| 16 | Emoji for ticket type (📗 ☑️ 🐞) and agents (🤖) render differently on each OS | Low | **Next:** small monochrome SVG icons |
| 17 | Full-page views are styled with inline `cssText` in JS; tests pin some of those strings | Low | **Next:** move layout to classes in `style.css`, update the tests with it |
| 18 | Columns are always all shown; nine columns don't fit a laptop screen | Low | **Next:** collapse empty columns, or a column picker on phones |

## Dashboard (`runner/dashboard/src/`, Mac and Windows)
| # | Finding | Severity | Status |
| --- | --- | --- | --- |
| 19 | A narrow window overflowed the top bar (page tabs, search, two buttons) | Medium | Fixed: a menu button below 641px |
| 20 | Buttons only changed border colour on hover: weak feedback | Low | Fixed: fill changes, press scales |
| 21 | Emoji in buttons (↻ 📁) | Low | Fixed: SVG icons |
| 22 | Status badges were pills with colour only | Low | Fixed: a dot and a word, the dot breathes while running |
| 23 | Dialogs were fixed-width and centred at every size | Low | Fixed: bottom sheet when narrow |
| 24 | The window has no background colour, so it flashes white before the page loads in dark mode | Low | **Next:** `backgroundColor` in `tauri.conf.json` (needs a Mac and a Windows build to check) |
| 25 | Service icons are emoji from each service's JSON | Low | **Next:** allow an icon name from a small SVG set in config (rule 2: in config, not code) |
| 26 | Windows uses the same UI; only the `.mac` title-bar padding differs, so nothing Windows-only to fix | — | Checked |

## How to check a UI change
1. Run it at 390×844 and 1440×900, dark and light (`<html data-theme="light">`).
2. Open the menu, a ticket, the create form, Projects, Team, Scorecard, Ways of Working.
3. `make test` (includes `tests/test_design_tokens.py`).
