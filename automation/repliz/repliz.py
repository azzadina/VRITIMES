#!/usr/bin/env python3
"""VRITIMES → Repliz upload automation.

Uploads the rendered batch (output/{CC}/...) and reel packages (reels/{CC}/{slug}/) to Repliz Storage and
creates scheduled posts through the Repliz Public API (https://docs.repliz.com).

Auth: HTTP Basic with REPLIZ_ACCESS_KEY / REPLIZ_SECRET_KEY env vars. In the cloud session the key is a
network secret that the proxy injects, so no env vars are needed there.

SAFETY: every command that creates or deletes schedules is a DRY RUN unless you pass --yes.
Past dates are refused (Repliz would publish them within a minute) unless --allow-past.

Commands
  accounts                         list connected Repliz accounts
  verify                           check accounts.json ids against Repliz (names + connected)
  plan  --country ID [--start YYYY-MM-DD] [--platforms instagram,facebook,linkedin] [--only <post_id|slug>]
  push  --country ID [...same as plan] [--yes]       upload media + create schedules
  reel  --dir reels/ID/<slug> --at 2026-12-21T19:30+07:00 [--platforms ...] [--yes]
  (plan/push/reel) --media-dir DIR --media-base URL   host media on a public static site instead of Repliz Storage
  status [--country ID] [--status pending|process|success|error]
  delete <scheduleId> [--yes]
"""
import argparse, base64, datetime as dt, glob, hashlib, io, json, mimetypes, os, re, ssl, subprocess, sys, urllib.error, urllib.request
from zoneinfo import ZoneInfo

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
API = 'https://api.repliz.com'
ACCOUNTS = os.path.join(HERE, 'accounts.json')
UPLOADS = os.path.join(HERE, 'uploads.json')     # sha256 -> public storage URL (cache)
STATE = os.path.join(HERE, 'state.json')         # "<post_id>|<platform>" -> schedule record
TZ = {'ID': 'Asia/Jakarta', 'MY': 'Asia/Kuala_Lumpur', 'PH': 'Asia/Manila', 'SG': 'Asia/Singapore',
      'AU': 'Australia/Sydney', 'TH': 'Asia/Bangkok', 'VN': 'Asia/Ho_Chi_Minh'}
PLATFORMS = ['instagram', 'facebook', 'linkedin']

# ---------------------------------------------------------------- http
def _ctx():
    ca = os.environ.get('SSL_CERT_FILE') or os.environ.get('REQUESTS_CA_BUNDLE')
    c = ssl.create_default_context()
    for extra in [ca, '/root/.ccr/ca-bundle.crt']:
        if extra and os.path.exists(extra):
            try: c.load_verify_locations(extra)
            except Exception: pass
    return c

def _auth():
    a, s = os.environ.get('REPLIZ_ACCESS_KEY'), os.environ.get('REPLIZ_SECRET_KEY')
    return {'Authorization': 'Basic ' + base64.b64encode(f'{a}:{s}'.encode()).decode()} if a and s else {}

