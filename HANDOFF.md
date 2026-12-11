# Video Ad Pipeline — Handoff

Everything agreed so far, so a new Claude session can pick up where we left off.
Last updated: 2026-12-11. Companion file: `BRIEF_TEMPLATE.md` (weekly creative brief).

---

## 1. The goal

Produce **50 video ads per week** (can scale to 100) for **AppLovin**, advertising a **protein powder drink for people over 60**
(supports muscle strength as you age), without a creative team.

- **Run by chat.** Each week someone opens a Claude session and says e.g. "Create this week's ads from briefs/2026-W51.md".
  Claude writes scripts, generates clips, assembles videos and delivers them. Two human approvals: scripts, then samples.
- **Format:** 1080×1920 (9:16) MP4, **~50 seconds**, captions burned in.
- **Presenters:** **5 AI avatars** (ages ~55–75, mix of men and women). Voice need NOT be consistent per avatar.
- **Plus non-avatar formats** (section 6).

## 2. Tools and decisions

| Area | Decision |
|---|---|
| Orchestration | Python + **FFmpeg**, driven from chat. No n8n/Make/Airtable/Creatomate |
| Scripts & strategy | Written by Claude (no Anthropic API key needed), from the strategist's weekly brief |
| Video generation | **Higgsfield via Claude connector** (`https://mcp.higgsfield.ai/mcp`, paid plan, plan credits) |
| ↳ Avatar portraits & scene stills | **Seedream 5.0 Pro** (~2.5 credits/image). The 5 avatar faces are made once and reused as start images |
| ↳ Talking presenter | **Seedance 2.5** (voice + lip sync in one pass, ~35 credits/5s @720p) for hooks; cheaper lip-sync (Speak 2.0 ~14/5s or Kling route ~9/5s) for shared bodies. Compare in pilot |
| ↳ Product / lifestyle footage | **Seedance Pro** (silent, ~8 credits/5s @720p). Avoid Seedance 2.5 for bulk b-roll |
| Voice & narration | **ElevenLabs** (owner subscribes): narration for non-avatar formats, optional voice for lip-sync route, and word timestamps for captions |
| Caption timing | ElevenLabs timestamps where its audio is used; **Whisper** (needs `huggingface.co` allowed) for Seedance-voiced clips |
| Code & recipes | Private **GitHub repo** |
| Clip library & finished ads | **Cloud storage** (S3 or Cloudflare R2 preferred, or Google Drive). Still to set up |
| Competitor research | **Foreplay connector** (`public.api.foreplay.co/mcp`) or Apify scraper, to be set up. Optional weekly scheduled report |
| Rates above | From Higgsfield's pricing page and third-party guides, **unverified**. Measure in pilot |

## 3. Reference ad: breakdown of the example the owner likes

A US Black Friday ad for a protein powder ("Muscle Defense" by ApexLabs), 56s.
**Use it for structure and style only. Don't copy its wording, footage or brand.**

| Time | Section | What is said (paraphrased) | On screen |
|---|---|---|---|
| 0–7s | Hook | "Quick warning for anyone on the fence… the sale price disappears tonight" | Presenter + yellow **⚠ LAST DAY** tag + bold white **ENDS TONIGHT** headline |
| 7–13s | Urgency | "Last day to get it at this price" | Product in hand → presenter |
| 13–20s | Offer | "Up to 67% off, plus a free bonus guide, free shipping" | Red/yellow **UP TO 67% OFF** badge over product shots |
| 20–30s | How to buy | "No code… add to cart, go to checkout, discount applies" | Phone checkout screen, product off a shelf |
| 30–37s | Deadline | "Sale ends at midnight and the bonus goes with it" | Presenter |
| 37–48s | Scarcity + guarantee | "Small batches, sells out… 60-day money-back guarantee" | Warehouse shots, red **SOLD OUT** stamp |
| 48–55s | CTA | "Only thing you're racing is the clock, not the risk. Tap the link…" | Presenter → yellow **TAP BELOW 👇** pill |
| 55–60s | End card | Recap: discount, bonus, free shipping, ends tonight | Product shot + TAP BELOW pill |

