---
name: motion-and-interaction
description: Design motion that answers a person's action. Springs, waves, pointer light, entrance choreography, easing tokens, and reduced-motion design. Use when adding any animation or interaction.
license: MIT
---

# Motion & Interaction — motion that answers action

Motion is information. It should show what changed, confirm an action,
or guide the eye once — never decorate every element.

## Principles

- **One orchestrated moment beats scattered effects.** A single
  page-load sequence or one reveal lands better than fade-and-slide-up
  on every section and hover transitions on every card.
- **Motion that answers action is welcome:** opening, expanding,
  confirming, tilting, dragging. The user did something; motion shows
  the result.
- **Name the mechanism.** Spring, sine wave, lerp, keyframe morph.
  If you cannot name it, you cannot tune it.
- **Reduced motion is a second design**, not a disabled one. Static
  frame, content fully readable, no drift/typing/tilt.

## Honest mechanisms (smallest honest version)

| Mechanism | Use for | Tuning |
|-----------|---------|--------|
| Spring (rAF lerp) | Tilt, magnetic buttons, sheets | stiffness ~0.12 lerp factor, settle threshold 0.02 |
| Sine wave canvas | Background life | DPR ≤ 2, clamped dt, pause when hidden/off-screen |
| Pointer light | Glass surfaces | One radial light, `--mx/--my`, consistent source |
| Blob morph | Avatars, orbs | border-radius keyframes, 8–10s loop |
| Typed line | Hero subline | 55ms/char in, 28ms out, 1800ms hold |
| Marquee | Capability strips | Duplicated content, pause on hover |
| Accordion | FAQ | `grid-template-rows: 0fr → 1fr`, 350ms expo-out |

## Easing tokens (reuse everywhere)

```css
--ease-out-expo: cubic-bezier(.16,1,.3,1);   /* entrances, panels */
--ease-spring:   cubic-bezier(.34,1.56,.64,1); /* buttons, toggles */
```

Durations: 150–250ms responses, 300–700ms entrances. Write them in
the build brief before coding.

## Entrance choreography (first 3 seconds)

Write it as a shot list, implement exactly that:

1. 0.0s — background settles (aurora/canvas starts)
2. 0.1s — headline enters (one rise, expo-out)
3. 0.3s — the one bold thing enters (demo, artwork, chat)
4. 0.6s — supporting strips fade in last

Nothing else animates on load. No scroll reveals on every section.

## Canvas discipline

- Pixel ratio capped at 2.
- Fixed-step loop clamped to elapsed time (max 50ms step).
- Pause on `visibilitychange` and when off-screen
  (`IntersectionObserver`).
- Reduced motion: draw one static frame, no loop.

## Checklist

- [ ] Every animation has a named mechanism + easing token + ms
- [ ] Entrance is one shot list, not scattered effects
- [ ] Canvas pauses when hidden/off-screen, DPR ≤ 2
- [ ] Reduced motion: static, readable, no drift
- [ ] Sound (if any) only after user asks — never autoplay
