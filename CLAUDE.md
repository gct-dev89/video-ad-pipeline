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
- **Next step: connect ElevenLabs** (custom connector `https://api.elevenlabs.io/v1/mcp`), then verify its image/video/lip-sync models,
  start-image support, clip download, credit costs and plan limits (HANDOFF.md section 10 step 1). Higgsfield is the fallback.
- Then: the **pilot** (HANDOFF.md section 10). Never create avatars resembling real people or the UGC creators.
