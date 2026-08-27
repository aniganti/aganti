import os, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT  = os.environ.get("OUTDIR", os.path.join(HERE, "out"))
os.makedirs(OUT, exist_ok=True)

MB = os.path.join(HERE, "Montserrat-ExtraBold-subset.ttf")
DJ = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
LIME = (198, 241, 53); OFF = (245, 245, 240); S = 1080

def f(p, s): return ImageFont.truetype(p, s)

def wrap_px(text, fnt, d, maxw):
    """Wrap on measured pixel width, not character count."""
    out = []
    for para in text.split("\n"):
        if not para.strip():
            out.append(""); continue
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if d.textlength(t, font=fnt) <= maxw or not cur:
                cur = t
            else:
                out.append(cur); cur = w
        if cur: out.append(cur)
    return out

def ww(words, fnt, d, maxw):
    lines = []; cur = []
    for w in words:
        t = cur + [w]
        if d.textlength(" ".join(x[0] for x in t), font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = [w]
    if cur: lines.append(cur)
    return lines

# ---------- SLIDE 1 : COVER ----------
hero = Image.open(os.path.join(HERE, "heroFinal.webp")).convert("RGB")
im = Image.new("RGB", (S, S), (0, 0, 0))
im.paste(hero, (0, 0))

m = Image.new("L", (S, S), 0); md = ImageDraw.Draw(m)
for y in range(S):
    v = 0 if y < 195 else (int(245 * (y - 195) / 300) if y < 495 else 245)
    md.line([(0, y), (S, y)], fill=v)
m = m.filter(ImageFilter.GaussianBlur(40))
im = Image.composite(Image.new("RGB", (S, S), (6, 7, 5)), im, m)
d = ImageDraw.Draw(im)

pf = f(MB, 54); px, py = 80, 405
d.text((px, py), "SO WHAT:", font=pf, fill=LIME)
bb = d.textbbox((px, py), "SO WHAT:", font=pf)
d.rectangle([px, bb[3] + 11, bb[2], bb[3] + 17], fill=LIME)

HL = "CLAUDE READS 750,000 WORDS IN ONE PROMPT. MOST PEOPLE STILL PASTE ONE FILE. THESE 5 PROMPTS USE ALL OF IT."
HI = {2, 3, 14, 15}
words = [(t, i in HI) for i, t in enumerate(HL.split())]
top = bb[3] + 48; avail = 930 - top
for sz in range(74, 39, -2):
    hf = f(MB, sz); lh = int(sz * 1.16); lines = ww(words, hf, d, 920)
    if len(lines) * lh <= avail: break
y = top
for ln in lines:
    x = 80
    for t, lm in ln:
        d.text((x, y), t, font=hf, fill=LIME if lm else OFF)
        x += d.textlength(t + " ", font=hf)
    y += lh
d.text((80, y + 20), "(SAVE THIS)", font=f(MB, 34), fill=OFF)
im.save(os.path.join(OUT, "01_cover.jpg"), quality=94)

# ---------- INTERIOR SLIDES ----------
def interior(path, num, head, body):
    im = Image.new("RGB", (S, S)); d = ImageDraw.Draw(im)
    for y in range(S):
        t = y / S
        d.line([(0, y), (S, y)], fill=(int(11 + 15 * t), int(13 + 17 * t), int(10 + 14 * t)))
    wm = f(MB, 22); tw = d.textlength("@SOWHATAI", font=wm)
    d.text((S - 90 - tw, 52), "@SOWHATAI", font=wm, fill=(122, 134, 112))
    y = 138
    if num:
        nf = f(MB, 116); d.text((90, y), num, font=nf, fill=LIME)
        y = d.textbbox((90, y), num, font=nf)[3] + 26
    d.rectangle([90, y, 186, y + 8], fill=LIME); y += 54
    hf = f(MB, 58)
    for ln in wrap_px(head, hf, d, 900):
        d.text((90, y), ln, font=hf, fill=OFF); y += 68
    y += 28
    for sz in range(40, 17, -1):
        bf = f(DJ, sz); lh = int(sz * 1.45)
        ls = wrap_px(body, bf, d, 900)
        if y + len(ls) * lh <= 1000: break
    for ln in ls:
        d.text((90, y), ln, font=bf, fill=(228, 230, 222)); y += lh
    im.save(path, quality=94)

P2 = "You are a staff engineer doing a pre-refactor audit. I am pasting my entire codebase below. Do not summarise it. Return three ranked lists: (1) files never imported anywhere, (2) the five functions with the most callers - the real load-bearing walls, (3) any place the same logic is implemented twice with different behaviour. Cite exact file and line for every item. Where you are under 80% confident, say so instead of guessing."
P3 = "Below is every customer support ticket from the last 12 months. Ignore the categories we assigned - they are wrong. Re-cluster the tickets from scratch by underlying root cause. Return the top 8 clusters ranked by volume, and for each: the root cause in one sentence, the ticket count, the month it first appeared, and whether it is growing or shrinking. End with the one cluster we could eliminate entirely with a single fix."
P4 = "I am pasting every policy document, contract and internal guideline we have. Act as opposing counsel. Find every place where two documents contradict each other, where one promises something another forbids, or where the same term is defined differently in two places. Quote both conflicting passages side by side with their source documents. Rank by how much damage each conflict would do if someone actually enforced it. Do not flag stylistic differences."
P5 = "Below is everything I have written this year - notes, journals, saved messages. You have all of it at once, so use it. Tell me: what problem do I describe repeatedly but never solve? What decision have I revisited more than three times? What did I say I would start that never appears again after the first mention? Quote me back to myself with dates. Be blunt - I am not asking for encouragement."
P6 = "Here is every piece of public material from my three biggest competitors - landing pages, pricing, docs, changelogs, job posts. First map what each one claims. Then tell me the more valuable thing: what does none of them claim? List five capabilities or promises conspicuously absent across all three, and for each, say whether it is missing because it is hard, because it is unprofitable, or because nobody has thought of it yet."
P7 = "The model stopped being the bottleneck. What you are willing to paste into it is.\n\nA million tokens is roughly 750,000 words - a mid-sized codebase, a year of tickets, every contract you have ever signed. Most people are still using it like a chat box.\n\nStop asking better questions. Start feeding it everything.\n\nSAVE THIS FOR LATER.\nFOLLOW @SOWHATAI FOR THE PART EVERYONE SKIPS."

interior(os.path.join(OUT, "02_codebase_autopsy.jpg"),   "01", "THE CODEBASE AUTOPSY",       P2)
interior(os.path.join(OUT, "03_ticket_sweep.jpg"),       "02", "THE 12-MONTH TICKET SWEEP",  P3)
interior(os.path.join(OUT, "04_contradiction_hunt.jpg"), "03", "THE CONTRADICTION HUNT",     P4)
interior(os.path.join(OUT, "05_pattern_you_cant_see.jpg"),"04", "THE PATTERN YOU CANNOT SEE", P5)
interior(os.path.join(OUT, "06_claim_never_made.jpg"),   "05", "THE CLAIM THEY NEVER MAKE",  P6)
interior(os.path.join(OUT, "07_the_so_what.jpg"),        "",   "THE SO WHAT",                P7)

for fn in sorted(os.listdir(OUT)):
    p = os.path.join(OUT, fn)
    if fn.endswith(".jpg"):
        print(fn, Image.open(p).size, os.path.getsize(p), "bytes")