def call(method, path, body=None, query=None):
    url = API + path + ('?' + query if query else '')
    data = json.dumps(body).encode() if body is not None else None
    h = {'Accept': 'application/json', **_auth()}
    if data is not None: h['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, context=_ctx(), timeout=60) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as e:
        raise SystemExit(f'Repliz {method} {path} -> HTTP {e.code}: {e.read().decode(errors="replace")[:400]}')

def put_raw(url, data, mimetype):
    req = urllib.request.Request(url, data=data, method='PUT', headers={'Content-Type': mimetype})  # no auth header on presigned URL
    with urllib.request.urlopen(req, context=_ctx(), timeout=600) as r:
        return r.status

# ---------------------------------------------------------------- storage
def jload(p, d):
    try: return json.load(open(p))
    except Exception: return d

def jsave(p, d):
    json.dump(d, open(p, 'w'), indent=2, ensure_ascii=False); open(p, 'a').write('\n')

def as_upload_bytes(path):
    """Instagram only accepts JPEG stills: convert PNG -> JPEG (quality 92). Other files unchanged."""
    if path.lower().endswith('.png'):
        from PIL import Image
        im = Image.open(path).convert('RGB'); b = io.BytesIO(); im.save(b, 'JPEG', quality=92, optimize=True)
        return b.getvalue(), os.path.basename(path)[:-4] + '.jpg', 'image/jpeg'
    data = open(path, 'rb').read()
    return data, os.path.basename(path), mimetypes.guess_type(path)[0] or 'application/octet-stream'

MEDIA = {'dir': os.environ.get('REPLIZ_MEDIA_DIR'), 'base': os.environ.get('REPLIZ_MEDIA_BASE')}  # static-host mode

def upload(path, dry):
    """Return a public URL for a local file.
    storage mode (default): Repliz Storage (init -> PUT presigned -> complete). Needs storage room on the Repliz plan.
    static-host mode (--media-dir + --media-base, e.g. a GitHub Pages repo): copy the (JPEG-converted) file into
    media-dir/<relative path> and return media-base/<relative path>. Push media-dir BEFORE the schedule time."""
    data, name, mime = as_upload_bytes(path)
    key = hashlib.sha256(data).hexdigest()
    if MEDIA['dir'] and MEDIA['base']:
        rel = os.path.join(os.path.dirname(os.path.relpath(path, ROOT)), name).replace(os.sep, '/')
        if not dry:
            dst = os.path.join(MEDIA['dir'], rel); os.makedirs(os.path.dirname(dst), exist_ok=True); open(dst, 'wb').write(data)
        return MEDIA['base'].rstrip('/') + '/' + rel
    cache = jload(UPLOADS, {})
    if key in cache: return cache[key]
    if dry: return f'<upload:{os.path.relpath(path, ROOT)}>'
    init = call('POST', '/public/storage/file/init', {'filename': name, 'size': len(data), 'mimetype': mime})
    put_raw(init['upload'], data, mime)
    call('POST', f"/public/storage/file/{init['id']}/complete")
    cache[key] = init['url']; jsave(UPLOADS, cache)
    return init['url']

# ---------------------------------------------------------------- jobs
def local_time(pj, platform, date):
    t = pj['times']['linkedin' if platform == 'linkedin' else 'instagram_facebook']
    hh, mm = map(int, re.search(r'(\d{1,2})[:.](\d{2})', t).groups())
    return dt.datetime.combine(date, dt.time(hh, mm), ZoneInfo(TZ[pj['country']]))

def caption(folder, platform):
    return open(os.path.join(folder, f'caption_{platform}.txt'), encoding='utf-8').read().strip()

SLOT_DAYS = {'W1Mon': 0, 'W1Wed': 2, 'W1Fri': 4, 'W2Mon': 7, 'W2Wed': 9, 'W2Fri': 11, 'W3Mon': 14, 'W3Wed': 16, 'W3Fri': 18, 'W4Mon': 21, 'W4Wed': 23, 'W4Fri': 25}
TIMEBOUND = re.compile(r'black friday|12\.12|harbolnas|christmas|natal|pasko|shutdown|slowdown|before december|12\.12 พรุ่งนี้|ปีใหม่|วันหยุดปลายปี|giáng sinh|cyber monday|year-end|akhir tahun|ber months|holiday', re.I)

def fix_utm(text, cc, when):
    return re.sub(r'utm_campaign=sns_' + cc.lower() + r'_\d{6}', f"utm_campaign=sns_{cc.lower()}_{when.strftime('%Y%m')}", text)

def batch_jobs(cc, platforms, start=None, only=None, swaps=None):
    accts = jload(ACCOUNTS, {})[cc]
    folders = sorted(glob.glob(os.path.join(os.environ.get('REPLIZ_OUTPUT') or os.path.join(ROOT, 'output'), cc, f'{cc}_*')))
    base = None; jobs = []
    for f in folders:
        pj = json.load(open(os.path.join(f, 'post.json')))
        if only and only not in (pj['post_id'], pj['slug']): continue
        d = dt.date.fromisoformat(pj['date'])
        if start and swaps and pj['slot'] in swaps:   # move a post to another slot of the re-based month
            d = dt.date.fromisoformat(json.load(open(os.path.join(folders[0], 'post.json')))['date']) + dt.timedelta(days=SLOT_DAYS[swaps[pj['slot']]])
        if start:
            base = base or dt.date.fromisoformat(json.load(open(os.path.join(folders[0], 'post.json')))['date'])
            d = start + (d - base)            # keep the Mon/Wed/Fri rhythm, re-based on --start
        for pf in platforms:
            if not accts.get(pf): continue
            fmt = pj['format']; m = {}
            if fmt == 'carousel':
                slides = sorted(glob.glob(os.path.join(f, 'slides', '*.png')))
                if pf == 'linkedin':
                    m = dict(type='document', title=pj['title'], files=[(os.path.join(f, 'linkedin_carousel.pdf'), 'document')])
                else:
                    m = dict(type='album', files=[(s, 'image') for s in slides[:10 if pf == 'facebook' else 20]])
            elif fmt == 'single':
                m = dict(type='image', files=[(os.path.join(f, 'image.png'), 'image')])
            elif fmt == 'reel':
                m = dict(type='video' if pf == 'linkedin' else 'reel', files=[(os.path.join(f, 'reel_draft.mp4'), 'video')],
                         thumb=os.path.join(f, 'cover.png'))
            at = local_time(pj, pf, d); cap = fix_utm(caption(f, pf), cc, at)
            slide_text = json.dumps(pj.get('slides') or [], ensure_ascii=False)
            hits = sorted(set(x.lower() for x in TIMEBOUND.findall(cap + ' ' + slide_text)))
            jobs.append(dict(key=f"{pj['post_id']}|{pf}", platform=pf, accountId=accts[pf], at=at, description=cap, folder=f,
                             pillar=pj['pillar'], title_txt=pj['title'], slot=pj['slot'], timebound=hits, **m))
    return jobs

def reel_jobs(rdir, platforms, at, cc):
    accts = jload(ACCOUNTS, {})[cc]
    video = os.path.join(rdir, 'preview', 'final_with_vo.mp4')
    if not os.path.exists(video): raise SystemExit(f'missing {video} — render the reel first (reels/README.md)')
    thumb = os.path.join(rdir, 'preview', 'cover.jpg')
    if not os.path.exists(thumb):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.5', '-i', video, '-frames:v', '1', '-q:v', '2', thumb], check=True)
    cap = open(os.path.join(rdir, 'caption.txt'), encoding='utf-8').read().strip()
    slug = os.path.basename(os.path.normpath(rdir)); jobs = []
    for pf in platforms:
        if not accts.get(pf): continue
        jobs.append(dict(key=f'reel:{cc}:{slug}|{pf}', platform=pf, accountId=accts[pf], at=at, description=cap, folder=rdir,
                         type='video' if pf == 'linkedin' else 'reel', files=[(video, 'video')], thumb=thumb,
                         title=(json.load(open(os.path.join(rdir, 'public', 'reel.json'))).get('title', '') if pf == 'linkedin' else '')))
    return jobs

def body_for(job, dry):
    medias = []
    for path, kind in job['files']:
        md = {'type': kind, 'url': upload(path, dry), 'alt': ''}
        if kind == 'video' and job.get('thumb'):
            md['thumbnail'] = upload(job['thumb'], dry); md['customThumbnail'] = True
        medias.append(md)
    return {'title': job.get('title', '') or '', 'description': job['description'], 'topic': '', 'type': job['type'],
            'medias': medias, 'meta': {}, 'additionalInfo': {}, 'replies': [], 'accountId': job['accountId'],
            'scheduleAt': job['at'].isoformat()}

def run(jobs, yes, allow_past, force):
    state = jload(STATE, {}); now = dt.datetime.now(dt.timezone.utc)
    print(f"{'when (local)':22} {'platform':10} {'type':9} {'media':>5}  key")
    for j in jobs:
        flag = ''
        if j['key'] in state and not force: flag = '  = already scheduled (' + state[j['key']]['scheduleId'] + ')'
        elif j['at'] < now and not allow_past: flag = '  ✗ in the past — skipped (use --start or --allow-past)'
        print(f"{j['at'].strftime('%Y-%m-%d %a %H:%M %Z'):22} {j['platform']:10} {j['type']:9} {len(j['files']):>5}  {j['key']}{flag}")
        if flag: continue
        if not yes: continue
        body = body_for(j, dry=False)
        res = call('POST', '/public/schedule', body)
        state[j['key']] = {'scheduleId': res['scheduleId'], 'accountId': j['accountId'], 'scheduleAt': body['scheduleAt'],
                           'type': j['type'], 'createdAt': now.isoformat()}
        jsave(STATE, state); print('    → scheduled', res['scheduleId'])
    if not yes: print('\nDRY RUN — nothing uploaded or scheduled. Re-run with --yes to upload media and create these schedules.')

# ---------------------------------------------------------------- commands
def cmd_month(a):
    """Re-base the 4-week batch of every country onto --start, write a review CSV, and dry-run (or --yes) it."""
    start = None if a.start == 'asis' else dt.date.fromisoformat(a.start); swaps = dict(x.split(':') for x in a.swap) if a.swap else {}
    for k, v in list(swaps.items()): swaps[v] = k                     # swaps are symmetric
    rows = []; jobs_all = []
    for spec in (a.reel or []):                                     # extra reel packages: reels/ID/<slug>@2026-12-22T19:30
        rdir, when = spec.split('@'); cc = os.path.basename(os.path.dirname(os.path.normpath(rdir)))
        at = dt.datetime.fromisoformat(when); at = at if at.tzinfo else at.replace(tzinfo=ZoneInfo(TZ[cc]))
        for j in reel_jobs(os.path.join(ROOT, rdir), PLATFORMS, at, cc):
            j.update(pillar='REEL', title_txt=os.path.basename(rdir), slot='extra', timebound=[]); jobs_all.append(j)
            rows.append([cc, j['at'].strftime('%Y-%m-%d'), j['at'].strftime('%a'), j['at'].strftime('%H:%M %Z'), j['platform'], j['type'],
                         'REEL', 'extra (dashboard reel)', os.path.basename(rdir), 1, '', j['key']])
    for cc in a.countries.split(','):
        js = batch_jobs(cc, PLATFORMS, start, None, swaps); jobs_all += js
        for j in js:
            rows.append([cc, j['at'].strftime('%Y-%m-%d'), j['at'].strftime('%a'), j['at'].strftime('%H:%M %Z'), j['platform'], j['type'],
                         j['pillar'], j['slot'], j['title_txt'], len(j['files']), '; '.join(j['timebound']), j['key']])
    import csv
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, 'w', newline='', encoding='utf-8-sig') as fh:
        w = csv.writer(fh); w.writerow(['country', 'date', 'day', 'time_local', 'platform', 'repliz_type', 'pillar', 'orig_slot', 'title', 'media_files', 'time_bound_words (revise before posting)', 'key']); w.writerows(sorted(rows, key=lambda r: (r[1], r[0], r[4])))
    print('plan written:', a.out, len(rows), 'schedules')
    flagged = sorted(set((r[0], r[7], r[8]) for r in rows if r[10]))
    print('posts with time-bound copy:', len(flagged))
    for f in flagged: print('  ', *f)
    if a.stage:                                                    # static-host mode: copy media only, no Repliz calls
        if not (MEDIA['dir'] and MEDIA['base']): raise SystemExit('--stage needs --media-dir and --media-base')
        n = 0
        for j in jobs_all:
            for path, kind in j['files']: upload(path, dry=False); n += 1
            if j.get('thumb'): upload(j['thumb'], dry=False); n += 1
        print('staged', n, 'media files into', MEDIA['dir'])
    if a.yes: run(jobs_all, True, False, False)

