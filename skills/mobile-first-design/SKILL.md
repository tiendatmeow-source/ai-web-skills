---
name: mobile-first-design
description: Design mobile-first and recompose (not just shrink) for larger screens. Breakpoints, snap carousels, safe areas, touch targets, and iOS quirks. Use for every responsive page.
license: MIT
---

# Mobile-First Design — recompose, don't shrink

A mobile layout scaled up is not a desktop design, and a desktop layout
shrunk down is not a mobile design. At each breakpoint, state what
changes: columns, order, and which patterns become carousels.

## Breakpoints (default set)

| Breakpoint | What changes |
|------------|--------------|
| ≤ 380px | Tightest: single column, smallest type, full-width actions |
| ≤ 560px | Single column, buttons full-width, chat compact |
| ≤ 860px | Nav collapses to menu, sequences become snap carousels |
| ≤ 1024px | Grids drop columns, rows reflow to icon + content |
| > 1024px | Full asymmetric grid, multi-column |

## Rules

- **Fluid type:** `clamp()` everywhere. Headlines `clamp(2.1rem, 10vw, 2.8rem)`
  on mobile, not a fixed desktop size.
- **Touch targets:** ≥ 44px, primary actions ≥ 52px. Chips and nav
  links need padding, not just text.
- **Snap carousels:** sequences (steps, galleries, pricing) become
  horizontal `scroll-snap` on mobile, with dot indicators updated on
  scroll. Add `scroll-padding` so items do not hide under sticky headers.
- **Viewport:** `viewport-fit=cover`, `dvh` units for full-height areas,
  `env(safe-area-inset-*)` on fixed elements (back-to-top, toasts,
  bottom bars).
- **iOS zoom:** inputs at `font-size: 16px` minimum. Smaller inputs
  trigger auto-zoom on focus and break the layout.
- **No horizontal overflow:** `overflow-x: clip` on body, audit every
  `min-width` and fixed width, test at 320px.
- **Header:** sticky glass collapses to a menu button; the menu is a
  glass panel with `aria-expanded` in sync and closes on `Esc` and on
  link click.
- **Chat/forms on mobile:** log height capped in `dvh`, messages
  max-width 92%, send button always reachable with one thumb.

## The 390px test (do this first)

Most truncation and overflow bugs only appear at 390px. Screenshot at
390×844 before 1440×900 if time is short. Look for: truncated labels,
tags covering chips, tiny figures, orphaned footer columns, buttons
cut off at the edge.

## Checklist

- [ ] Recomposition stated per breakpoint (not just scaling)
- [ ] Fluid type, ≥44px targets, 16px inputs, safe areas
- [ ] Snap carousels with indicators on mobile
- [ ] No horizontal overflow at 320px
- [ ] Screenshot reviewed at 390px (and 1440px)
