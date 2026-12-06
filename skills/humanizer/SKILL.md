---
name: humanizer
description: Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose for AI tells: not-X-but-Y contrasts, one-line closers, staged openers, forced triads, dashes everywhere, inflated claims, sales language, stock AI words, bold labels, or filler.
license: MIT
metadata:
  version: "4.0.0-adapted"
  source: "https://github.com/blader/humanizer"
---

# Humanizer — remove AI writing patterns (adapted)

> Adapted from [blader/humanizer](https://github.com/blader/humanizer)
> (MIT License, v4.0.0). This file is an original summary of its
> principles for use alongside frontend-design-pro. For the full
> 35-pattern catalogue, install the original skill from its repository.

Rewrite AI-sounding text so it reads like the writer, not a chatbot.
Keep what it says. Every sentence kept must add something the reader
did not already have.

## Why AI text sounds the way it does

A language model writes whatever is most likely to come next, so by
default it makes the choice that fits the widest range of readers. A
person chooses for one reader and one subject, so their choices are
uneven and specific. Every pattern below is one form of the default
choice: staging, rhythm by rule, inflation, formatting by rule,
leftovers, wrong reader.

## How to work

1. **Mark the tells.** Read the whole text once, strongest first.
   Check paragraph shape too: a contrast split across two sentences,
   three parallel examples, the same closer after every section.
2. **Draft the rewrite.** Keep every supported claim. Shorten dull
   parts, merge or split paragraphs, reorder as needed. Where text is
   generic, add a specific detail you know is true. If a sentence needs
   a detail you do not have, ask or write a simpler sentence.
3. **Check the draft.** Confirm no fact, name, number, date, quote, or
   citation was dropped or changed. Read aloud for anything still
   AI-sounding, then re-check the tells that most often survive:
   contrasts, closers, triads, dashes, bold labels.
4. **Write the final version.** State each point directly. Vary
   sentence length.

**Voice:** if the user gives a writing sample, match it — sentence
length, word choice, punctuation, openings. The sample overrides the
patterns. Without a sample, match the kind of text: personal writing
keeps opinions and uncertainty; technical text stays neutral and plain.
Informal text (chat, rants) is often human already — leave lowercase,
fragments, and emphatic stops alone unless two unrelated tells appear
together.

## The strongest patterns (act on one sighting)

### 1. Not X but Y
"Not just X, but Y" / "It's not X, it's Y" / split across sentences.
The negative half names something nobody claimed, so the positive half
sounds larger. State the point directly. Keep a contrast only when the
negative half corrects a belief the reader actually holds.

- Before: "It's not merely a song, it's a statement."
- After: "The heavy beat makes the song sound more aggressive."

### 2. One-line closers and dramatic fragments
A one-sentence paragraph restating the previous paragraph ("That is the
real win." / "Read that again."). Cut a closer that repeats. Keep it
only when it adds a fact the example does not show.

### 3. Staged openers
"Here's the thing:", "Let's dive in", "In today's fast-paced world".
Start with the fact instead.

### 4. Forced triads
Three parallel items where two would do, or where the third adds
nothing. Use the number the meaning asks for.

### 5. Dashes everywhere
Em-dashes as default punctuation. Use commas, colons, or periods.
Keep dashes only at the rate the writer's sample uses them.

### 6. Inflated claims and sales language
"Revolutionary", "game-changing", "unlock", "supercharge", "delve".
Replace with the plain fact. If it is ordinary, say so plainly.

### 7. Stock AI words
"Delve, tapestry, landscape, realm, pivotal, crucial, robust,
leverage, seamless, elevate, underscore, showcase." Swap each for the
specific word the sentence means.

### 8. Bold labels and title case by rule
**Performance:** ... applied to every item. Use bold only where it
helps scanning, and sentence case.

### 9. Filler and hedging
"At the end of the day", "It is worth noting", "In order to", "Due to
the fact that". Cut, or write the short version.

### 10. Chatbot residue
"As an AI", "I hope this helps!", "Let me know if you need anything
else", apologies for things that did not happen. Remove — the reader
did not ask for the wrapper.

## For web copy specifically

- Headlines: one claim, plain words. No "not X but Y" headlines.
- Buttons: say what happens ("Save changes", not "Submit").
- Empty/error states: explain what happened and how to fix it, in the
  interface's voice. Errors do not apologise.
- Vietnamese copy: the same patterns exist in Vietnamese ("Không chỉ
  X mà còn Y", "Hãy cùng khám phá", "Trong thời đại số"). Apply the
  same rules — state the point directly, keep the writer's voice.

## What to return

Default: the rewrite, a short list of tells that survived it, and the
final rewrite. File mode: read the whole file from disk first, change
prose only (keep code, commands, paths, link targets unchanged), then
report how many sections you reviewed.
