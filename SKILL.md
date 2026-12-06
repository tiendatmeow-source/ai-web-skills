---
name: ai-web-skills
description: Master skill for AI-built web pages. Routes to frontend-design-pro, playwright-visual-check, humanizer, and human skills. Use when building, redesigning, or reviewing any web page with AI.
license: MIT
---

# AI Web Skills — master skill

This repo's entry point. For any web task, load the specific skills
listed in `AGENTS.md` and follow `docs/AI-WORKFLOW.md`.

The one-sentence version: **write a brief, write human copy, build
single-file, check statically, screenshot at 1440 + 390 and look at
the screenshots, fix one thing at a time, report with evidence.**

Skills in this repo:

- `frontend-design-pro` — distinctive design, anti-default, liquid
  glass, mobile recomposition, honest motion.
- `playwright-visual-check` — Playwright screenshots and the AI
  vision loop.
- `humanizer` — remove AI writing patterns (adapted from
  blader/humanizer, MIT).
- `human-copywriting` — plain human web copy.
- `motion-and-interaction` — springs, waves, light, choreography.
- `accessibility-first` — keyboard, focus, contrast, reduced motion.
- `mobile-first-design` — breakpoints, snap, safe areas.
- `content-honesty` — no invented numbers or placeholders.
- `design-review` — evidence-based review before shipping.
- `evidence-first` — no guessing, no subjective claims; fix every
  warning/error until tools report zero. Load with every task.
- `mandatory-report` — every finished web gets an MD report sent to
  the user; report must pass CLI/web verification before delivery.

After the visual and static checks, finish with the mandatory report:
run `tools/generate-report.py`, fill all 8 sections with real
outputs, run `tools/verify-report.py` until it says ĐẠT, then present
the report file. The verifier checks declared author and page SHA-256,
but those do not cryptographically prove identity; be explicit about
that limitation and never imply it does.
