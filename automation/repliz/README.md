# Repliz upload automation

`repliz.py` uploads the rendered posts (`output/{CC}/…`) and reel packages (`reels/{CC}/{slug}/`) and creates
scheduled posts in Repliz through its Public API (https://docs.repliz.com). Standard library + Pillow + ffmpeg only.

## Access
- Repliz dashboard → **Settings → Public API** → generate an **Access Key + Secret Key** (Schedule API needs the Premium plan or higher).
- Cloud session: the key is saved as a network secret for `api.repliz.com` (Basic auth: Access Key = username, Secret Key = password) — the proxy injects it, no env vars needed.
- Your own machine: `export REPLIZ_ACCESS_KEY=… REPLIZ_SECRET_KEY=…` (never commit them).

## Accounts
`accounts.json` maps each country to its Repliz account `_id` for Instagram, Facebook and LinkedIn
(SG, AU and VN have no Instagram account in Repliz). Check with `python3 automation/repliz/repliz.py verify`.

## How posts are mapped
| Batch format | Instagram | Facebook | LinkedIn |
|---|---|---|---|
| carousel | `album` (slides as JPEG) | `album` (max 10) | `document` (linkedin_carousel.pdf + title) |
| single | `image` | `image` | `image` |
| reel | `reel` (+ cover as thumbnail) | `reel` | `video` |
Captions come from `caption_instagram.txt` / `caption_facebook.txt` / `caption_linkedin.txt`; times from `post.json`
(LinkedIn time for LinkedIn, IG/FB time for the others) in the country's time zone.
Reel packages use `preview/final_with_vo.mp4` + `caption.txt`, cover = frame at 1.5 s.

## Media hosting
Repliz downloads every file from a public URL at publish time.
1. **Repliz Storage** (default) — needs storage room on the Repliz plan. *Currently 0 bytes → HTTP 402.*
2. **Static host** — `--media-dir DIR --media-base URL`: files are copied (PNG → JPEG) into DIR, URL = base + path.
   Push DIR to a public site (e.g. a GitHub Pages repo, like the existing `vritimes-auto-repost`) **before** the schedule time.

## Commands (all write actions are dry runs until `--yes`)
```bash
python3 automation/repliz/repliz.py verify
python3 automation/repliz/repliz.py plan --country ID --start 2026-12-21            # re-base the 4-week batch to a new Monday
python3 automation/repliz/repliz.py push --country ID --start 2026-12-21 --yes       # upload + schedule
python3 automation/repliz/repliz.py reel --dir reels/ID/pov-kamu-jurnalis-inbox-pagi --at 2026-12-22T19:30 --yes
python3 automation/repliz/repliz.py status --country ID
python3 automation/repliz/repliz.py delete <scheduleId> --yes
```
Safety: past times are refused (Repliz would publish them within a minute) unless `--allow-past`; every created
schedule is recorded in `state.json`, so re-running never creates duplicates (`--force` overrides).
**Before re-basing dates, check time-bound copy** (Black Friday, 12.12, Harbolnas, Christmas slowdown, PR calendar 2027).

## Batch folders (keep post.json dates)
```bash
REPLIZ_OUTPUT=$PWD/output/batch_2027-01-05 python3 automation/repliz/repliz.py month --start asis \
  --out automation/repliz/plans/2027-01-05_to_2027-01-29.csv \
  --media-dir /path/to/vritimes-media --media-base https://azzadina.github.io/vritimes-media --stage   # then push media, check URLs, re-run with --yes
```