def cmd_accounts(a):
    d = call('GET', '/public/account', query='page=1&limit=100')
    for x in d['docs']: print(f"{x['type']:12} {'ok ' if x.get('isConnected') else 'OFF'} {x['_id']}  {x.get('name')} @{x.get('username')}")

def cmd_verify(a):
    live = {x['_id']: x for x in call('GET', '/public/account', query='page=1&limit=100')['docs']}
    for cc, m in jload(ACCOUNTS, {}).items():
        if cc.startswith('_'): continue
        for pf, i in m.items():
            if not i: print(f'{cc} {pf:10} — (none)'); continue
            x = live.get(i); ok = x and x['type'] == pf and x.get('isConnected')
            print(f"{cc} {pf:10} {'OK ' if ok else 'BAD'} {i} {x.get('name') if x else 'NOT FOUND'}")

def cmd_plan(a, yes=False):
    pfs = a.platforms.split(',')
    start = dt.date.fromisoformat(a.start) if a.start else None
    run(batch_jobs(a.country, pfs, start, a.only), yes, a.allow_past, a.force)

def cmd_reel(a):
    cc = a.country or os.path.basename(os.path.dirname(os.path.normpath(a.dir)))
    at = dt.datetime.fromisoformat(a.at)
    if at.tzinfo is None: at = at.replace(tzinfo=ZoneInfo(TZ[cc]))
    run(reel_jobs(a.dir, a.platforms.split(','), at, cc), a.yes, a.allow_past, a.force)

