# Changelog

## 1.3.0 — 2026-12-06

Unified four upstream design philosophies into an original, evidence-led
workflow. The intent is to combine distinctiveness, practical UI/UX
checks, product-led taste and anti-slop diagnosis without copying full
upstream skill files or importing incompatible blanket rules.

- New `skills/design-intelligence/SKILL.md`: product truth and baseline,
  classify observed issues, define a product-specific direction and
  semantic tokens, optional truthful UI/UX search, structure by user
  job, nine ordered craft passes, accessibility/performance floors,
  browser visual gate, and mandatory evidence/report handoff.
- Added `docs/DESIGN-BRIEF-TEMPLATE.md`, `DESIGN-REVIEW-RUBRIC.md`,
  `ASSET-AND-COPY-TRUTH.md`, and `THIRD-PARTY-NOTICES.md`.
- Updated `AGENTS.md`, master `SKILL.md`, workflow, README, checklist,
  design-system guide, `frontend-design-pro`, design-review and
  accessibility-first routing.
- Clarified source/license scope; included Apache-2.0 and CC-BY-4.0
  license texts, `LICENSE.txt`, and root `NOTICE` attribution.
- No upstream datasets, scripts, image assets, hooks, or complete
  skill files bundled. Absent search data is never represented as
  searched. Product brief and user direction override stylistic
  preferences; unslop does not mean gratuitous redesign.

## 1.2.0 — 2026-12-06

Mandatory report + report verifier: every finished web now ships
with a Markdown report file sent to the user. CLI verifies the report
against a fresh repository checker run; browser verifier provides an
offline-first static mirror for quick review.

- New skill `mandatory-report`: report naming, 8 required sections,
  real-output rule, verification step. No report = task not done.
- `docs/REPORT-TEMPLATE.md` + `docs/REPORT-GUIDE.md`.
- `tools/generate-report.py`: scaffold a report with real checker
  output already pasted in.
- `tools/verify-report.py`: CLI verifier (8 headings, exact FAIL/WARN/PASS
  counts vs fresh checker run, author declaration, page SHA-256,
  viewport references, subjective phrases, placeholders).
- `tools/test-report-verifier.py` + `tools/test-report-verifier-web.mjs`:
  CLI and browser smoke tests for pass, tampered hash/count, missing
  heading, report generation, and the browser-side verdict.
- `examples/report-verifier.html`: offline-first liquid-glass verifier —
  paste/upload HTML + report MD, get ĐẠT/CHƯA ĐẠT with reasons,
  export audit MD. Browser identity and screenshot limitations stated.
- `examples/report-verifier-check.mjs`: Playwright test at desktop/mobile,
  checks demo pass + tampered-hash failure; wired into CI.
- CI now checks both pages, validates all skills, and runs report tests.
- `AGENTS.md`, `AI-WORKFLOW.md` (new Step 9), `CHECKLIST.md`,
  `README.md` updated: report is a mandatory last step.

## 1.1.0 — 2026-12-06

Zero-warning + evidence-first upgrade: skills now forbid guessing
and subjective claims, and require fixing every warning/error
immediately until tools report zero.

- New skill `evidence-first`: reproduce before fixing, measure
  before claiming, view before declaring done, fix every WARN/FAIL
  in the same session, end every task with an evidence report.
- `tools/check.py` v2: strict mode by default (WARN = FAIL),
  fixed radius/gradient parsing (tokens + blob morph excluded,
  masks excluded), `--no-strict` for legacy runs only.
- Example page: all border-radius and background gradients
  consolidated into `--radius-*` / `--grad-*` tokens.
  Checker result: **21 PASS, 0 WARN, 0 FAIL** (was 19/2/0).
- Updated `AGENTS.md`, `AI-WORKFLOW.md`, `CHECKLIST.md`,
  `design-review`, `frontend-design-pro`, `PLAYWRIGHT-GUIDE.md`,
  `README.md` to the zero-warning policy (no more "justify WARNs").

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
