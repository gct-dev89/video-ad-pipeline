# Video Ad Pipeline — Handoff

Everything agreed so far, so a new Claude session can pick up where we left off.
Last updated: 2026-12-11 (product switched to Formula No. 1). Companion file: `BRIEF_TEMPLATE.md` (weekly creative brief).

---

## 1. The goal

Produce **50 video ads per week** (can scale to 100) for **AppLovin**, advertising **Formula No. 1 by Botanical Synthesis**
(the owner's own brand): a botanical massage oil for sore, tired muscles and stiff joints, aimed mainly at **adults 55+**.
Product changed on 2026-12-11 from a protein drink. Ignore any leftover protein references.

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
| Video generation | **ElevenLabs Image & Video (primary, owner already subscribes)** via the hosted ElevenLabs connector `https://api.elevenlabs.io/v1/mcp` (OAuth, add as custom connector). Also available via API (`POST /v1/flows/video`). One subscription for images, video, voice, lip-sync and captions. **Higgsfield = fallback** if ElevenLabs' models, limits or credit costs don't work out |
| ↳ Avatar portraits & scene stills | ElevenLabs image models (e.g. Nano Banana Pro, Flux); the 5 avatar faces are made once and reused as start images. **Never base an avatar on a real person or UGC creator's likeness** |
| ↳ Lip sync | Kling 2.5 Turbo has **no lip sync** (test ad drifted badly). Default: voiceover over non-speaking avatars. For on-camera lines: Sync 3 on an existing clip (~810 credits est. for a 5s clip) or OmniHuman 1.5 from a still (~975 est. for one short line). |
| ↳ Talking presenter | **Seedance 2.5 / 2.0** (video + voice in one pass) on ElevenLabs, **or** ElevenLabs voice + lip-sync (OmniHuman 1.5 / Veed / Sync / Creatify Aurora) on an avatar clip. Compare in pilot |
| ↳ Product / lifestyle footage | Seedance / Kling / Veo image-to-video on ElevenLabs, using the owner's **product photos as start images** so the bottle stays accurate |
| Voice & narration | **ElevenLabs** voices: narration, lip-sync route audio, and word timestamps for captions |
| Caption timing | ElevenLabs timestamps where its audio is used; **Whisper** (needs `huggingface.co` allowed) for Seedance-voiced clips |
| Code & recipes | Private **GitHub repo** |
| Clip library & finished ads | **Cloud storage** (S3 or Cloudflare R2 preferred, or Google Drive). Still to set up |
| Competitor research | **Foreplay connector** (`public.api.foreplay.co/mcp`) or Apify scraper, to be set up. Optional weekly scheduled report |
| Assets | Owner's **Google Drive** `UGC` folder (owned by miglebar). **Owner decisions 2026-12-11:** avatars/story are AI-generated, but **every product shot comes from the real b-roll videos** in the UGC folder (any b-roll video in the footage inventory; not hooks, body takes, testimonials, edited exports or stills). Never AI-generate the product (it came out oversized with a garbled label). Avatars never hold or show the product: the ad cuts from avatar clips to b-roll. Skip the `video-output-*` exports (burned-in results claim). Large files download via `drive.usercontent.google.com` while link-shared (connector limit is 10 MB/file) |
| Costs | Higgsfield figures in section 5 are estimates for comparison only. **Measure ElevenLabs credits per clip in the pilot** and check the plan's video limits (a third-party review says Starter caps at ~211 s of video) |

## 3. Reference ad: breakdown of the example the owner likes

A US Black Friday ad for a protein powder ("Muscle Defense" by ApexLabs), 56s. A different product category, but the **structure and style** carry over.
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
| Hook | **5s** (credits bill in 5s blocks) | Avatar + headline tag (e.g. "⚠ STIFF BACK IN THE MORNING?" or "25% OFF ENDS SOON") |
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
   - ★ **Application demo**: close-ups of oil massaged into a knee, lower back, shoulders, hands; the warmth; absorbs, no residue
   - ★ **Gift for mum and dad**: targets adult children 35–55 ("what I sent my dad for his back after gardening")
   - ★ **Evening ritual / unboxing**: bottle, a few drops, slow massage, calm sound design, offer captions
   - Day-in-the-life "keep doing what you love" montage (gardening, golf, walks, grandkids) with narration
   - "Why no menthol?" sensory explainer: no burn, light natural scent, no greasy residue (sensory only, no efficacy comparison)
   - "Plants behind it" story: terpenes from familiar plants (lavender, citrus peel, hops), made in Chicago, cannabis-free (sensory and origin facts only)
   - Real-review montage: real customer quotes about **scent, texture, warmth, routine, satisfaction** (not pain cures), with permission
   - Offer/urgency card: $59 → **$44**, free US shipping, 30-day guarantee
   - **Avoid:** before/after, doctors/hospitals/injury imagery, pill bottles being thrown away, comparison charts vs OTC drugs

## 7. Compliance rules (bake into every script, caption and overlay)

Not legal advice.

Why: Formula No. 1 is a botanical oil **without** OTC external-analgesic drug status / Drug Facts panel. In the US, claiming it relieves pain or
treats conditions can make it an unapproved drug (FDA) and an unsubstantiated health claim (FTC), and AppLovin/Meta can reject ads or ban the account.

**Approach (owner's decision, 2026-12-11): pain-forward but honest.** The owner accepts the higher platform risk of this approach.

**Allowed framing (use these):**
- **Lead with the pain problem, bluntly** (describes the viewer, not a product claim): "Back so stiff you dread getting out of bed?",
  "Knees aching by lunchtime?", "Hands too sore to open a jar?"
- **Real, documented customer reviews in their own words**, with permission, shown as quotes or text on screen with name + "Verified customer"
  and an on-screen **"Individual experiences vary"**. E.g. "I felt it in under 15 minutes." Karen R. Never voiced by an AI avatar posing as the customer.
- **Strong comfort and sensory language:** "soothing", "comforting warmth that sinks into achy muscles", "massage it right where it aches",
  "feel it working in minutes", "without the menthol burn", "absorbs fast, no greasy residue", "light natural scent"
- "Cannabis-free. No CBD, no THC. Made in Chicago."
- "Rated 4.8 by 6,000+ customers" (owner confirms real and documented)
- "Try it for 30 days or your money back" (note: return required); "$59 → $44"; free US shipping
- Lifestyle outcomes: "for the days you want to keep up in the garden / on the course / with the grandkids"

**Never say or show (hard limits, regardless of risk appetite):**
- **Cure claims:** "cures/fixes/eliminates pain", "pain gone for good", "fixes arthritis", "heals"
- **Disease treatment claims:** treating arthritis, neuropathy, fibromyalgia, sciatica or injuries
- **Medication advice:** "replace/throw away your painkillers", "safe with any medication", opioid/NSAID comparisons
- **False or unsupported proof:** "no side effects", "FDA-approved ingredients" (GRAS ≠ FDA approval), "clinically proven", "doctor recommended",
  research citations as proof, "94% reported relief"-style statistics, "miracle"
- Reviews claiming cures or quitting medication; any invented or AI-voiced testimonial. **AI avatars are presenters, never customers.**
- AI scenes implying false facts (sold-out stamps, etc.); AI-rendered text (all text added in post)
- **No on-screen "Dramatization" / "AI-generated" watermark** on any video (owner's decision 2026-12-11). Whether to tick a platform's AI-disclosure setting at upload is the owner's call.
- Grey zone, use sparingly and expect some rejections: the bare phrase "pain relief" as a product claim

Also: ad platforms review the **landing page** too. Several site claims (homepage, science page, FAQ) conflict with the list above;
consider aligning the site, or the ads may be rejected even when the ad itself is clean.

## 8. How it's built (assembly)

Each ad is a **recipe** (JSON) listing sections; the **voice is the backbone** and visuals cut to product shots every 2–3s while it plays.

1. **Generate raw clips** in ElevenLabs (talking parts, product shots, narration).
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
| 4 Clips | Claude | ElevenLabs video clips + narration |
| 5 Samples | Claude → strategist approves | 2–3 finished ads |
| 6 Render | Claude | Full batch + checks + contact sheets |
| 7 Deliver | Claude | Upload to cloud storage, manifest |
| 8 Launch | Owner | Upload to AppLovin |
| 9 Learn | Strategist → Claude | AppLovin report → breakdown by part → `LEARNINGS.md` → next brief |

## 10. Pilot (first session)

1. **First, check the ElevenLabs connector**: which image/video/lip-sync models it exposes, whether it accepts start images (product photos, avatar portraits), how clips are returned and downloaded, credits per clip, and the plan's video limits. If it's limited, fall back to Higgsfield and tell the owner.
2. Build the toolkit and style; render 1 ad end to end with test clips.
3. Create avatar portraits in Seedream; owner picks 5.
4. Make ~10 product scenes from the owner's photos.
5. Compare the same hook: Seedance 2.5 vs cheap lip-sync (+ElevenLabs voice). Log credits.
6. Render **5 avatar ads + 1 each of the ★ non-avatar formats**.
7. Owner runs them on AppLovin (CTR, installs per thousand impressions) before scaling.

## 11. Network approvals likely needed

`huggingface.co` (Whisper model), ElevenLabs' clip download host (connector uses OAuth, so no API key needed),
and the chosen storage host. Each is a one-time approval card. Never paste keys into chat.

## 12. Setup checklist (owner)

- [ ] **ElevenLabs** custom connector `https://api.elevenlabs.io/v1/mcp` at https://claude.ai/customize/connectors (sign in with the ElevenLabs account)
- [ ] Only if ElevenLabs falls short: Higgsfield paid plan + connector `https://mcp.higgsfield.ai/mcp`
- [x] Google Drive connector
- [x] **Private GitHub repo** `gct-dev89/video-ad-pipeline` created, Claude GitHub App installed, HANDOFF.md and BRIEF_TEMPLATE.md committed
- [x] **Product details** (section 13)
- [x] **Product photos** found in Drive (`UGC/Heather/Photos`, `UGC/AI Generated`); logo still to confirm
- [ ] Optional but valuable: **real customer reviews** / survey answers
- [ ] **Storage**: S3/R2 or Google Drive (can wait until after the pilot)
- [ ] Optional: **Foreplay** (or similar) connector for competitor research
- [ ] Start a **new session** with the repo attached: "Read HANDOFF.md and build the pilot."

## 13. Product details

- Brand: **Botanical Synthesis** (owner's brand), https://botanicalsynthesis.com/
- Product: **Formula No. 1**, fast-absorbing botanical massage oil (bottle)
- Key story: proprietary "D-alpha Isoprenoids CH10™ Complex" of plant terpenes; no menthol burn; light natural scent; no greasy residue;
  cannabis-free (no CBD/THC); formulated and made in Chicago
- Sensory: warmth felt in ~15 minutes (describe as a sensation, not a treatment effect)
- Use: massage into sore muscles / stiff joints (back, knees, shoulders, hands, legs); multiple times a day as desired
- Price: **$59 list, currently discounted to $44**; 2- and 3-bottle bundles; subscription option; free US shipping; ships in 1–2 business days
- Guarantee: **30-day money-back** (product must be returned; return shipping paid by customer)
- Social proof: 4.8 rating, 6,000+ customers (owner confirms real and documented)
- Audience: adults 55+ with everyday stiffness and achy muscles (gardening, golf, walking, grandkids); secondary: adult children buying for parents; active adults post-workout
- Photos: owner will supply original high-res product photos
- Claims: **pain-forward but honest** approach (section 7)

## 14. Open questions

- ElevenLabs connector capabilities (see section 10, step 1): models, start images, downloads, limits.
- Real credits per clip, then check whether the current ElevenLabs plan covers ~50 ads/week or needs upgrading.
- Option B (Seedance 2.5 hooks) vs Option C (cheap lip-sync) after the quality comparison.
- Storage choice; approval via chat or repo.
- AppLovin campaign type for a web-checkout physical product (confirm with account rep).
