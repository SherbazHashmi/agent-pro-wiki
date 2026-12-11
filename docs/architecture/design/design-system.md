---
title: "Design system: how every Agent Pro screen looks and behaves"
aliases: [Design system, Tokens, UI rules, Style guide]
tags: [architecture, design, build, ui]
status: accepted
updated: 2026-12-11
---

# Design system

**Every ticket that changes a screen reads this page.** That is the board (`host/board/static/`) and the
Dashboard (`runner/dashboard/src/`), and any new UI. The audit of where both stood is [[ui-audit]].

The look is taken from the CloudMill Graph reference (graph.cloud-mill.com): a near-black, monochrome
drafting-table UI. Hairline borders, small radii, Geist type, and colour only where it means something.

## Rules
1. **Mobile first.** Build the phone layout first, then add desktop with `min-width` media queries.
   A phone is a primary use, not an afterthought. Standard patterns: a **hamburger menu** for the top
   bar's actions, one column per screen swiped sideways, full-screen panels, bottom sheets for forms.
2. **Minimal and clean on desktop.** One row top bar, text-only nav, one primary (white) button per view.
3. **Tokens, never values.** Colours, fonts, radii and motion come from `design/tokens.css` in the code
   repo. A hex colour in `style.css` or `styles.css` fails `tests/test_design_tokens.py`.
   Edit `design/tokens.css`, then run `make tokens` to copy it (and the fonts) to both UIs.
4. **Monochrome; colour is state.** The accent is the text colour. Green = running/healthy, amber =
   blocked/warning, red = failed/destructive, blue = working/unmanaged. Nothing else is coloured.
