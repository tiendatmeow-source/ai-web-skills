# Troubleshooting

## Playwright

| Problem | Fix |
|---------|-----|
| `browserType.launch` hangs on Linux | `npx playwright install --with-deps chromium` (needs sudo for OS deps) |
| Screenshots are blank | Sections render only on scroll. Render eagerly; check console errors first |
| Clicks intercepted by sticky header | `scrollIntoViewIfNeeded`, check z-index of header vs target |
| iOS auto-zoom on input focus | Inputs must be `font-size: 16px` minimum |
| `backdrop-filter` missing in headless screenshot | Update Playwright/Chromium; ship the opaque fallback regardless |
| `waitForSelector` timeout after re-render | Use accessible queries: `getByRole`, `getByText` |
| Python Playwright: `Executable doesn't exist` | Run `playwright install chromium` after `pip install playwright` |

## Glass / CSS

| Problem | Fix |
|---------|-----|
| Glass looks like flat grey | Glass needs a coloured field behind it (aurora, photo). Add blurred radial blobs |
| Text unreadable over glass | Test contrast over the brightest blob; strengthen panel or text colour |
| Glass invisible in old browsers | Add `@supports not (backdrop-filter)` → opaque `--glass-strong` |
| Dark mode text too dim | Check `--ink-soft` in dark theme; aim ≥ 4.5:1 over `--glass` |

## Mobile

| Problem | Fix |
|---------|-----|
| Horizontal scrollbar | `overflow-x: clip` on body; audit `min-width` and fixed widths; test at 320px |
| Labels truncated mid-word | Allow wrap, or shorten copy; check `white-space: nowrap` |
| Fixed button covers content | Add `env(safe-area-inset-bottom)` padding to the page bottom |
| Snap carousel hides items under header | Add `scroll-padding-top` to the carousel container |

## Checker (`tools/check.py`)

| Problem | Fix |
|---------|-----|
| FAIL on "placeholder" | The checker flags placeholder *labels* in copy, not the input `placeholder` attribute. If it still fails, grep the copy for `PLACEHOLDER`/`lorem`/`TODO` |
| WARN on percentages | Percentages in CSS are ignored; only visible-copy figures warn. Source or remove them |
| WARN on gradients/radii | Review against the brief: gradients must be material, radii must follow the stated system. Justify in writing |

## GitHub / skills

| Problem | Fix |
|---------|-----|
| Skill not loading in Claude Code | Place the folder under `~/.claude/skills/<name>/SKILL.md` with valid frontmatter (`name`, `description`) |
| Skill not loading in Cursor | Place under `.cursor/skills/<name>/SKILL.md` or use the plugin manifest |
| Frontmatter invalid | `name` must match the folder name; `description` must say when to use it |
