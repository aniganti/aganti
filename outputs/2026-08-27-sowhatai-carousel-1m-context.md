# So What AI — Instagram Carousel — 2026-08-27

**Mode: PROMPT DROP**
**Status: ready for human review before posting.** Post as a carousel in the numbered order below.

---

## Slide 1 — COVER

**Authority prefix:** `SO WHAT:`

**Headline (lime words in bold):**

> CLAUDE READS **750,000 WORDS** IN ONE PROMPT. MOST PEOPLE STILL PASTE ONE FILE. THESE **5 PROMPTS** USE ALL OF IT.

`(SAVE THIS)`

Lime highlight words: `750,000 WORDS` and `5 PROMPTS`.

---

## Slide 2 — 01 · THE CODEBASE AUTOPSY

> You are a staff engineer doing a pre-refactor audit. I am pasting my entire codebase below. Do not summarise it. Return three ranked lists: (1) files never imported anywhere, (2) the five functions with the most callers - the real load-bearing walls, (3) any place the same logic is implemented twice with different behaviour. Cite exact file and line for every item. Where you are under 80% confident, say so instead of guessing.

---

## Slide 3 — 02 · THE 12-MONTH TICKET SWEEP

> Below is every customer support ticket from the last 12 months. Ignore the categories we assigned - they are wrong. Re-cluster the tickets from scratch by underlying root cause. Return the top 8 clusters ranked by volume, and for each: the root cause in one sentence, the ticket count, the month it first appeared, and whether it is growing or shrinking. End with the one cluster we could eliminate entirely with a single fix.

---

## Slide 4 — 03 · THE CONTRADICTION HUNT

> I am pasting every policy document, contract and internal guideline we have. Act as opposing counsel. Find every place where two documents contradict each other, where one promises something another forbids, or where the same term is defined differently in two places. Quote both conflicting passages side by side with their source documents. Rank by how much damage each conflict would do if someone actually enforced it. Do not flag stylistic differences.

---

## Slide 5 — 04 · THE PATTERN YOU CANNOT SEE

> Below is everything I have written this year - notes, journals, saved messages. You have all of it at once, so use it. Tell me: what problem do I describe repeatedly but never solve? What decision have I revisited more than three times? What did I say I would start that never appears again after the first mention? Quote me back to myself with dates. Be blunt - I am not asking for encouragement.

---

## Slide 6 — 05 · THE CLAIM THEY NEVER MAKE

> Here is every piece of public material from my three biggest competitors - landing pages, pricing, docs, changelogs, job posts. First map what each one claims. Then tell me the more valuable thing: what does none of them claim? List five capabilities or promises conspicuously absent across all three, and for each, say whether it is missing because it is hard, because it is unprofitable, or because nobody has thought of it yet.

---

## Slide 7 — THE SO WHAT

> The model stopped being the bottleneck. What you are willing to paste into it is.
>
> A million tokens is roughly 750,000 words - a mid-sized codebase, a year of tickets, every contract you have ever signed. Most people are still using it like a chat box.
>
> Stop asking better questions. Start feeding it everything.
>
> SAVE THIS FOR LATER.
> FOLLOW @SOWHATAI FOR THE PART EVERYONE SKIPS.

---

## CAPTION

```
Claude Opus 5 has a 1 million token context window - 750,000 words in a single prompt, no long-context surcharge.

Most people are still pasting in one file at a time.

That was the right habit when context windows were small.

It is now the single biggest thing holding back your output.

The bottleneck moved.

It is not the model any more - it is what you are willing to give it.

These 5 prompts only work because you can paste everything at once.

The whole codebase. A year of support tickets. Every contract you have signed.

Save these for the next time you catch yourself summarising something before you paste it.

Send this to whoever is still doing this one file at a time.

#SoWhatAI #ClaudeAI #AIProductivity #PromptEngineering #AITools
```

---

## SLIDE IMAGE LINKS

