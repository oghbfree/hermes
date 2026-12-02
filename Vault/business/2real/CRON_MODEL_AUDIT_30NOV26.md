# CRON MODEL AUDIT & PROVIDER PIN — 30/11/26

## The bug

`profiles/sat-nav/config.yaml` had:

```yaml
model:
  default: claude-sonnet-4-5
  provider: anthropic     # <- no ANTHROPIC key exists in this profile
cron:
  provider: ''            # <- empty, so every cron inherited anthropic
```

The only credential in the profile `.env` is `OPENROUTER_API_KEY`. Every agent cron that
did not pin its own model therefore died at dispatch:

```
[blocked_config] provider credential missing: No Anthropic credentials found.
```

Created jobs looked healthy on the board and failed quietly on first fire. 26 jobs were
sitting in a failed state, 17 of them enabled.

## The fix

```bash
hermes config set cron.provider openrouter
hermes config set cron.wrap_response false
```

⚠️ `config.yaml` refuses direct agent edits ("Refusing to write to Hermes config file"), so
`hermes config set` is the only route. `cron.provider` is the global inheritance lever —
it fixes future jobs too, without touching `model.provider`, which would have changed the
profile's chat model.

## Model split

| Model | Price in/out per M | Jobs |
|-------|--------------------|------|
| `deepseek/deepseek-v4-flash-0731` | $0.046 / $0.270 | **82** — the hands: posting, checks, reminders, logs, sweeps |
| `deepseek/deepseek-v4-pro` | $0.888 / $1.507 | **6** — the brain: judgement work |

**The six on pro:** weekly-intelligence-briefing · Money 1:1 weekly dialogue ·
Monthly-Tax-Submission-Audit · monthly-evolution · CFO weekly dashboard · CEO weekly
forward brief.

Everything else — including all WhatsApp reminder crons, health check-ins, posters,
sweeps, health watchdog, backups — runs on flash.

**Estimated spend: ~$1.03/month total** (flash ≈ $0.66, pro ≈ $0.37), assuming ~20 agent
runs/day on flash and 24 pro runs/month.

## Result

- 88 jobs across both stores: **82 flash + 6 pro, zero unpinned**
- Both `jobs.json` files backed up: `.bak_pin_20261130_*` and `.bak_modelaudit_20261130_*`
- Proof of life: `system-health-watchdog` (formerly `delivery_failed`) re-run —
  **completed** on the pinned provider.

## Still to verify

17 enabled jobs are in a failed state and will self-heal on their next scheduled fire.
Watch: Kyei coverage check, Kwasi apiary, Odoom weeding, mum-health-morning,
health-check-morning, 2Real Daily Morning Brief, github-memory-backup,
job-applications-check, Mom Morning Exercise, security-policy-check, plus the three
`blocked_config` ones (Duet, gbrain-vault-sync, WA ping watcher, Stephanie check-in).

`delivery_failed` on fb-page-content-capture / FB Checkpoint Probe / CEO brief is a
different fault (Telegram delivery), not the provider — chase separately if it repeats.
