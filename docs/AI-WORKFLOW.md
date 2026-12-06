# AI Workflow — from brief to shipped page

The step-by-step workflow an AI agent follows to produce a web page
with the best results using this repo's skills. Follow it in order.
Do not skip steps 2, 6, or 7 — they are where quality is won or lost.

## Step 1 — Read the brief, name the subject

Identify: one concrete subject, one audience, one primary job. If the
brief does not name them, propose them and confirm. Write the concept
in one sentence (archetype or tradition + twist).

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

Review the brief against the ban list (§4 of the skill). Revise any
part that reads like the generic default. Say what changed and why.

## Step 3 — Write the copy first (humanizer + copywriting)

Draft all copy before coding. Run it through:

- `skills/humanizer/SKILL.md` — remove AI tells (not-X-but-Y,
  closers, triads, dashes, stock words, bold labels).
- `skills/human-copywriting/SKILL.md` — plain verbs, sentence case,
  buttons that say what happens, errors that explain + fix.

Verify content honesty (`skills/content-honesty/SKILL.md`): every
number sourced, no placeholders, no invented testimonials.

## Step 4 — Build

- Single file, no external requests (unless the brief justifies them).
- System font stacks (Vietnamese-safe if the copy is Vietnamese).
- Tokens first: palette, type scale, radius, easing, glass tokens.
- Motion only from the brief's named mechanisms.
- Accessibility built in from the start (see
  `skills/accessibility-first/SKILL.md`).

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

View both screenshots (1440 + 390). Fix one issue at a time,
re-screenshot after each fix. Record the fix list.
**No guessing:** never claim a fix worked without re-running the
same reproduction. Never use "should work" / "probably fine"
without a measurement. See `skills/evidence-first/SKILL.md`.

## Step 7 — Design review

Follow `skills/design-review/SKILL.md`: known failure list, brief
fields pointed to in the implementation, keyboard + reduced motion +
dark mode verified.

## Step 8 — Ship and report

Report with the evidence format (`skills/evidence-first/SKILL.md`):

- Reproduced: exact command/page + result
- Measured: checker output (must be 0 FAIL, 0 WARN), screenshots
- Fixed: each warning/error + the change that fixed it
- Re-verified: same reproduction, now passing
- Not verified: what you could not check, and why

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
| Any new page or redesign | `frontend-design-pro` |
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