5. **Borders are 1px inset shadows** (`box-shadow: inset 0 0 0 1px var(--line)`), so they never move layout.
6. **Dark by default.** Light follows the OS; `<html data-theme="light|dark">` forces one. Test both.
7. **Touch:** tap targets at least 44px on phones (`--touch`), inputs 16px on phones (iOS won't zoom),
   respect `env(safe-area-inset-*)`. Hover is a bonus, never the only way to reach something.
8. **Accessible:** visible `:focus-visible` ring, `aria-label` on icon buttons, `aria-expanded` on menus,
   text contrast ≥ 4.5:1 (`--dim` and `--faint` pass on `--bg`), honour `prefers-reduced-motion`.

## Tokens
| Group | Token | Dark | Light | Use |
| --- | --- | --- | --- | --- |
| Surface | `--canvas` | `#060606` | `#fff` | Wells: board columns, logs, code |
| | `--bg` | `#0a0a0a` | `#fafafa` | Page |
| | `--surface` | `#0f0f10` | `#fff` | Cards, panels, sheets |
| | `--raised` / `--hover` | white 4% / 8% | black 4% / 7% | Control at rest / hovered or selected |
| Line | `--line` / `--line-strong` | white 7% / 13% | black 8% / 14% | Dividers / control and hover borders |
| Text | `--text` | `#fafafa` | `#0a0a0a` | Body, titles |
| | `--dim` | `#a1a1aa` | `#52525b` | Secondary text, labels |
| | `--faint` | `#8f8f99` | `#5f5f67` | Meta, placeholders, counts |
| | `--ghost` | `#3f3f46` | `#d4d4d8` | Separators, idle marks |
| Action | `--cta` / `--cta-ink` | white / black | black / white | The one primary button |
| | `--accent-line` / `--accent-soft` | white 32% / 7% | black 36% / 6% | Focus ring / focus halo |
| State | `--pos` `--warn` `--danger` `--info` | `#4ade80` `#fbbf24` `#f87171` `#60a5fa` | darker shades | Each has a `-soft` fill |
| Glass | `--glass-pop` `--glass-modal` `--blur` `--scrim` | | | Menus, modals, backdrops |

**Type:** `--sans` Geist, `--mono` Geist Mono (both variable, bundled, SIL OFL). Body 13px/1.45.
Scale `--fs-xs` 11 · `--fs-sm` 12 · `--fs-base` 13 · `--fs-md` 14 · `--fs-lg` 17 · `--fs-xl` 22.
Headings weight 600 with negative tracking (−0.02em; −0.03 to −0.05em at display sizes).
Mono for ids (`AB-12`), times, counts, numbers (`font-variant-numeric: tabular-nums`) and small
uppercase labels (10.5px, +0.1em tracking).

**Shape:** `--r-xs` 4 (badges, kbd) · `--r-sm` 6 (buttons, inputs) · `--r-md` 8 (cards in lists, menus) ·
`--r-lg` 10 (cards, columns, dialogs) · `--r-xl` 16 (phone sheets). Controls `--control-h` 32px,
small 28px. Top bar `--top` 52px. Spacing steps of 2/4: 4, 6, 8, 10, 12, 14, 16, 20, 24.

**Motion:** `--ease` `cubic-bezier(.2,.8,.2,1)` for everything; `--spring` for toasts and switches.
Hover 140ms. Enter: `ap-rise` (6px up + fade), `ap-pop` (scale .97), `ap-fade`. Press: `scale(.975)`.

## Components
- **Button:** 32px, `--raised` fill, `--line-strong` inset border, weight 500. Primary: `--cta` fill,
  no border. Ghost: transparent, `--dim` text. Disabled: 40% opacity. Icon button: 32px square, transparent.
- **Input / select:** 32px (40px + 16px text on phones), `--raised`, `--line` border; hover `--line-strong`;
  focus `--accent-line` ring plus 3px `--accent-soft` halo. Select uses the chevron from `style.css`.
- **Card:** `--surface`, `--line` border, `--r-lg`, padding 12 to 16; hover brightens the border only.
  Title 14 to 15px/500 to 600, meta in `--faint`, ids in mono.
- **Status badge:** a 6px dot plus a word, coloured by state, on the state's `-soft` fill.
  "Working" and "Running" dots breathe (2.4s). Board cards show mono uppercase state; Dashboard sentence case.
- **Tabs:** text tabs with a 1.5px underline that grows from the centre. Segmented control
  (Dashboard page tabs): 2px-padded track, the selected segment gets `--hover` and a border.
- **Top bar:** sticky, `--bg` at 80% with 16px blur, 1px bottom line. Brand: a small rotated square and
  the name at 15 to 16px/600. Phone: brand, then a 44px hamburger that opens the actions as a sheet below.
  Order on desktop: brand · nav (text) · the one primary action (Create) · account. Only one white button.
- **Account menu:** the last item in the top bar: avatar (initials, mono, 26px circle) plus name on desktop,
  avatar alone on phones. Opens a glass menu: name and `@login`, the person's own pages, then a divider and
  **Sign out** in `--danger`. Account actions never sit loose in the bar. Signed out, the same slot holds a
  secondary "Sign in" button. Things waiting on the person (Approvals) stay in the bar with an amber dot.
- **Panels and dialogs:** phone = full screen (ticket) or bottom sheet (create); desktop = 480px side
  sheet or 420px centred dialog. Glass background, `--pop-shadow`, `--scrim` with 10px blur behind.
- **Empty state:** dotted grid (`radial-gradient` 1px dots, 16px) inside a `--line` box, centred text.
- **Section heading:** small label followed by a 1px rule to the right.

## Breakpoints
Phone is the base. Board: desktop at `min-width: 761px`. Dashboard (a desktop window that can be
narrow): wide at `min-width: 641px`. Test at 390×844 and 1440×900.

## Where it lives
- Code: `design/tokens.css`, `design/fonts/` → copied by `make tokens` to `host/board/static/` and
  `runner/dashboard/src/`. The board's `style.css` and the Dashboard's `styles.css` use only tokens.
- Mobile menu: `host/board/static/nav.js` (board), `App.tsx` `menuOpen` (Dashboard).
