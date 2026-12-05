# META BUSINESS SUITE — 2Real

**Recorded:** 3 Dec 2026 (supplied by H)

| Field | Value |
|---|---|
| Business Manager | `1421987967669671` |
| Asset ID | `1489695024221173` |
| Suite URL | `https://business.facebook.com/latest/home?business_id=1421987967669671&asset_id=1489695024221173` |

## Connected assets (per H)

- **Facebook** — page publishing
- **Instagram** — business account, cross-post
- **WhatsApp Business** — 0204252252, customer line

One login covers all three. Publishing route: Business Suite → Create reel/post → upload
vertical MP4 → caption → Facebook + Instagram simultaneously.

## Pipeline contract

1. Render → `content-output/batch-YYYY-MM-DD/<slot>-<brand>-<slug>.mp4`
2. Caption → same name `.caption.txt` (two versions: long for FB/IG, short for TikTok)
3. Upload via Business Suite, cross-post FB + IG in one action
4. Mark `posted` and log to `daily-sales-log.md` + Content batch folder

## Standing rules

- **Reels:** do NOT publish until H says "post it" / coordinated. Draft, caption and stage only.
- **WhatsApp Business:** sending and replying is pre-approved. Go ahead.
- **Jiji:** listing creation, edits and answering buyer messages are pre-approved. Go ahead.
- 1080×1920 required (H upgraded the draft pipeline 3 Dec 26 — 480×854 was the old default).
- Never quote a product price that is not in the live Jiji inventory.
- CTA is always **0204252252**, spoken never, pill only.

## Login

Business Suite needs a **personal Facebook profile login** that holds admin on business
`1421987967669671`. Instagram credentials and "managed account" logins are not the route in.

Automation browser: `C:\Users\User\AppData\Local\hermes\chrome-automation`, CDP port 9222.

## Bitwarden CLI — BLOCKED, do not loop on unlock

- `bw` 2026.5.0, cloud server, account `oghbfree@gmail.com`
- Login **succeeded** 4 Dec 2026 12:08 (sync ran, status `locked`)
- `bw unlock` then failed **twice, identical**: `bitwarden_crypto::keys::master_key: error=The
  decryption operation failed`
- Identical repeated failure = not a transient error. Do NOT retry unlock unchanged.
- Next step when H wants it: `bw logout` → fresh `bw login` window (he types), confirm the
  **correct account email** before password. A decryption failure on a synced vault is a
  wrong-credentials or wrong-account signal, not a network issue.
- **Bitwarden is not required to publish.** H's normal Chrome already holds logged-in
  Meta Business Suite. Never block a publishing task on this.



## PERMANENT AUTOMATION BROWSER — installed 4 Dec 2026

**Yes, permanent.** One Chrome instance, fixed profile, fixed port, starts at every logon.

| Piece | Path / value |
|---|---|
| Launcher | `profiles/sat-nav/scripts/start_automation_browser.cmd` |
| Autostart | `%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup\2Real Automation Browser.lnk` (minimised) |
| Profile | `C:\Users\User\AppData\Local\hermes\chrome-automation` |
| CDP | `http://127.0.0.1:9222` |

The launcher is **idempotent**: if 9222 is already listening it exits without opening a second
browser. Health check: `curl -s http://127.0.0.1:9222/json/version`.

### Rules

- **Never kill chrome.exe.** That browser is infrastructure, not a tab. Killing it loses the
  in-page state the agent is working on.
- **Never launch a second Chrome on this profile.** Two instances on one user-data-dir = the
  second grabs the lock and CDP dies.
- Logins are entered **once, by hand, in this window** — Facebook and Jiji. They persist because
  CDP was enabled on this profile from creation.
- Chrome 136+ blocks remote debugging on the DEFAULT profile, and App-Bound Encryption stops a
  copied profile carrying cookies. This dedicated profile is the only workable route — see the
  CHROME AUTOMATION section above.

## CHROME AUTOMATION — HARD LIMIT (verified 4 Dec 2026)

Two blockers, both confirmed by test, not theory:

1. **Chrome 136+ refuses remote-debugging-port on the default profile.** Launching his daily
   Chrome with the flag yields a live process with NO open port. Dead end.
2. **Copying the profile to a debug-enabled path does not carry sessions.** Copied the default
   User Data folder to hermes/chrome-mirror (455 MB, cookie DB byte-identical), launched with the
   flag: CDP came up, but Network.getAllCookies returned 0 usable and facebook.com rendered its
   LOGIN page. Cause: App-Bound Encryption ties cookies to the original profile path, so they do
   not decrypt from a copy.

**Therefore the ONLY working route:** log in once, by hand, inside the automation browser
(hermes/chrome-automation, port 9222). Sessions persist there because CDP is enabled on that
profile at creation. Never promise H that his existing Chrome sessions can be inherited.