**Style spec to replicate:**
- Cut every **1.5–3s**, about **50/50** presenter and product footage.
- Captions: **2–4 words at a time**, black bold sans-serif on a **white rounded box**, fixed at about **70% screen height**.
- A few bold accent graphics at key moments only: yellow tag/pill, red discount badge, red "SOLD OUT"-style stamp.
- One presenter per ad in one setting, talking directly to camera, warm and energetic.

## 4. Ad structure for our ads (~50s)

| Part | Length | Content |
|---|---|---|
| Hook | **5s** (credits bill in 5s blocks) | Avatar + headline tag (e.g. "⚠ OVER 60? READ THIS") |
| Body A: problem → product → offer | ~22s | Avatar cut with product shots + offer badge |
| Body B: trust and urgency | ~12s | Guarantee or scarcity graphic, product shots, avatar |
| CTA + end card | ~7–10s | Avatar → product shot + **TAP BELOW 👇** + offer recap |

## 5. How a batch is built (50 ads/week, default = unique hooks)

- 5 avatars × 10 ads each. **Every ad has its own 5s hook** (50 hooks); Body A, Body B and CTA are shared within each avatar.
- About 8 min of talking video/week. Estimated **~2,800 credits/week, about $140** with Seedance 2.5 hooks (Option B);
  **about $65–95** if cheaper lip-sync is used throughout (Option C). Fully unique scripts: about $225/week.
- Other approaches per batch: *mix-and-match* (cheapest, groups of ads share hooks) or *fully unique*.
- File naming: `Av03_Hook17_BodyA1_BodyB2_CTA01.mp4` (+ format code for non-avatar ads); manifest CSV with all script text.
- Clips are versioned (`Hook17_v2`) so results map to the exact version that ran.

## 6. Ad formats

1. **Avatar talking head** (reference-ad style), the default.
2. Non-avatar formats (cheaper, ~10–40% of avatar credits). Pilot candidates marked ★:
   - ★ **Gift for mum and dad**: targets adult children 35–55
   - ★ **"How much protein is in your breakfast?"** comparison cards (real nutrition figures only)
   - ★ **Making the drink / unboxing** with satisfying sound and offer captions
   - Day-in-the-life "still got it" montage with narration
   - 3 easy ways to use it (recipes)
   - "Signs you may benefit from more protein after 60" listicle (careful wording)
   - Myth vs fact (sourced facts only, approved by strategist/compliance)
   - What's inside (label facts only)
   - Offer/urgency card
   - Real customer UGC (real people only, incentives disclosed)
   - **Avoid:** before/after bodies, hospitals/doctors/falls imagery

## 7. Compliance rules (bake into every script)

Not legal advice. The owner should have the first batch reviewed if they have a compliance contact.

1. **No disease or treatment claims.** Don't say "treats/reverses/cures muscle atrophy or sarcopenia".
   Use wording like "supports muscle strength as you age" or "Xg protein to help maintain muscle".
2. **Avatar = presenter, never a fake customer.** No invented testimonials ("I'm 67 and this changed my life").
   (FTC fake-reviews rule; platform policies.)
3. Only state offers, prices, guarantees and numbers the owner has confirmed.
4. Avoid fear-mongering about ageing. Keep the tone positive and empowering.
5. **AI-generated scenes must not imply false facts** (e.g. "sold out" stamps or packed warehouses unless true).
6. Generated clips must contain **no AI-rendered text**. All on-screen text is added in post (FFmpeg).

## 8. How it's built (assembly)

Each ad is a **recipe** (JSON) listing sections; the **voice is the backbone** and visuals cut to product shots every 2–3s while it plays.

1. **Generate raw clips** in Higgsfield (talking parts, product shots) and narration in ElevenLabs.
2. **Normalise** all clips: 1080×1920, 30fps, same codec, same audio loudness.
3. **Word timings** from ElevenLabs or Whisper, matched to the known script text.
4. **Recipe** chooses voice sections, cutaway visuals, tags, badges, music.
5. **Overlays**: captions (2–4 words, black bold on white rounded box, ~70% height, slightly larger for 60+), tags, badges, TAP BELOW pill, as PNGs placed by FFmpeg inside AppLovin safe zones.
6. **Audio**: voice crossfades between sections, music ducked under speech, loudness normalised.
7. **Render + automatic checks** (length, loudness, black/frozen frames) + **contact sheet** per ad for fast review.

