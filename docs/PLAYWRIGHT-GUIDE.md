# Playwright Guide for AI Agents

How an AI agent uses Playwright to build web pages with visual proof,
not guesses. This is the detailed companion to
`skills/playwright-visual-check/SKILL.md`.

## Why Playwright

AI models that screenshot their own work catch their own mistakes:
lost gutters, truncated labels, blank sections, console errors.
Claude Fable 5.2's design quality comes largely from this loop —
its vision scores jumped because it compares screenshots of its UI
against the brief. Playwright is how you do the same thing in any
environment: Claude Code, Cursor, Copilot, or a plain terminal.

## 1. Install

### Node (recommended)

```bash
npm init -y
npm i -D @playwright/test
npx playwright install chromium        # browser only, ~150 MB
npx playwright install --with-deps chromium  # Linux CI: adds OS deps
```

### Python

```bash
pip install playwright
playwright install chromium
playwright install-deps chromium       # Linux only, needs sudo
```

### Playwright MCP (Claude Code / Cursor / VS Code)

Add to your MCP config to get browser tools directly in the agent:

```json
{
  "mcpServers": {
    "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] }
  }
}
```

Tools you get: `browser_navigate`, `browser_screenshot`,
`browser_snapshot` (accessibility tree), `browser_console_messages`,
`browser_click`, `browser_type`, `browser_evaluate`. Use
`browser_snapshot` to verify semantics and focus order, and
`browser_screenshot` for the vision loop.

## 2. Serve the page

Single-file pages work over `file://`, but a local server matches
production (relative URLs, fetch, service workers):

```bash
python3 -m http.server 8000 --directory . &
# or
npx serve . -l 8000
```

Then open `http://localhost:8000/your-page.html`.

## 3. Screenshot at two sizes (mandatory)

```bash
# No script needed — one-shot screenshots
npx playwright screenshot --viewport-size=1440,900 http://localhost:8000/page.html desktop.png
npx playwright screenshot --viewport-size=390,844 http://localhost:8000/page.html mobile.png
```

Then **view both images**. This step is not optional. If your
environment cannot display images to you, run the numeric checks in
§5 instead and say so in your summary.

What to look for (in order):

1. Blank or half-blank page? (Sections hidden until scroll, JS error,
   failed asset.)
2. Content touching screen edges? (Lost gutters.)
3. Text cut mid-word or mid-line? (Truncation, overflow.)
4. Badges/tags covering other labels? (Stacking/position bugs.)
5. Tiny figures that are unreadable? (Type scale too small on mobile.)
6. Footer columns orphaned on their own row?
7. Horizontal scrollbar or content wider than the screen?

## 4. Ready-made check script

`examples/playwright-check.mjs` (Node) and
`examples/playwright-check.py` (Python) do the whole loop:

```bash
node examples/playwright-check.mjs http://localhost:8000/examples/trang-gioi-thieu.html
python3 examples/playwright-check.py http://localhost:8000/examples/trang-gioi-thieu.html
```

Output goes to `screenshots/`:

- `desktop-1440.png`, `mobile-390.png` — view these yourself.
- Console errors and failed requests (must be zero).
- Horizontal overflow report (`scrollWidth > clientWidth`).
- Truncated-text report (elements clipped by `overflow: hidden`).
- Interactive smoke test: clicks every button/link, reports errors.
- Keyboard test: Tabs through focusable elements, reports if focus
  is invisible.

Exit code is non-zero if any check fails. Wire it into CI with
`.github/workflows/playwright.yml` (included in this repo).

## 5. Numeric checks without viewing images

If you cannot see screenshots, run these in the page context
(Playwright `page.evaluate`, or paste into DevTools):

```js
// Horizontal overflow
document.documentElement.scrollWidth > document.documentElement.clientWidth

// Clipped text
[...document.querySelectorAll('*')].filter(
  el => el.scrollWidth > el.clientWidth + 1 && getComputedStyle(el).overflowX === 'hidden'
)

// Console errors are captured by the script; manually:
window.addEventListener('error', e => console.error(e.message))
```

## 6. The AI vision loop (step by step)

```
build page
  → serve locally
  → screenshot 1440 + 390
  → VIEW both images
  → list issues (worst first)
  → fix ONE issue
  → re-screenshot
  → repeat until clean
  → run tools/check.py
  → report: what screenshots showed, what changed, what remains
```

Rules:

- One fix per iteration. You need to know what caused what.
- Never hide content to make screenshots pass.
- Mobile first if time is short — most bugs only appear at 390px.
- Record the fix list in your final summary. "Fixed gutters at 390px,
  re-checked, clean" is evidence. "Looks good" is not.

## 7. Advanced: traces, codegen, and tests

```bash
# Record a user session as a test (opens a recorder browser)
npx playwright codegen http://localhost:8000/page.html

# Run the full test suite with a trace viewer
npx playwright test --trace on
npx playwright show-trace

# Debug a failing test in headed mode
npx playwright test --headed --debug
```

Use traces when a bug only happens during interaction (hover, drag,
typing). Use codegen when you need a regression test for a flow the
user actually performs.

## 8. Common Playwright pitfalls

| Symptom | Cause | Fix |
|---------|-------|-----|
| `browserType.launch` hangs | Missing OS deps on Linux | `npx playwright install --with-deps chromium` |
| Screenshots blank | Page needs scroll to render | Remove scroll-gated rendering; render eagerly |
| Flaky clicks | Element covered by sticky header | Use `scrollIntoViewIfNeeded`, check z-index |
| Mobile zoom in screenshots | Input font < 16px | Set inputs to 16px (also fixes real iOS bug) |
| `backdrop-filter` missing in screenshot | Headless Chromium too old | Update Playwright; add opaque fallback anyway |
| Timeout on `waitForSelector` | Selector wrong after re-render | Use `getByRole`/`getByText` (accessible queries) |

## 8b. No guessing — evidence rules for Playwright work

- Reproduce first: run the check, capture the exact error/screenshot,
  then fix. Never fix a bug you have not reproduced.
- Every console error, failed request, and overflow is a failure.
  Fix it in the same session and re-run the full script.
- Never claim "it works" without the script output (0 errors,
  no overflow) and screenshots you viewed.
- If you cannot view screenshots, run the numeric checks and state
  it honestly. Do not guess what the page looks like.
- End with the evidence report from `skills/evidence-first/SKILL.md`:
  reproduced / measured / fixed / re-verified / not verified.

## 9. CI integration

`.github/workflows/playwright.yml` in this repo runs the example page
and report verifier on every push: installs Chromium, serves both
pages, screenshots at both sizes, checks the verifier demo pass and
hash-tamper failure, uploads screenshots as artifacts, and fails on
browser errors or overflow. Copy it into your project and point it at
your page URL.

The verifier's focused browser test is:

```bash
node examples/report-verifier-check.mjs http://localhost:8000/examples/report-verifier.html
```

It captures desktop 1440×900 and mobile 390×844, checks overflow and
browser errors, then confirms a synthetic valid report returns ĐẠT and
a modified page hash returns CHƯA ĐẠT. The Node DOM-stub test is a fast
smoke test, not a replacement for a real-browser Playwright run.
