# So What AI — carousel — 2026-08-27

**Mode: PROMPT DROP.** Post the 7 images as a carousel in filename order. Caption is in `caption.txt`.

| # | File | Slide |
|---|---|---|
| 1 | `01_cover.jpg` | Cover |
| 2 | `02_codebase_autopsy.jpg` | 01 · The Codebase Autopsy |
| 3 | `03_ticket_sweep.jpg` | 02 · The 12-Month Ticket Sweep |
| 4 | `04_contradiction_hunt.jpg` | 03 · The Contradiction Hunt |
| 5 | `05_pattern_you_cant_see.jpg` | 04 · The Pattern You Cannot See |
| 6 | `06_claim_never_made.jpg` | 05 · The Claim They Never Make |
| 7 | `07_the_so_what.jpg` | The So What + CTA |

All 1080x1080 JPEG.

---

## Cover hook

**SO WHAT:** CLAUDE READS **750,000 WORDS** IN ONE PROMPT. MOST PEOPLE STILL PASTE ONE FILE. THESE **5 PROMPTS** USE ALL OF IT. *(SAVE THIS)*

Lime highlight words: `750,000 WORDS`, `5 PROMPTS`.

---

## Slide copy (verbatim)

### 02 — THE CODEBASE AUTOPSY
> You are a staff engineer doing a pre-refactor audit. I am pasting my entire codebase below. Do not summarise it. Return three ranked lists: (1) files never imported anywhere, (2) the five functions with the most callers - the real load-bearing walls, (3) any place the same logic is implemented twice with different behaviour. Cite exact file and line for every item. Where you are under 80% confident, say so instead of guessing.

### 03 — THE 12-MONTH TICKET SWEEP
> Below is every customer support ticket from the last 12 months. Ignore the categories we assigned - they are wrong. Re-cluster the tickets from scratch by underlying root cause. Return the top 8 clusters ranked by volume, and for each: the root cause in one sentence, the ticket count, the month it first appeared, and whether it is growing or shrinking. End with the one cluster we could eliminate entirely with a single fix.

### 04 — THE CONTRADICTION HUNT
> I am pasting every policy document, contract and internal guideline we have. Act as opposing counsel. Find every place where two documents contradict each other, where one promises something another forbids, or where the same term is defined differently in two places. Quote both conflicting passages side by side with their source documents. Rank by how much damage each conflict would do if someone actually enforced it. Do not flag stylistic differences.

### 05 — THE PATTERN YOU CANNOT SEE
> Below is everything I have written this year - notes, journals, saved messages. You have all of it at once, so use it. Tell me: what problem do I describe repeatedly but never solve? What decision have I revisited more than three times? What did I say I would start that never appears again after the first mention? Quote me back to myself with dates. Be blunt - I am not asking for encouragement.

### 06 — THE CLAIM THEY NEVER MAKE
> Here is every piece of public material from my three biggest competitors - landing pages, pricing, docs, changelogs, job posts. First map what each one claims. Then tell me the more valuable thing: what does none of them claim? List five capabilities or promises conspicuously absent across all three, and for each, say whether it is missing because it is hard, because it is unprofitable, or because nobody has thought of it yet.

### 07 — THE SO WHAT
> The model stopped being the bottleneck. What you are willing to paste into it is.
>
> A million tokens is roughly 750,000 words - a mid-sized codebase, a year of tickets, every contract you have ever signed. Most people are still using it like a chat box.
>
> Stop asking better questions. Start feeding it everything.
>
> SAVE THIS FOR LATER.
> FOLLOW @SOWHATAI FOR THE PART EVERYONE SKIPS.

---

## Sources & claim check

Both sources checked; they agree.

| Claim | Verdict | Source |
|---|---|---|
| Claude Opus 5 has a **1M token context window** (1M is both default and maximum) | Confirmed, stated verbatim | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |
| 1M tokens ≈ **750,000 words** | Confirmed — standard ~0.75 words/token, corroborated in secondary coverage | https://claude5.ai/blog/claude-opus-5-1m-context-window-guide |
| **No long-context surcharge**; $5/M input, $25/M output | Confirmed in the official Pricing section | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |
| Consistent instruction following / reasoning throughout the window | Confirmed under "Long-context work" | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |

**Framing note:** the hook does not claim the 1M window is new this week — Opus 5 shipped 2026-07-24 and earlier models also offered 1M context. The claim is about the gap between the capability and how people actually use it.

### Researched, not selected
- OpenAI cut GPT-5.6 Sol pricing >20% on 2026-08-21 (input $5→$4, output $30→$20, promo through ~2026-11-21). Strong VERDICT candidate — skipped this run because the brand's approved example hook already works a price-drop angle. Queue for a future post.
- Google DeepMind leadership restructure (Hassabis → chairman, Kavukcuoglu operational, Jeff Dean departs). Real stakes, no copy-pasteable payload.
- Cloudflare Kitesurf agent browser runtime; AWS Bedrock AgentCore Web Search GA. Too niche for a general audience.

---

## Verification performed

- **Cover scrim** measured before text compositing: headline band (y500–940) mean luminance **7.9**, max **27** — text cannot collide with the figure.
- **Subject placement**: hero brightness peaks y120–480, drops to ~29 by y600 — figure sits in the upper ~45%, lower 55% clear.
- **Prefix underline** derived from `textbbox()` bottom + 11px — renders as an underline, not a strikethrough.
- **Margins** measured on every slide: left 80–90px, right ≥92px, bottom ≥92px. (Slide 7 initially overran to a 10px right margin; the body wrapper was changed from character-count to measured pixel width and all slides rebuilt.)
- Cover, slide 3 and slide 7 inspected visually at full render.

## Rebuilding

`build_slides.py` regenerates all seven slides from `heroFinal.webp` + `Montserrat-ExtraBold-subset.ttf` (both in the scratchpad build dir). Interior slides need no generated imagery.
