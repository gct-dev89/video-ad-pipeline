# Instructions for Claude sessions in this repo

1. **Read `HANDOFF.md` first.** It holds every decision made so far: product (Formula No. 1 botanical oil), tools (Higgsfield, ElevenLabs, FFmpeg),
   ad structure, weekly flow, pilot plan and setup checklist.
2. **Compliance (HANDOFF.md section 7) is mandatory** for every script, caption, overlay and asset choice:
   pain-forward but honest. **No cure claims, no disease-treatment claims, no medication advice, no false or unsupported stats,
   no AI avatar posing as a customer.** Real reviews only, with "Individual experiences vary".
3. Weekly batches start from a brief based on `BRIEF_TEMPLATE.md`.
4. Never ask the owner to paste API keys into chat. Use the secure credential form.

## Current status (update this section as work progresses)

- Done: plan, compliance rules, brief template, this repo, Claude GitHub App, network environment `video-ad-pipeline`
  (allows botanicalsynthesis.com, huggingface.co).
- Done: **Google Drive connector connected** (2026-12-11).
- Done: Drive `UGC` folder catalogued (photos, UGC videos, AI images, ~4 GB). **Owner decided NOT to use the real UGC videos: all video is AI-generated.**
  Product photos can be used as AI start images (connector downloads only files ≤10 MB).
- Done: **ElevenLabs MCP connected** (Creator plan). Host `elevenlabsusercontent.com` added to the environment (clip downloads need the full signed `master_url`).
- Done: **first test ad** `still50_skeptic_hook01_video_pack1_v1` from Drive brief `2026-W51-the-skeptic` (54.8s, 9:16). ElevenLabs flow `T7Squs3q1EtJRr9KGBzq`.
  Assembly: `pipeline/assemble.py` (FFmpeg + Pillow captions/badges), recipe in `pipeline/`. Spent ~19k credits.
- **Real costs (measured):** Kling 2.5 Turbo 5s 9:16 = 1,060-2,121 credits/clip; Nano Banana 2 image = 203-406; TTS eleven_v4 = 16-111/line.
  Seedance 2.5 ~14k/clip (too expensive). At these prices, volume needs a reusable clip library + mix-and-match hooks.
- Pending review: Migle (creative) and Ben (claim "lasted all day"; brief's "The pain is gone" was deliberately left out). No music yet. Only the 65-70 couple made.
- Next: hook02-04 for W51 reusing body clips V02-V11, then the **pilot** (HANDOFF.md section 10). Never create avatars resembling real people or the UGC creators.
