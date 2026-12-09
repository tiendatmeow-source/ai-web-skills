---
name: content-honesty
description: Never invent facts, numbers, testimonials, or placeholders. Use when writing any page content. Supply real copy or a content file, verify every figure, and search for placeholder markers before shipping.
license: MIT
---

# Content Honesty

Keep the fact and asset ledger from `docs/ASSET-AND-COPY-TRUTH.md`.
A visually convincing mock, generated image, or sample value is not
proof that a claim or feature is real. — never invent

The most damaging AI design habit is invented content: made-up
statistics, fake testimonials, placeholder labels, lorem ipsum shipped
to production. A beautiful page with false numbers is worse than an
ugly page with true ones.

## Rules

1. **Every number must be sourced.** If you cannot cite it, do not
   print it. "Trusted by 10,000 users" without a source is a false
   claim about someone's business.
2. **No placeholders in shipped copy.** Search the output for
   `PLACEHOLDER`, `lorem`, `TODO`, `XXX`, `TBD`, `[insert ...]`.
   The input `placeholder` *attribute* (hint text) is fine — labels
   left in visible copy are not.
3. **No invented testimonials, logos, or quotes.** If the brief has
   no testimonials, design without them. Do not write "Sarah said…".
4. **Supply a content file.** For real projects, the brief should
   include the actual copy, figures, and names. If content is missing,
   ask for it or write simpler copy that needs no facts.
5. **Distinguish demo from production.** A demo chat that answers by
   keyword must say so in the UI ("Bản demo trả lời theo từ khóa").
   Never let a demo pass as a real backend.
6. **Dates and times are real or absent.** A live clock shows real
   time in the user's timezone. A fake "updated yesterday" is a lie.

## How to check (2 minutes)

```bash
# Placeholder markers in visible copy
grep -ri "placeholder\|lorem\|todo:" page.html | grep -v 'placeholder='

# Figures that need a source (review each one by hand)
grep -oE '[0-9]+(\.[0-9]+)?%' page.html
grep -oE '\$[0-9,]+' page.html

# Full checker (includes these scans)
python3 tools/check.py page.html
```

## When the user asks for fake content

If the user explicitly wants placeholder content for a mockup, label
it visibly as a mockup in the UI and in your summary. Never silently
ship invented numbers as if they were real.

## Checklist

- [ ] Every figure sourced or removed
- [ ] No placeholder/lorem/TODO in copy (checker + grep)
- [ ] No invented testimonials, logos, quotes
- [ ] Demo behaviour labelled as demo in the UI
- [ ] Human checked every number before shipping
