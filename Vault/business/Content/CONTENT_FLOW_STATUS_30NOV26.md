# CONTENT FLOW STATUS — 30/11/26

## Verdict

| Lane | State |
|------|-------|
| **Sunday engine (stills + captions)** | ✅ WORKING — last bundle 29/11/26 |
| **Weekly day-by-day batch (week-*)** | ❌ STALLED — last folder `week-2026-10-26` |
| **Taiwah video reels** | ⚠️ NO NEW REELS — last video files 27–28/11 were earlier jobs |

## What is actually running

`sunday-content-engine` — **id `97102385b430`, Sundays 04:30, in the content-buddy profile store**
(`profiles/content-buddy/cron/jobs.json`), `last_status: ok`.

Latest output `content-output/sunday-groups/2026-11-29/` — 704K, verified on disk:

```
SUNDAY-GROUPS-PASTE-READY.md
captions/  post1-expat-body · post2-trade-body · post3-local-body · post4-catalogue-body · post5-akoma-body
stills/    A1-akoma-parents-united · G1-uk-tool-stack · G2-tool-first-time · G3-gorilla-set · G4-catalogue
```

That is **social posts (5 stills + 5 captions)** — NOT video. Taiwah reels have not been produced
this week.

## Run the Sunday engine by hand

```bash
HERMES_HOME="C:\Users\User\AppData\Local\hermes\profiles\content-buddy" hermes cron run 97102385b430
```

Never edit the jobs.json by hand (the daemon reverts file edits). If it pre-flight blocks on
telegram credentials, the token is missing from that profile's `.env` — copy it from the default
store's `.env`, never echo it.

## The production steps (proven toolchain, all present on disk)

1. **Plan** — @content-buddy (Kofi) writes script + 6-shot shotlist + per-clip prompts
   (camera move, lighting, subject action). He cannot write files or render — take his text.
2. **Stills** — `scripts/content_engine.py` (unified engine, measured text, refuses to save on
   overlap/fit failure). Logos only from `content-assets/`; Taiwah face locked to MASTER_LOCK.
3. **Reels** — HyperFrames template `Content/reel-template-2real/2RealReel/`
   (`npx hyperframes check` must pass, then `render`). Clips from Wan 3.0 / Seedance via Taiwah.
4. **QC gates (mandatory, external to the generator):**
   `seed_check.py <seed.png> <expected-tool>` · `reel_clip_qc.py <clip> <slot>` ·
   `voice_match_gate.py <wav>` · SlopMonster `content_tool.py slopcheck`.
   Check frame 0 and the freeze-held last frame of every clip — the drill bug and the "$500 sign"
   both hid there.
5. **Publish pack** — `scripts/publish_pack.py <master.mp4> <captions.txt> <outdir>` burns captions
   once and exports tiktok / ig_reels / fb_reel / yt_short + caption files.
6. **Publish** — @taiwah posts videos only. Nothing goes live without **H's direct word**.
7. **Log** — `PUBLISH_LOG.md` (one row per reel per platform) + `taiwah-10day-queue-TIMING.md`.
   Reach is the decision metric; blank stays blank.

## Open items

- No `week-YYYY-MM-DD/` batch built since 26 Oct — the 7-day calendar assembly has lapsed;
  only the Sunday groups bundle is being produced.
- No Taiwah reel produced for the week of 30 Nov.
