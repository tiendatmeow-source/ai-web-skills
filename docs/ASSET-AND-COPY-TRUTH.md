# Asset and copy truth — provenance, rights, and truthful interfaces

## Product truth before visual polish

Keep a compact fact ledger while building:

| Claim or asset | Source / owner | Verified? | Allowed wording/use | Open question |
|---|---|---|---|---|
| | | | | |

Do not infer facts from a visual mock or generated image. If example
content is invented for a prototype, mark it as sample/demo data in the
interface and report. Don't fabricate testimonials, client logos,
addresses, availability, product behavior, or performance metrics.

## Images and visual assets

- Prefer user-supplied and product-owned material. Keep originals
  unchanged; work on copies and preserve source filenames where useful.
- Record source URL, creator, license/permission, acquisition date,
  modifications, and required credit. Publicly reachable does not mean
  reusable.
- Stock/stand-in imagery must not imply it depicts the user's staff,
  location, customers, or exact product. Label draft/stand-in use.
- Generated imagery is illustrative, not documentary proof. Do not
  generate fake UI screenshots, logos, data, receipts, or products and
  present them as real.
- Provide meaningful alt text for informative images; empty alt for
  decorative imagery. Never put essential copy only inside an image.
- Set intrinsic dimensions/aspect ratio, crop deliberately, compress,
  and lazy-load only below-fold media when appropriate.
- Keep attribution in the project/report where the license asks for it.

## Copy and UI states

- A visible claim must be sourced or rewritten as a non-factual
  description. The user's content wins; ask before materially changing
  approved factual language.
- Mark sample data; do not make a prototype pretend to be connected to
  a service it does not call.
- Every CTA says what happens. Success/error messages describe the
  outcome and next action, not a vague emotion or apology.
- Placeholder attributes may help input usability; literal placeholder
  marketing content such as TODO/PLACEHOLDER/lorem must never ship.

## Third-party skill and code provenance

See `docs/THIRD-PARTY-NOTICES.md`. Do not paste large upstream skill
files or bundled databases into this repo. Adapt only concise concepts
needed for this workflow, write original instructions, preserve
attribution, and re-check license obligations before redistributing
upstream code, data, images, or copied prose.
