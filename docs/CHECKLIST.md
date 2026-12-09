# Master Checklist — ship-ready web page

Copy this list into your task and tick each item with evidence.
"Done" means checked, not assumed.

## Product truth & concept

- [ ] Artifact type, product/job, audience/context, primary action, stack identified
- [ ] Existing behavior/content captured and preservation list made for redesign
- [ ] Facts, claims, assets, rights and unknowns recorded (see `docs/ASSET-AND-COPY-TRUTH.md`)
- [ ] Audit findings classified: bug, usability risk, visual mismatch, or preference
- [ ] Subject, audience, job named in one sentence each
- [ ] Concept named (archetype/tradition + twist)
- [ ] Build brief written (16 fields) and reviewed against ban list
- [ ] Palette: 4–6 named hex, each with a job
- [ ] Radius system: one panel radius, pills justified
- [ ] Hero is the subject's most characteristic thing
- [ ] One signature moment identified and traced to product; everything else supports it
- [ ] Design direction would not fit unrelated products unchanged
- [ ] No decorative pattern, visual asset, animation, number, or UI label without a job

## Copy & content

- [ ] Copy drafted before coding, humanized (no AI tells)
- [ ] Buttons say what happens; errors explain + fix
- [ ] Every number sourced; no invented testimonials/logos
- [ ] No PLACEHOLDER / lorem / TODO in visible copy
- [ ] Demo behaviour labelled as demo in the UI

## Design & motion

- [ ] Type: families, roles, scale, line length (< 80 chars)
- [ ] Motion mechanisms named, easing tokens + ms in brief
- [ ] Entrance is one shot list (first 3 seconds), nothing else
- [ ] Canvas: DPR ≤ 2, pauses when hidden/off-screen
- [ ] Reduced motion designed (static, readable)

## Accessibility

- [ ] Skip link, landmarks, labelled inputs, `lang` set
- [ ] `:focus-visible` styled; `Esc` closes menus
- [ ] Contrast measured: 4.5:1 normal text, 3:1 large text/UI graphics; all supported themes and worst-case surfaces
- [ ] `aria-live` on async regions; touch targets ≥ 44px
- [ ] `forced-colors` and print styles present

## Mobile

- [ ] Recomposition stated per breakpoint (1024/860/560/380)
- [ ] Fluid type (`clamp`), 16px inputs, safe areas
- [ ] Snap carousels with indicators where sequences exist
- [ ] No horizontal overflow at 320px

## Mandatory report (no report = not done)

- [ ] Report file `BAO-CAO-<ten>-<date>.md` created, all 8 headings filled
- [ ] Declared author/agent and generated page SHA-256 included
- [ ] Checker summary pasted from a real run (0 FAIL, 0 WARN, PASS count matches)
- [ ] Every warning/error listed in "Fixed" with its fix
- [ ] "Not verified" honest and specific
- [ ] Report verified: `verify-report.py` or verifier web = ĐẠT
- [ ] Report file presented to the user with exact filename

## Verification (evidence required)

- [ ] `python3 tools/check.py page.html` (strict) — 0 FAIL, 0 WARN, every warning fixed and re-run clean
- [ ] Evidence-first: every claim backed by a measurement/screenshot; no guessing, no subjective "looks good" without proof
- [ ] Playwright screenshots at 1440×900 and 390×844 **viewed**
- [ ] Console errors: zero. Failed requests: zero.
- [ ] Known failure list checked (gutters, truncation, covering
      tags, tiny figures, orphaned footer, blank sections)
- [ ] Keyboard-only walkthrough completed
- [ ] Fix list recorded with before/after evidence
