# Third-party notices and source map

This project synthesizes methods from these public repositories. The
new `design-intelligence` skill is an original, concise orchestration
written for this repo; it does not bundle upstream databases, scripts,
images, or wholesale skill text. Check the source repositories for
current terms before copying any upstream material.

## Sources

| Source | Source material used as inspiration | License / notice |
|---|---|---|
| [Anthropic `frontend-design`](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Subject-specific art direction, anti-default critique, brief → review → build → critique, typography and plain-language UI copy | Apache-2.0; see source `LICENSE.txt`. Our pre-existing `frontend-design-pro` is an adaptation; modified instructions are described in its file header and this project's history. |
| [NextLevelBuilder `ui-ux-pro-max-skill`](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Priority-ordered UX checks, targeted evidence searches, stack detection, verify result fit and do not fabricate absent search output | MIT, Copyright (c) 2024 Next Level Builder. We do not bundle its CSV data or search engine. |
| [Leonxlnx `taste-skill`](https://github.com/leonxlnx/taste-skill) | Product-led art direction, preserve product truth, real assets, measured browser checks, restraint around effects | MIT, Copyright (c) 2026 Leonxlnx. The repository has many assets/references; none are copied here. |
| [Damir Sokolovsky `unslop`](https://github.com/heydamir/unslop) | Diagnose concrete visual tells; work in ordered craft passes; preserve working behavior; avoid gratuitous redesign | CC BY 4.0, Copyright / creator attribution: Damir Sokolovsky (@heydamir), [site](https://heydamir.design/unslop). The skill was summarized and re-authored here; this is not a copy of its source file or references. |
| [blader `humanizer`](https://github.com/blader/humanizer) | Humanizer skill already in this repo | MIT; see root `LICENSE` attribution. |

## Changes and boundaries

- `skills/design-intelligence/SKILL.md` is a new synthesis, not an
  upstream skill file. It combines brief-driven design with task
  context, UX priority, evidence-grounded search, product-led
  distinctiveness, staged audit/fixes, truthfulness, and report gates.
- We intentionally do **not** adopt rigid source-specific rules that
  are not universally valid (fixed screenshot sets, fixed image counts,
  rigid section heights, mandatory effects, mandatory photo-only
  approaches, fixed CSS values, or tool-specific hooks). User intent,
  product context, accessibility and stack decide.
- Do not represent upstream search catalogs/results as present here.
  If an external/local tool is absent, say the method used is
  reasoned from the brief, not from that dataset.
- This notice is source attribution, not a legal opinion. Maintain
  original upstream licenses/notices when any substantial upstream
  file/code/data is later introduced. Do not relicense CC BY
  adaptations as MIT without checking compatibility and obligations.