| # | Slide | URL |
|---|---|---|
| 1 | Cover | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/a3cef6f9-ec44-4f34-b327-b416069e640c.jpg |
| 2 | 01 Codebase Autopsy | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/ad529daa-5c89-4f58-ae9a-3ee045e2f225.jpg |
| 3 | 02 Ticket Sweep | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/8b58669f-9829-415a-ac79-6d6e96e02f2d.jpg |
| 4 | 03 Contradiction Hunt | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/b5ddb777-e144-45f3-b219-055eb965635e.jpg |
| 5 | 04 Pattern You Cannot See | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/abf17ceb-c740-4d6b-b75b-3f5b35895748.jpg |
| 6 | 05 Claim They Never Make | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/1b4a2f87-d398-49cf-8e85-cea1453d1278.jpg |
| 7 | The So What | https://d2ol7oe51mr4n9.cloudfront.net/user_3Ggnm4GnD1YaxGsNNQpsKLYdAyO/5244ad05-5eb8-4d7d-97ef-35aee8477176.jpg |

All slides 1080x1080. Cover generated with nano_banana_pro; interior slides rendered in the Higgsfield sandbox (no credit cost).

---

## SOURCES & CLAIM CHECK

Every number in the cover hook and slide 7 traces to the two sources below. Both were checked; they agree.

| Claim | Verdict | Source |
|---|---|---|
| Claude Opus 5 has a **1M token context window** (1M is both default and maximum) | ✅ Confirmed, stated verbatim | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |
| 1M tokens ≈ **750,000 words** (a mid-sized codebase / 1,500-page book / year of chat history) | ✅ Confirmed — standard ~0.75 words-per-token conversion, corroborated in secondary coverage | https://claude5.ai/blog/claude-opus-5-1m-context-window-guide + docs above |
| **No long-context surcharge** — full 1M window at standard API pricing ($5/M input, $25/M output) | ✅ Confirmed in the official Pricing section | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |
| Consistent instruction following / tool calling / reasoning **throughout** the window | ✅ Confirmed — listed under "Long-context work" capability improvements | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |
| 128k max output tokens (context, not used in copy) | ✅ Confirmed | https://platform.claude.com/docs/en/models/opus-5/whats-new-opus-5 |

**Note on framing:** the hook deliberately does NOT claim the 1M window is new this week — Opus 5 shipped 2026-07-24, and earlier models also offered 1M context. The claim is about the *gap between the capability and how people actually use it*, which is defensible and is where the So What AI point of view lives.

### Also researched, not selected
- OpenAI cut GPT-5.6 Sol pricing >20% on 2026-08-21 (input $5→$4, output $30→$20, promo through ~2026-11-21) — strong VERDICT candidate, but the brand's approved example hook already covers a price-drop angle, so it was skipped this run to avoid repetition. Worth queuing for a future VERDICT post.
- Google DeepMind leadership restructure (Hassabis → chairman, Kavukcuoglu operational, Jeff Dean departs) — real stakes but no copy-pasteable payload.
- Cloudflare Kitesurf agent browser runtime; AWS Bedrock AgentCore Web Search GA — too niche for a general audience.

---

## VERIFICATION PERFORMED

- **Cover scrim:** measured the composited background *before* text was drawn. Headline band (y500–940) mean luminance **7.9**, max **27** — effectively pure black, so zero text-over-face collision. Prefix band (y400–480) mean 31, max 91 — lime text reads with high contrast.
- **Subject placement:** row-band brightness of the hero image peaks at y120–480 (mean 108–118) and drops to ~29 by y600, confirming the figure sits in the upper ~45% with the lower 55% clear.
- **Prefix underline:** derived from `draw.textbbox()` bottom + 11px — visually confirmed as an underline, not a strikethrough.
- **Cover and slide 2 inspected visually** at 300x300 after upload. Interior layout confirmed: lime numeral, lime rule, ExtraBold heading, DejaVu regular body, `@SOWHATAI` watermark top-right, all inside margins with no clipping.