**Changing a clip** = regenerate only that clip (credits only for new speech/footage), update recipes, re-render (free, ~1 min/ad).
Text, order, badges, music and cut-downs are free changes.

Proposed repo layout:
```
video-ad-pipeline/
  HANDOFF.md, BRIEF_TEMPLATE.md, CLAUDE.md (standing instructions), LEARNINGS.md, COMPETITORS.md
  brand/      product.yaml, photos/, logo, fonts
  style/      style.yaml (captions, colours, badges, safe zones)
  pipeline/   normalise.py, captions.py, overlays.py, assemble.py, recipes.py, batch.py, qc.py, storage.py
  briefs/     2026-W51.md ...
  batches/    2026-W51/ scripts.json, recipes/, manifest.csv   (video files live in cloud storage)
```

## 9. Weekly flow

| Step | Who | What |
|---|---|---|
| 1 Brief | Strategist | Fills `BRIEF_TEMPLATE.md`: test variable, offer, angles, hooks (V/I), approved claims, last week's results |
| 2 Start | Owner/strategist | "Create this week's ads from briefs/2026-Wxx.md" |
| 3 Scripts | Claude → strategist approves | Script table by avatar/format/angle |
| 4 Clips | Claude | Higgsfield clips + ElevenLabs narration |
| 5 Samples | Claude → strategist approves | 2–3 finished ads |
| 6 Render | Claude | Full batch + checks + contact sheets |
| 7 Deliver | Claude | Upload to cloud storage, manifest |
| 8 Launch | Owner | Upload to AppLovin |
| 9 Learn | Strategist → Claude | AppLovin report → breakdown by part → `LEARNINGS.md` → next brief |

## 10. Pilot (first session)

1. **First, check the Higgsfield connector**: which models it exposes (Seedream 5.0 Pro, Seedance Pro, Seedance 2.5?), whether it accepts uploaded start images, and how clips are returned. If it's limited, report alternatives before building.
2. Build the toolkit and style; render 1 ad end to end with test clips.
3. Create avatar portraits in Seedream; owner picks 5.
4. Make ~10 product scenes from the owner's photos.
5. Compare the same hook: Seedance 2.5 vs cheap lip-sync (+ElevenLabs voice). Log credits.
6. Render **5 avatar ads + 1 each of the ★ non-avatar formats**.
7. Owner runs them on AppLovin (CTR, installs per thousand impressions) before scaling.

## 11. Network approvals likely needed

`huggingface.co` (Whisper model), `api.elevenlabs.io` (+ API key via the secure credential form), Higgsfield's clip download host,
and the chosen storage host. Each is a one-time approval card. Never paste keys into chat.

## 12. Setup checklist (owner)

- [ ] **Higgsfield** paid plan + custom connector `https://mcp.higgsfield.ai/mcp` at https://claude.ai/customize/connectors
- [x] **Private GitHub repo** `gct-dev89/video-ad-pipeline` created, Claude GitHub App installed, HANDOFF.md and BRIEF_TEMPLATE.md committed
- [ ] **ElevenLabs** API key ready (Claude asks via the secure form)
- [ ] **Product details** (section 13), **10–20 photos** + logo
- [ ] Optional but valuable: **real customer reviews** / survey answers
- [ ] **Storage**: S3/R2 or Google Drive (can wait until after the pilot)
- [ ] Optional: **Foreplay** (or similar) connector for competitor research
- [ ] Start a **new session** with the repo attached: "Read HANDOFF.md and build the pilot."

## 13. Product details (TO BE FILLED IN BY OWNER)

- Brand name:
- Product name:
- Protein per serving / key ingredients:
- Flavour(s):
- Price:
- Current offer (discount / free shipping / bundle / bonus):
- Guarantee:
- Landing page URL:
- Anything you must or must not say:

## 14. Open questions

- Higgsfield connector capabilities (see section 10, step 1); whether Seedance 2.5 is live on Higgsfield.
- Real credits per clip, then pick a Higgsfield plan (~6–12k credits/month likely; plan credits expire monthly).
- Option B (Seedance 2.5 hooks) vs Option C (cheap lip-sync) after the quality comparison.
- Storage choice; approval via chat or repo.
- AppLovin campaign type for a web-checkout physical product (confirm with account rep).
