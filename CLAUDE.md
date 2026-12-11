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
- **Next step: import assets from the owner's Google Drive folder** (product photos, UGC creator videos, logo):
  1. Ask the owner for the folder name if not given.
  2. List and review its contents; check whether the connector can download large videos into this workspace.
     Fallback: owner sets the folder to "anyone with the link can view" and shares the link; request network approval for Google's download hosts.
  3. Organise into `brand/photos/`, `brand/logo/`, `assets/ugc/` (large videos go to cloud storage, **not git**; keep a manifest
     `assets/MANIFEST.md` listing each file, what it shows, quality notes, and for UGC: creator, whether usage rights for paid ads and editing are confirmed).
  4. Remind the owner to confirm UGC creator usage rights (paid ads, editing, duration) before any UGC is used. Never AI-alter a real creator's face or words.
- Then: Higgsfield paid plan + connector (`https://mcp.higgsfield.ai/mcp`), then the **pilot** (HANDOFF.md section 10).
