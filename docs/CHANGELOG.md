# Changelog

## 1.0.0 — 2026-12-06

Initial release: AI Web Skills, a collection of agent skills for
building web pages with the best results.

- `frontend-design-pro` — Fable-grade upgrade of Anthropic's
  frontend-design skill (16-field build brief, anti-default ban list
  paired with replacements, honest motion mechanisms, liquid glass
  recipe, mobile recomposition, screenshot self-check loop).
- `playwright-visual-check` — Playwright instructions for AI agents:
  screenshot at 1440 + 390, view, fix, re-screenshot.
- `humanizer` — adapted from blader/humanizer (MIT, v4.0.0): remove
  AI writing patterns, keep the writer's voice.
- `human-copywriting`, `motion-and-interaction`,
  `accessibility-first`, `mobile-first-design`, `content-honesty`,
  `design-review` — human skills for copy, motion, a11y, mobile,
  honesty, and evidence-based review.
- Docs: AI workflow, Playwright guide, master checklist, prompt
  templates (EN + VI), design system tokens, troubleshooting.
- Tools: `check.py` (static checker), `validate-skills.py`
  (frontmatter validator), Playwright check scripts (Node + Python).
- Example: `examples/trang-gioi-thieu.html` — complete single-file
  liquid-glass page built with these skills.
- CI: GitHub Actions workflow running static + Playwright checks.
