---
name: accessibility-first
description: Build accessible web pages by default. Keyboard navigation, visible focus, contrast, reduced motion, live regions, and forced-colors support. Use for every page, not as an afterthought.
license: MIT
---

# Accessibility First

For design choices that trade off visual style and usability, follow
`skills/design-intelligence/SKILL.md` authority order: user direction
matters, but do not silently remove keyboard access, contrast, zoom,
semantics, or reduced-motion support. Record measured evidence rather
than claiming accessibility from appearance. — build it in, not on

Accessibility is not a checklist at the end. It is the floor the design
stands on. A page that only works with a mouse is not finished.

## Non-negotiables

- **Keyboard:** every action reachable by Tab, in a logical order.
  Menus close on `Esc`. Accordions use buttons with `aria-expanded`.
  Skip link to main content as the first focusable element.
- **Visible focus:** `:focus-visible` with a 3px outline and offset.
  Never remove outlines without a replacement. Check in forced-colors
  mode too (`outline: 2px solid Highlight`).
- **Contrast:** body text ≥ 4.5:1, large text ≥ 3:1, in both light and
  dark themes. Glass backgrounds need a strong fallback colour —
  test text over the busiest part of the background, not the emptiest.
- **Reduced motion:** `prefers-reduced-motion` gets a designed static
  version, not a broken animated one. Disable drift, typing, tilt,
  marquee, and smooth scroll.
- **Live regions:** async content (chat, toasts, form results) uses
  `aria-live="polite"` so screen readers announce changes.
- **Touch:** targets ≥ 44px, primary actions ≥ 52px. Inputs at 16px+
  font size so iOS does not auto-zoom.
- **Semantics:** landmarks (`header`, `nav`, `main`, `footer`),
  labelled inputs, alt text or `aria-hidden` on decorative SVGs,
  `lang` on `<html>`.

## Glass-specific traps

- `backdrop-filter` without fallback = invisible content in older
  browsers. Always ship `@supports not (backdrop-filter)` with an
  opaque background.
- Translucent text over aurora backgrounds fails contrast at the
  brightest blob. Test the worst case, or add a text shadow / stronger
  panel behind copy.
- `forced-colors: active` strips transparency. Give glass panels a
  `CanvasText` border so structure survives.

## Test it (5 minutes)

1. Unplug the mouse. Tab through the whole page. Can you do everything?
2. Turn on reduced motion. Is everything still readable and usable?
3. Zoom to 200%. Does anything overflow horizontally?
4. Turn on Windows High Contrast. Are borders and focus visible?
5. Read the page with a screen reader (or the accessibility tree in
   Playwright's `browser_snapshot`). Does it make sense in order?

## Checklist

- [ ] Skip link, landmarks, labelled inputs, `lang` set
- [ ] `:focus-visible` styled, `Esc` closes menus, focus order logical
- [ ] Contrast ≥ 4.5:1 in light AND dark, worst-case background
- [ ] Reduced motion designed, not just disabled
- [ ] `aria-live` on async regions, touch targets ≥ 44px
- [ ] `forced-colors` and print styles present