def cmd_status(a):
    accts = jload(ACCOUNTS, {}); q = 'page=1&limit=100'
    if a.country: q += ''.join(f'&accountIds[]={i}' for i in accts[a.country].values() if i)
    if a.status: q += f'&status={a.status}'
    d = call('GET', '/public/schedule', query=q)
    for s in d['docs']:
        print(f"{s['scheduleAt'][:16]} {s['status']:8} {s['type']:9} {s.get('account', {}).get('type', ''):10} {s['_id']} {s.get('postUrl') or s.get('errorMessage') or ''}")
    print(d.get('totalDocs'), 'schedule(s)')

def cmd_delete(a):
    if not a.yes: print('DRY RUN — would delete', a.scheduleId, '(add --yes)'); return
    call('DELETE', f'/public/schedule/{a.scheduleId}')
    st = jload(STATE, {}); jsave(STATE, {k: v for k, v in st.items() if v['scheduleId'] != a.scheduleId}); print('deleted', a.scheduleId)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); sp = p.add_subparsers(dest='cmd', required=True)
    sp.add_parser('accounts'); sp.add_parser('verify')
    for name in ('plan', 'push'):
        q = sp.add_parser(name); q.add_argument('--country', required=True, choices=list(TZ)); q.add_argument('--start')
        q.add_argument('--platforms', default=','.join(PLATFORMS)); q.add_argument('--only'); q.add_argument('--allow-past', action='store_true')
        q.add_argument('--force', action='store_true'); q.add_argument('--yes', action='store_true')
        q.add_argument('--media-dir'); q.add_argument('--media-base')
    r = sp.add_parser('reel'); r.add_argument('--dir', required=True); r.add_argument('--at', required=True); r.add_argument('--country')
    r.add_argument('--platforms', default=','.join(PLATFORMS)); r.add_argument('--allow-past', action='store_true'); r.add_argument('--force', action='store_true'); r.add_argument('--yes', action='store_true')
    r.add_argument('--media-dir'); r.add_argument('--media-base')
    mo = sp.add_parser('month'); mo.add_argument('--start', required=True, help="Monday to re-base on, or 'asis' to keep post.json dates (set REPLIZ_OUTPUT for a batch folder)"); mo.add_argument('--countries', default=','.join(TZ))
    mo.add_argument('--swap', nargs='*', help='slot pairs to exchange, e.g. W2Fri:W3Wed'); mo.add_argument('--out', default=os.path.join(HERE, 'plans', 'plan.csv'))
    mo.add_argument('--yes', action='store_true'); mo.add_argument('--media-dir'); mo.add_argument('--media-base')
    mo.add_argument('--reel', nargs='*', help='extra reel packages, e.g. reels/ID/<slug>@2026-12-22T19:30'); mo.add_argument('--stage', action='store_true')
    s = sp.add_parser('status'); s.add_argument('--country', choices=list(TZ)); s.add_argument('--status')
    d = sp.add_parser('delete'); d.add_argument('scheduleId'); d.add_argument('--yes', action='store_true')
    a = p.parse_args()
    if getattr(a, 'media_dir', None): MEDIA['dir'] = a.media_dir
    if getattr(a, 'media_base', None): MEDIA['base'] = a.media_base
    {'accounts': cmd_accounts, 'verify': cmd_verify, 'plan': lambda a: cmd_plan(a, False), 'push': lambda a: cmd_plan(a, a.yes),
     'reel': cmd_reel, 'month': cmd_month, 'status': cmd_status, 'delete': cmd_delete}[a.cmd](a)

if __name__ == '__main__':
    main()
