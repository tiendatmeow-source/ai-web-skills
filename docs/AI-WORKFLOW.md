# AI Workflow — from brief to shipped page

The step-by-step workflow an AI agent follows to produce a web page
with the best results using this repo's skills. Follow it in order.
Do not skip the product brief, browser visual check, review, or mandatory report; they are where quality and honest delivery are won or lost.

## Step 1 — Establish product truth and baseline

Load `skills/design-intelligence/SKILL.md` and
`skills/frontend-design-pro/SKILL.md`. Identify the artifact type,
product/job, audience/context, primary action, known facts/assets, and
unknowns. Detect the actual stack from repository files; do not guess.
For a redesign, capture the current UI and list behavior/content to
preserve before changing it. Classify findings as bug, usability risk,
visual mismatch, or optional preference. No redesign-by-fashion.

Use `docs/DESIGN-BRIEF-TEMPLATE.md` to record evidence and decisions.
If the user gave creative freedom, choose a direction and proceed;
ask only when a missing fact or decision materially blocks the task.

## Step 2 — Write the build brief (16 fields)

Use the template in `skills/frontend-design-pro/SKILL.md` §2:

1. Subject / audience / job
2. Concept (named)
3. Palette — 4–6 named hex values, each with a job
4. Type — families, roles, scale, line length
5. Radius system — one panel radius in px, pills justified
6. Layout — ASCII wireframe + alignment
7. Hero — the subject's most characteristic thing
8. The one bold thing
9. Motion — named mechanism + easing token + ms
10. Entrance choreography — shot list for the first 3 seconds
11. Texture/material — with recipe
12. Content — real copy or content file, **no invented numbers**
13. Breakpoints — recomposition per breakpoint
14. Accessibility — focus, contrast, reduced motion, live regions
15. Engineering floors — canvas DPR, loop pause, keyboard parity
16. Self-check — screenshot sizes, fix list, checker script

Review the brief against the ban list (§4 of the skill) and the
product-fit test in `design-intelligence`: could this direction be
reused unchanged for three unrelated products? If yes, derive it again
from product facts/assets/audience. Record variance, density, motion,
and material as dials (not fixed recipes). Revise generic defaults;
say what changed and why.

## Step 3 — Write the copy first (humanizer + copywriting)

Draft all copy before coding. Run it through:

- `skills/humanizer/SKILL.md` — remove AI tells (not-X-but-Y,
  closers, triads, dashes, stock words, bold labels).
- `skills/human-copywriting/SKILL.md` — plain verbs, sentence case,
  buttons that say what happens, errors that explain + fix.

Verify content honesty (`skills/content-honesty/SKILL.md`): every
number sourced, no placeholders, no invented testimonials.

## Step 4 — Structure, then build in the detected stack

First map each section/component to user question → truthful content →
action → state. Follow the existing framework and component system;
use a self-contained single file only when it fits the project/task.

- Tokens first: semantic palette, type scale, spacing, radius, motion,
  and material tokens; avoid raw one-off values.
- Assets must be real, user-owned, appropriately licensed, or clearly
  marked as illustrative stand-ins (`docs/ASSET-AND-COPY-TRUTH.md`).
- One or two signature moments at most, justified by the subject; no
  decorative effect pile.
- Use system/Vietnamese-safe fonts when external font loading isn't
  justified. Don't add external requests unless the brief needs them.
- Motion only from named mechanisms and with reduced-motion behavior.
- Accessibility and interaction states from the start; see
  `skills/accessibility-first/SKILL.md` and
  `skills/design-intelligence/SKILL.md`.

## Step 5 — Static check

```bash
python3 tools/check.py your-page.html
```

Strict mode: **0 FAIL, 0 WARN required.** Fix every warning
immediately in the same session. Never ship with warnings
"justified". Re-run until clean (see `skills/evidence-first`).

## Step 6 — Playwright visual check (mandatory)

Follow `docs/PLAYWRIGHT-GUIDE.md`:

```bash
python3 -m http.server 8000 &
node examples/playwright-check.mjs http://localhost:8000/your-page.html
```

Capture 1440×900 and 390×844, plus 1024/768 or 320 CSS px when
relevant. **View** desktop and mobile screenshots. Run browser-console,
failed-request, overflow, keyboard and primary-flow checks. Fix one
issue at a time and re-run the same reproduction. Record the evidence
and remaining limits. Never claim a fix worked without re-running it;
never claim to have viewed an image you could not see. See
`skills/evidence-first/SKILL.md` and the concrete review questions in
`docs/DESIGN-REVIEW-RUBRIC.md`.

## Step 7 — Design review (no score theatre)

Follow `skills/design-review/SKILL.md` and
`docs/DESIGN-REVIEW-RUBRIC.md`: known failure list, product/brief fit,
visible interface states, keyboard/reduced motion, responsive behavior,
and asset/copy truth. Point out the evidence. Preserve working behavior
on redesigns; call a preference a preference. Do not average a serious
accessibility or product-truth blocker into a flattering score.

## Step 8 — Evidence summary

Record in `skills/evidence-first/SKILL.md` format:

- Reproduced: exact command/page/interaction + result
- Measured: exact checker output, browser sizes/results, screenshots
- Fixed: each warning/error + exact change and retest
- Re-verified: same reproduction, now passing
- Not verified: what could not be checked and why

## Step 9 — Mandatory report (last step, always)

Follow `skills/mandatory-report/SKILL.md`:

1. Scaffold: `python3 tools/generate-report.py <page> --name <slug>`
2. Fill all 8 sections from `docs/REPORT-TEMPLATE.md` with real
   tool output (checker, screenshots, fix list).
3. Verify: `python3 tools/verify-report.py <page> <report.md>`
   must print **ĐẠT** (exit 0). Or use the verifier web
   `examples/report-verifier.html`.
4. Present the report file to the user with its exact filename.

No report = task not done. A report that fails verification means
fix the page or the report, re-verify, re-send.

## Skill routing cheat-sheet

| Situation | Skill to load |
|-----------|---------------|
| Any new page or redesign | `design-intelligence` + `frontend-design-pro` |
| After building, before "done" | `playwright-visual-check` + `design-review` |
| Writing/editing any prose | `humanizer` + `human-copywriting` |
| Adding animation/interaction | `motion-and-interaction` |
| Mobile layout problems | `mobile-first-design` |
| Stats, testimonials, pricing | `content-honesty` |
| Keyboard/contrast/screen reader | `accessibility-first` |
| Every task (no guessing, zero warnings) | `evidence-first` — load with the task skill |
| Finished a web page (report required) | `mandatory-report` — always the last step |

Load the smallest set that covers the task. Loading every skill for
every task wastes context and produces muddled output.
