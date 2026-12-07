"""NDE D2 conform: timeline (EDL JSON) + segment renderer for the next-day edit on the D2 song.

  ~/SDE/venv/bin/python tools/nde_d2.py edl                       # write the EDL JSON + a readable timeline
  ~/SDE/venv/bin/python tools/nde_d2.py render --from 131.476 --to 164.565 --out test.mp4   # range (seconds, output time)
  ~/SDE/venv/bin/python tools/nde_d2.py render --out master.mp4   # full master (segments -> concat -> audio mix)

Separate from the live SDE engine job: reads ~/SDE/job (manifest, originals) READ-ONLY, writes only to ~/SDE/nde_job.
Times are OUTPUT times of the corrected edit audio (D2_NDE_edit_v1.wav, 309.246 s) unless named file times.
Cut list: engine/music_maps/d2_cutlist_v1.json (file -> output mapping, the five 32-beat team blocks).
Owner rules carried: event order; no empty chairs; no repeats next to each other; pastor only in the calm bridge;
split screens only in festive parts; no generated festive content over the prayer bridge; lyrics: stacked type wall,
team colour in its block, chorus cycles all five colours, intro/verse/worship gold+white, bridge calm soft fade.
Text is drawn with PIL (ffmpeg here has no fontconfig) and piped to ffmpeg as an RGBA layer.
"""
import argparse, json, math, os, subprocess, sys, threading
from pathlib import Path

ENGINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ENGINE))
from sde.render import video_filter, photo_card, render_gallery, title_timing  # noqa: E402

HOME = Path.home()
JOB = HOME / 'SDE/job'                      # read-only
NJ = HOME / 'SDE/nde_job'                   # NDE work folder
MUSE = HOME / 'SDE/nde_assets/muse'
AUDIO = HOME / 'SDE/private/nde/D2_NDE_orig_v1.wav'   # owner 7 Dec: original flow, no cuts (v1 edit: D2_NDE_edit_v1.wav)
LOCAL = HOME / 'SDE/private/nde/d2_local.json'
CUT = ENGINE / 'music_maps/d2_cutlist_v2_original.json'  # v1 (five equal 8-bar blocks): d2_cutlist_v1.json
LYR = ENGINE / 'music_maps/d2_iba_ibang_landas_DRAFT.json'
FONT = HOME / 'Desktop/Tools/w252f-vc/_prelude_local/k3d/fonts/Poppins-ExtraBold.ttf'
FPS, W, H = 30, 1920, 1080

# ---------------------------------------------------------------- colours
GOLD, WHITE, SOFT = (231, 183, 90), (250, 246, 238), (255, 240, 214)
TEAM = {'T01': ((200, 49, 43), 'W252F', 'Sisiwit'), 'T02': ((47, 95, 179), 'Group Hope', 'Kuratsa Pantomina'),
        'T03': ((242, 194, 48), 'Group Faith', 'Itik-Itik'), 'T04': ((232, 118, 44), 'Group Love', 'Dayang Dayang'),
        'T05': ((46, 139, 87), 'N420F', 'Singkil')}
FIVE = [TEAM[t][0] for t in ('T01', 'T02', 'T03', 'T04', 'T05')]
WEAVE = {'T01': 'G04_pattern_red_black.mp4', 'T02': 'G05_pattern_blue_white.mp4', 'T03': 'G06_pattern_yellow_purple.mp4',
         'T04': 'G07_pattern_orange_stripes.mp4', 'T05': 'G08_pattern_green_gold_okir.mp4'}
CARD = {'T01': 'M11_T01_W252F_Sisiwit.mov', 'T02': 'M11_T02_Group_Hope_Kuratsa_Pantomina.mov',
        'T03': 'M11_T03_Group_Faith_Itik_Itik.mov', 'T04': 'M11_T04_Group_Love_Dayang_Dayang.mov',
        'T05': 'M11_T05_N420F_Singkil.mov'}

# ---------------------------------------------------------------- grade (looks/make_looks.py starting values)
NORM = {'iphone': 'eq=saturation=0.92:contrast=0.98,colorbalance=rm=0.015:bm=-0.01',
        'sony': 'hqdn3d=1.5:1.5:3:3,colorbalance=rs=-0.02:rm=-0.025:bm=0.015:bh=0.02',
        'phone_sd': 'unsharp=5:5:0.55:5:5:0.0,eq=saturation=0.96,colorbalance=rm=0.01:bm=-0.01',
        'phone': 'eq=saturation=0.95'}
# Warm Pasko Gold base, Fiesta Pop punch (a little more saturation and contrast than the v2 sample)
LOOK = ("colorbalance=rs=0.02:bs=-0.04:rm=0.035:gm=0.01:bm=-0.035:rh=0.05:gh=0.025:bh=-0.05,"
        "curves=all='0/0 0.25/0.22 0.5/0.52 0.75/0.79 1/0.98',eq=saturation=1.14:contrast=1.03,vignette=PI/5")
GRAIN = 'noise=alls=3:allf=t'
ENC = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
       '-g', '30', '-keyint_min', '30', '-bf', '2', '-x264-params', 'open_gop=0', '-r', str(FPS), '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709',
       '-video_track_timescale', '15360', '-threads', '4']


# ---------------------------------------------------------------- time maps
def load_cut():
    c = json.load(open(CUT))
    o, segs = 0.0, []
    for s in c['segments']:
        segs.append(dict(s, out_from=o))
        o += s['src_to'] - s['src_from']
    return c, segs


CUTL, SEGS = load_cut()
OUT_DUR = CUTL['output_duration_s']
BLOCKS = CUTL['team_blocks_output_time']
INTERLUDE = CUTL.get('interlude_output_time')
POST = -10.843  # v1 times after the showcase -> original-flow output times (file - 3.664)


def P(t):
    return round(t + POST, 3)


def out_beats():
    B = json.load(open(LOCAL))['beats_s']
    ob = []
    for s in SEGS:
        ob += [s['out_from'] + b - s['src_from'] for b in B if s['src_from'] <= b < s['src_to'] - 1e-3]
    return sorted(set(round(x, 4) for x in ob))


BEATS = out_beats()


def snap(t, tol=0.35):
    b = min(BEATS, key=lambda x: abs(x - t))
    return b if abs(b - t) <= tol else t


def fr(t):
    return int(round(t * FPS))


def file_to_out(t):
    """Map a FILE time to OUTPUT time through the first real (non-fill) segment that holds it; None if removed."""
    # the most specific segment wins: the one whose source starts latest at or before t (team calls overlap by a beat)
    hits = [s for s in SEGS if 'fill' not in s['name'] and s['src_from'] - 0.4 <= t < s['src_to']]
    if not hits:
        return None, None
    s = max(hits, key=lambda s: s['src_from'])
    return s['out_from'] + max(0.0, t - s['src_from']), s


# ---------------------------------------------------------------- lyrics (style 6 stacked wall; calm bridge)
CYCLE, GW, BRIDGE = 'cycle', 'goldwhite', 'bridge'


def line_palette(t_out, text):
    if 'Limang' in text:
        return CYCLE
    if 106.5 <= t_out < 131.2:
        return BRIDGE
    # the block (or interlude) that starts latest at or just before the line wins: calls are sung on the downbeat
    spans = [(b['start_s'], b['end_s'], 'team:' + {'W252F': 'T01', 'Group Hope': 'T02', 'Group Faith': 'T03', 'Group Love': 'T04',
                                                  'N420F': 'T05'}[b['team'].split(' \u00b7')[0]]) for b in BLOCKS]
    if INTERLUDE:
        spans.append((INTERLUDE['start_s'], INTERLUDE['end_s'], CYCLE))
    hits = [sp for sp in spans if sp[0] - 0.3 <= t_out < sp[1]]
    if hits:
        return max(hits, key=lambda sp: sp[0])[2]
    if 'Dayang' in text or 'panalo' in text:
        return 'team:T04'
    if 55.0 <= t_out < 72.5 or P(240.0) <= t_out < P(257.5):
        return CYCLE
    return GW


# no lyric text while these graphics own the frame (title, cards, winner reveal, birit, closing)
def suppress_windows():
    w = [(17.0, 23.84), (P(222.5), P(227.68)), (P(284.0), OUT_DUR + 1)]
    for b in BLOCKS:
        w.append((b['start_s'] - 0.05, snap(b['start_s'] + 4 * 0.5164)))  # card bar
    return w


def build_lyrics():
    L = json.load(open(LYR))['lyrics']
    out = []
    for ln in L:
        a, seg = file_to_out(ln['start'])
        if a is None:
            continue
        if 'zero eff' in ln['text'] or ln['text'].startswith('En! En'):
            continue  # owner: N420F music only
        b = seg['out_from'] + min(ln['end'], seg['src_to']) - seg['src_from']
        words = ln['text'].split()
        wts = [len(x) + 2 for x in words]
        span = max(0.4, (b - a) * 0.82)
        t, times = a, []
        for x in wts:
            times.append(round(t, 3)); t += span * x / sum(wts)
        out.append({'start': round(a, 3), 'end': round(b, 3), 'text': ln['text'], 'words': words, 'word_t': times,
                    'palette': line_palette(a, ln['text'])})
    return out


# ---------------------------------------------------------------- timeline
def C(t, mid, src_in, **kw):
    return dict(t=t, type='clip', media=mid, src_in=src_in, **kw)


def build_timeline():
    """Shots in event order. Each start is snapped to the nearest beat (except pinned)."""
    S = []
    # 1. INTRO (file 0-21): arrival, entrance photo, fast-forward, M07 parol ignition into the title
    S += [dict(t=0.0, type='photo', media='9b6793fe', pin=True),
          C(3.10, 'c1b6980b', 0.50, note='FF: LED wall at the Suntec entrance'),
          C(6.84, 'c1b6980b', 8.70, note='FF: escalators up to the 606 door'),
          dict(t=11.34, type='gfx', path='M07_parol_ignition_opener.mp4', src_in=0, note='M07: flare peak lands on the 21.0 title hit'),
          dict(t=17.336, type='gfx', path='G02_capiz_parol_closeup.mp4', src_in=0, pin=True, note='G02 under the 3D opening title')]
    # 2. RAP VERSE (file 27.5-59): setup, registration, arrivals (one shot per bar, lyric-matched)
    S += [C(23.84, '34a168cd', 3.4, note='backdrop reveal (after the ceiling-light pan)'), C(27.97, 'b9962044', 3.0), C(30.04, 'f5c05328', 1.0),
          C(32.10, '10c87d86', 0.1), C(34.17, 'b0569845', 15.5), C(36.23, '15769965', 3.0), C(38.30, '3130c938', 6.2),
          C(40.36, '1a2a6a12', 1.0), C(42.43, '9b76b7f4', 0.5), C(44.50, '295a52de', 0.5), C(46.56, '5acc7eea', 0.2),
          C(48.63, '53ca287a', 2.0), C(50.69, 'aa0e4dab', 0.3), C(52.76, 'c4171089', 1.0)]
    # 3. CHORUS 1 + WORSHIP (file 59.2-110.5): drop on the hug, raised hands, band, belt
    S += [C(55.54, '979763f9', 10.2, note='drop: greetings and hugs'), C(59.67, '7936257d', 11.0),
          C(63.80, '92f8b222', 113.5), C(67.93, '9f96f27d', 0.5), C(72.06, '2028df5d', 47.5), C(76.20, '07544250', 5.2),
          C(80.33, 'b3280237', 0.5, note='"Sa tunog ng gitara"'), C(84.46, '9f96f27d', 205.0),
          C(88.60, '92f8b222', 208.5, note='"Mga kamay ay sabay na itinaas"'), C(92.73, '281002e4', 9.0),
          dict(t=96.86, type='split', a=('7936257d', 27.0), b=('9f96f27d', 152.5)),
          C(100.99, '712174a7', 0.2), C(103.06, 'c4171089', 7.5, note='belt: worship leader arm raised')]
    # 4. PRAYER BRIDGE (file 110.5-135): candlelight, the Word, the pastor praying. Calm, slower cuts, no FX
    S += [C(106.84, '3585cb5c', 0.0, note='candle close-up'), C(110.14, 'd91972cf', 13.5, note='the Word'),
          C(114.54, '087633f8', 18.5, note='pastor praying (solemn)'), C(118.94, '13532f03', 4.5),
          C(123.24, '671d77a4', 4.5, note='keyboard by candlelight'), C(127.00, 'de0f39bb', 6.0)]
    # 5. TEAM BLOCKS (original song flow, owner 7 Dec: unequal time OK). Each block runs from its team's sung call to
    #    the next call. Card bar on the first downbeat, then approved shots splitting the remaining beats.
    fair = {'T01': [('f98fc617', 5.2), ('f98fc617', 14.2), ('f98fc617', 23.2), ('f98fc617', 32.2)],
            'T02': [('2293701f', 5.2), ('2293701f', 27.7), ('2293701f', 45.7)],
            'T03': [('5ffdccd1', 22.5)],
            'T04': [('90d05404', 0.4), ('90d05404', 19.4), ('90d05404', 31.4), ('90d05404', 46.4)],
            'T05': [('29f40328', 100.5), ('29f40328', 220.5), ('29f40328', 244.5)]}

    def bidx(t):
        return BEATS.index(min(BEATS, key=lambda x: abs(x - t)))
    for k, b in enumerate(BLOCKS):
        tid = 'T0%d' % (k + 1)
        b0, b1 = bidx(b['start_s']), bidx(b['end_s'])
        S.append(dict(t=b['start_s'], type='weavecard', team=tid, pin=True))
        rest = b1 - (b0 + 4)
        n = max(1, min(len(fair[tid]), rest // 6))
        cuts = [b0 + 4 + (rest * j) // n for j in range(n)]
        for j, (mid, si) in enumerate(fair[tid][:n]):
            S.append(C(BEATS[cuts[j]], mid, si, team=tid, pin=True))
    # chorus interruption between Love and N420F: all five teams once each (two per frame), then the crowd
    if INTERLUDE:
        i0, i1 = bidx(INTERLUDE['start_s']), bidx(INTERLUDE['end_s'])
        q = [i0 + ((i1 - i0) * j) // 4 for j in range(4)]
        S += [dict(t=INTERLUDE['start_s'], type='split', a=('f98fc617', 118.5), b=('2293701f', 120.0), pin=True,
                   note='chorus "Iba-ibang landas, iisang pamilya": W252F | Hope'),
              dict(t=BEATS[q[1]], type='split', a=('f0c2ff45', 138.5), b=('90d05404', 124.5), pin=True, note='Faith | Love'),
              dict(t=BEATS[q[2]], type='split', a=('0bc8350e', 24.0), b=('8d8f9516', 0.5), pin=True, note='N420F | crowd'),
              C(BEATS[q[3]], '03b83111', 8.0, pin=True, note='crowd cheering')]
    # 6. RAP BUILD + WINNER (file 207-233.5)
    S += [dict(t=P(214.208), type='strip5', pin=True, clips=[('f98fc617', 136.0), ('2293701f', 62.0), ('f0c2ff45', 168.5),
                                                          ('90d05404', 154.5), ('0bc8350e', 231.0)],
               note='"Limang grupo, limang talento": all five, equal width'),
          dict(t=P(216.78), type='gfx', path='G01_islands_lighting_up.mp4', src_in=0, note='"Mula Luzon, Visayas, Mindanao"'),
          dict(t=P(222.68), type='winner', note='M10 + WINNER over G10 gold rain on "Dayang Dayang!"'),
          C(P(227.68), '90d05404', 212.5, team='T04', note='the winners, real footage ("Kayo ang panalo!")'),
          dict(t=P(229.98), type='photo', media='ea498f51', note='"Pero bawat grupo, may husay": all performers (still; the video pans)'),
          C(P(232.98), '26dea2f3', 0.5), C(P(235.18), 'd05ac4e8', 12.5, natural=0.9, note='applause lift (live sound)'),
          C(P(237.93), '7936257d', 34.5)]
    # 7. FINAL CHORUS (file 233.5-277): celebration, gifts, birthdays, prayer over celebrants, group photo build
    S += [C(P(240.68), '38454958', 10.0, note='drop: dance circle'), C(P(244.81), '03b83111', 36.5), C(P(248.94), '32d1594d', 14.5),
          C(P(253.07), 'dbc9a4a1', 31.0), C(P(257.20), '64867eff', 0.2, note='"regalo at ngiti ng nagwagi"'),
          C(P(261.33), '60915db1', 0.8, note='"Sa birthday": candles lit'), C(P(263.40), '82715a22', 0.5),
          C(P(265.46), '872b34cf', 0.5), C(P(267.53), '789811a5', 0.2, note='"Sama-sama sa isang malaking larawan"'),
          C(P(269.60), '4d86600f', 22.5, note='prayer over the celebrants'), C(P(273.73), 'cbef1461', 0.5),
          dict(t=P(277.86), type='split', a=('a2795a1f', 13.0), b=('0f1ebacf', 0.5)), C(P(281.99), '0f1ebacf', 0.5)]
    # 8. BIRIT + HERO + CLOSING
    S += [dict(t=P(284.18), type='gfx', path='G11_parol_fireworks.mp4', src_in=0, note='biggest hit'),
          dict(t=P(287.27), type='gallery', photos=['016b9d20', '39672943', '44dec90d', '5208d821', '5c3dc79b', 'cc681d2c'],
               note='M06 photo wall'),
          C(P(294.38), 'a8752e93', 0.2, note='HERO: whole-event group photo (all teams) on the 287.2 file-time birit'),
          dict(t=P(297.38), type='closing', note='M12 over G12 parol dimming; natural resolution, no fade')]
    for s in S:
        if not s.get('pin'):
            s['t'] = snap(s['t'])
    ov_p = ENGINE / 'music_maps/nde_d2_shot_overrides.json'
    if ov_p.exists() and not os.environ.get('NDE_NO_OVERRIDES'):
        ov = json.load(open(ov_p))['overrides']
        for s in S:
            for slot in ('clip', 'a', 'b'):
                o = ov.get(f'{s["t"]:.2f}|{slot}')
                if not o:
                    continue
                if slot == 'clip':
                    s['media'], s['src_in'] = o['media'], o['src_in']
                else:
                    s[slot] = (o['media'], o['src_in'])
                s['qc'] = o.get('why', 'shot QC')
    S.sort(key=lambda s: s['t'])
    total = fr(OUT_DUR)
    for s in S:
        s['f0'] = fr(s['t'])
    for i, s in enumerate(S):
        s['frames'] = (S[i + 1]['f0'] if i + 1 < len(S) else total) - s['f0']
    # overlays (absolute output time)
    O = [dict(t=17.336, kind='alpha', path=str(JOB / 'titles/opening.mov'), halo=True, note='3D opening title')]
    # M08 light-wash transitions removed (owner 7 Dec: the moving streak between scenes looked like an artifact): hard cuts
    for t in (55.54, P(240.68)):
        O.append(dict(t=t - 1 / FPS, kind='key', path=str(MUSE / 'G03_rock_energy_burst.mp4'), src_in=30, frames=50,
                      fade_out=0.6, note='G03 burst on the drop'))
    for o in O:
        o['f0'] = fr(o['t'])
    return S, O


SEG_BOUNDS = ([0.0, 23.84, 55.54, 106.84] + [b['start_s'] for b in BLOCKS] + ([INTERLUDE['start_s']] if INTERLUDE else [])
              + [P(214.208), P(240.68), P(284.18)])


def segments(S):
    shot_f = [s['f0'] for s in S]
    starts = sorted(set(min(shot_f, key=lambda f: abs(f - fr(t))) for t in SEG_BOUNDS))
    total = fr(OUT_DUR)
    segs = []
    for i, f0 in enumerate(starts):
        f1 = starts[i + 1] if i + 1 < len(starts) else total
        items = [s for s in S if f0 <= s['f0'] < f1]
        assert items and items[0]['f0'] == f0, f'segment at frame {f0} does not start on a shot'
        segs.append(dict(id=f'N{i + 1:02d}', f0=f0, f1=f1, items=items))
    return segs


# ---------------------------------------------------------------- media helpers
_MEDIA = None


def media(prefix):
    global _MEDIA
    if _MEDIA is None:
        m = json.load(open(JOB / 'manifest.json'))['media']
        _MEDIA = list(m.values()) if isinstance(m, dict) else m
    hits = [e for e in _MEDIA if e['media_id'].startswith(prefix)]
    assert len(hits) == 1, prefix
    return hits[0]


def camera(e):
    name = (e.get('sources') or [{}])[0].get('name', '')
    if e['media_id'].startswith('f98fc617'):
        return 'phone_sd'
    if e.get('hdr'):
        return 'iphone'
    return 'sony' if name.startswith('C0') else 'phone'


def clip_chain(e, w=W, h=H):
    cam = camera(e)
    if cam == 'phone_sd':  # 1024x576 Sisiwit: conservative lanczos upscale + light sharpen (no AI, no invented detail)
        base = f'scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},fps={FPS},setsar=1,format=yuv420p'
    else:
        base = video_filter(e, w, h, FPS, fit='cover' if w != W else 'auto')
    return f'{base},{NORM[cam]},{LOOK},{GRAIN},format=yuv420p'


def photo_path(prefix):
    e = media(prefix)
    for d in (JOB / 'cards', NJ / 'cards'):
        p = d / f'{e["media_id"]}.jpg'
        if p.exists():
            return p
    (NJ / 'cards').mkdir(parents=True, exist_ok=True)
    p = NJ / 'cards' / f'{e["media_id"]}.jpg'
    photo_card(JOB / e['file'], p, seed=int(e['media_id'][:6], 16))
    return p


def heic_to_jpg(prefix):
    e = media(prefix)
    p = NJ / 'photos' / f'{e["media_id"]}.jpg'
    if not p.exists():
        import pillow_heif
        from PIL import Image, ImageOps
        pillow_heif.register_heif_opener()
        p.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(JOB / e['file']) as im:
            im = ImageOps.exif_transpose(im).convert('RGB'); im.thumbnail((2400, 2400)); im.save(p, quality=92)
    return p


# ---------------------------------------------------------------- text layer (PIL)
_F = {}


def font(sz):
    from PIL import ImageFont
    sz = int(sz)
    if sz not in _F:
        _F[sz] = ImageFont.truetype(str(FONT), sz)
    return _F[sz]


_WC = {}


def word_img(w, size, col, stroke=3):
    from PIL import Image, ImageDraw, ImageFilter
    key = (w, size, col)
    if key in _WC:
        return _WC[key]
    f = font(size)
    d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    bw, bh = int(d.textlength(w, font=f)) + 40, int(size * 1.5)
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0))
    lum = 0.299 * col[0] + 0.587 * col[1] + 0.114 * col[2]
    if lum < 150:  # dark team colours (red, blue, green): white keyline, then a dark outer edge so they read on any shot
        ImageDraw.Draw(im).text((20, 6), w, font=f, fill=(20, 10, 6, 235), stroke_width=stroke + 4, stroke_fill=(20, 10, 6, 235))
        ImageDraw.Draw(im).text((20, 6), w, font=f, fill=col + (255,), stroke_width=stroke, stroke_fill=(255, 250, 240, 255))
    else:
        ImageDraw.Draw(im).text((20, 6), w, font=f, fill=col + (255,), stroke_width=stroke + 1, stroke_fill=(28, 14, 8, 235))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    sh.putalpha(im.split()[3].point(lambda v: int(v * 0.75)).filter(ImageFilter.GaussianBlur(9)))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 4)); out.alpha_composite(im)
    _WC[key] = out
    return out


def with_alpha(im, a):
    if a >= 0.999:
        return im
    im = im.copy(); im.putalpha(im.split()[3].point(lambda v: int(v * a))); return im


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def word_colour(pal, i):
    if pal == CYCLE:
        return FIVE[i % 5]
    if pal.startswith('team:'):
        c = TEAM[pal[5:]][0]
        if pal == 'team:T05':
            return [c, GOLD][i % 2]
        if pal == 'team:T04':
            return [c, GOLD, WHITE][i % 3]
        return [c, WHITE][i % 2]
    return [GOLD, WHITE][i % 2]


class TextLayer:
    def __init__(self, lyrics, S):
        self.lyrics, self.S = lyrics, S
        self.sup = suppress_windows()
        self.stickers = [(b['start_s'], b['end_s'], 'T0%d' % (k + 1)) for k, b in enumerate(BLOCKS)]

    def suppressed(self, t):
        return any(a <= t < b for a, b in self.sup)

    def frame(self, n):
        """RGBA PIL image or None for output frame n."""
        from PIL import Image
        t = n / FPS
        fr_img = None

        def canvas():
            nonlocal fr_img
            if fr_img is None:
                fr_img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            return fr_img
        for ln in self.lyrics:
            if not (ln['start'] - 0.5 <= t <= ln['end'] + 0.6):
                continue
            if ln['palette'] == BRIDGE:
                a = ease((t - (ln['start'] - 0.35)) / 0.5) * (1 - ease((t - (ln['end'] + 0.05)) / 0.5))
                if a > 0.01 and not self.suppressed(t):
                    k = ease((t - ln['start']) / max(0.5, ln['end'] - ln['start'])) * 0.8
                    col = tuple(int(WHITE[i] + (GOLD[i] - WHITE[i]) * k) for i in range(3))
                    im = with_alpha(word_img(ln['text'], 46, SOFT if k < 0.15 else col, stroke=2), a)
                    canvas().alpha_composite(im, ((W - im.width) // 2, int(H * 0.84) - im.height // 2))
                continue
            self.stacked(canvas, ln, t)
        for a, b, tid in self.stickers:
            if snap(a + 4 * 0.5164) <= t < b - 0.05:
                self.sticker(canvas(), tid, min(1.0, (t - snap(a + 4 * 0.5164)) / 0.2))
        if P(222.68) + 0.5 <= t < P(227.68):
            self.winner(canvas(), (t - P(223.18)))
        return fr_img

    def stacked(self, canvas, ln, t):
        out_k = ease((t - (ln['end'] + 0.08)) / 0.3)
        if out_k >= 1:
            return
        shown = [i for i, wt in enumerate(ln['word_t']) if t >= wt and not self.suppressed(wt) and not self.suppressed(t)]
        if not shown:
            return
        y = H * 0.90
        for j, i in enumerate(reversed(shown)):
            size = 92 if i % 2 == 0 else 60
            k = ease((t - ln['word_t'][i]) / 0.18)
            im = with_alpha(word_img(ln['words'][i].upper() if size == 92 else ln['words'][i], size,
                                     word_colour(ln['palette'], i)), k * (1 - out_k) * max(0.3, 1 - j * 0.12))
            canvas().alpha_composite(im, (int(W * 0.045 - (1 - k) * 70), int(y - im.height)))
            y -= im.height * 0.74
            if y < H * 0.30:
                break

    def sticker(self, cv, tid, k):
        from PIL import Image, ImageDraw
        col, team, dance = TEAM[tid]
        f1, f2 = font(34), font(24)
        d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
        wdt = int(max(d.textlength(team, font=f1), d.textlength(dance, font=f2))) + 56
        im = Image.new('RGBA', (wdt + 12, 104), (0, 0, 0, 0))
        dd = ImageDraw.Draw(im)
        dd.rounded_rectangle((6, 8, wdt + 6, 100), 22, fill=(0, 0, 0, 90))
        dd.rounded_rectangle((0, 0, wdt, 92), 22, fill=col + (240,), outline=GOLD + (255,), width=4)
        tc = (28, 18, 6) if tid == 'T03' else WHITE
        dd.text((28, 8), team, font=f1, fill=tc)
        dd.text((28, 52), dance, font=f2, fill=(60, 40, 10) if tid == 'T03' else (255, 236, 200))
        im = im.rotate(-3, resample=Image.BICUBIC, expand=True)
        cv.alpha_composite(with_alpha(im, k), (int(56 - (1 - k) * 40), 48))

    def winner(self, cv, dt):
        k = ease(dt / 0.25)
        im = word_img('WINNER', 120, GOLD, stroke=6)
        if k < 1:
            from PIL import Image
            s = 1.6 - 0.6 * k
            im = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
        cv.alpha_composite(with_alpha(im, k), ((W - im.width) // 2, int(H * 0.20) - im.height // 2))


# ---------------------------------------------------------------- segment render
def build_cmd(seg, O, out_path):
    inputs, g, labels = [], [], []

    def inp(args):
        inputs.extend(args); return inputs.count('-i') - 1

    for k, it in enumerate(seg['items']):
        n = it['frames']; d = n / FPS; t = it['type']
        if t == 'clip':
            e = media(it['media'])
            if it['src_in'] + d > (e.get('duration') or 1e9) + 0.02:
                raise ValueError(f'{it["media"]} @{it["src_in"]}: {d:.2f}s runs past the clip end {e.get("duration")}')
            i = inp(['-ss', f'{it["src_in"]:.3f}', '-t', f'{d + 0.5:.3f}', '-i', str(JOB / e['file'])])
            g.append(f'[{i}:v]{clip_chain(e)},trim=end_frame={n},setpts=PTS-STARTPTS[v{k}]')
        elif t == 'photo':
            p = photo_path(it['media']) if media(it['media'])['file'].endswith('.jpg') or (JOB / 'cards' / f'{media(it["media"])["media_id"]}.jpg').exists() \
                else None
            if p is None:
                src = heic_to_jpg(it['media']); p = NJ / 'cards' / src.name
                if not p.exists():
                    (NJ / 'cards').mkdir(parents=True, exist_ok=True); photo_card(src, p, seed=int(src.stem[:6], 16))
            i = inp(['-loop', '1', '-framerate', str(FPS), '-t', f'{d + 0.2:.3f}', '-i', str(p)])
            g.append(f"[{i}:v]zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={W}x{H}:fps={FPS},"
                     f"setsar=1,format=yuv420p,{LOOK},{GRAIN},format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[v{k}]")
        elif t == 'gfx':
            i = inp(['-i', str(MUSE / it['path'])])
            g.append(f'[{i}:v]fps={FPS},setsar=1,format=yuv420p,trim=start_frame={it.get("src_in", 0)}:end_frame={it.get("src_in", 0) + n},'
                     f'setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n}[v{k}]')
        elif t == 'weavecard':
            i = inp(['-i', str(MUSE / WEAVE[it['team']])]); j = inp(['-i', str(MUSE / CARD[it['team']])])
            g.append(f'[{i}:v]fps={FPS},setsar=1,format=yuv420p,eq=brightness=-0.06:saturation=1.05,trim=end_frame={n},setpts=PTS-STARTPTS[wv{k}];'
                     f'[{j}:v]fps={FPS},format=rgba,tpad=stop_mode=clone:stop_duration=3,trim=end_frame={n},setpts=PTS-STARTPTS,split[ca{k}][cb{k}];'
                     f'[cb{k}]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.75,boxblur=22:2[ch{k}];'
                     f'[wv{k}][ch{k}]overlay=format=auto[wh{k}];[wh{k}][ca{k}]overlay=format=auto,format=yuv420p[v{k}]')
        elif t in ('split', 'strip5'):
            parts = [it['a'], it['b']] if t == 'split' else it['clips']
            pw = W // len(parts)
            sub = []
            for q, (mid, si) in enumerate(parts):
                e = media(mid)
                i = inp(['-ss', f'{si:.3f}', '-t', f'{d + 0.5:.3f}', '-i', str(JOB / e['file'])])
                g.append(f'[{i}:v]{clip_chain(e, pw, H)},trim=end_frame={n},setpts=PTS-STARTPTS[p{k}_{q}]')
                sub.append(f'[p{k}_{q}]')
            boxes = ','.join(f'drawbox=x={q * pw - 4}:y=0:w=8:h={H}:color=0xE7B75A@1:t=fill' for q in range(1, len(parts)))
            g.append(f'{"".join(sub)}hstack={len(parts)},{boxes},format=yuv420p[v{k}]')
        elif t == 'gallery':
            gp = NJ / 'tmp' / f'{seg["id"]}_M06.mp4'
            gp.parent.mkdir(parents=True, exist_ok=True)
            photos = [heic_to_jpg(p) for p in it['photos']]
            render_gallery(JOB / 'assets/M06_photo_wall.mp4', 'M06', photos, gp,
                           ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p'], frames=n)
            i = inp(['-i', str(gp)])
            g.append(f'[{i}:v]fps={FPS},setsar=1,format=yuv420p,{LOOK},format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[v{k}]')
        elif t == 'winner':
            i = inp(['-i', str(MUSE / 'G10_winner_gold_rain.mp4')]); j = inp(['-i', str(MUSE / 'M10_winner_reveal_dayang_dayang.mov')])
            g.append(f'[{i}:v]fps={FPS},setsar=1,format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[wr{k}];'
                     f'[{j}:v]fps={FPS},format=rgba,tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n},setpts=PTS-STARTPTS,split[ma{k}][mb{k}];'
                     f'[mb{k}]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.75,boxblur=22:2[mh{k}];'
                     f'[wr{k}][mh{k}]overlay=format=auto[wq{k}];[wq{k}][ma{k}]overlay=format=auto,format=yuv420p[v{k}]')
        elif t == 'closing':
            i = inp(['-i', str(MUSE / 'G12_parol_dimming.mp4')]); j = inp(['-i', str(MUSE / 'M12_closing_title.mov')])
            slow = max(1.0, n / 300.0)
            mn, _ = title_timing(MUSE / 'M12_closing_title.mov')
            g.append(f'[{i}:v]fps={FPS},setpts={slow:.4f}*PTS,fps={FPS},setsar=1,format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[cg{k}];'
                     f'[{j}:v]fps={FPS},format=rgba,tpad=stop_mode=clone:stop_duration={max(0, n - mn) / FPS + 0.5:.3f},trim=end_frame={n},'
                     f'setpts=PTS-STARTPTS,split[ma{k}][mb{k}];[mb{k}]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.7,boxblur=22:2[mh{k}];'
                     f'[cg{k}][mh{k}]overlay=format=auto[cq{k}];[cq{k}][ma{k}]overlay=format=auto,format=yuv420p[v{k}]')
        else:
            raise ValueError(t)
        labels.append(f'[v{k}]')
    g.append(f'{"".join(labels)}concat=n={len(labels)}:v=1:a=0[base]')
    cur = 'base'
    for q, o in enumerate(o for o in O if seg['f0'] - 60 < o['f0'] < seg['f1']):
        at = (o['f0'] - seg['f0'])
        skip = max(0, -at)
        if o['kind'] == 'alpha':
            i = inp(['-i', o['path']])
            g.append(f'[{i}:v]fps={FPS},format=rgba,trim=start_frame={skip},setpts=PTS-STARTPTS+{max(0, at)}/{FPS}/TB,split[oa{q}][ob{q}];'
                     f'[ob{q}]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.7,boxblur=22:2[oh{q}];'
                     f'[{cur}][oh{q}]overlay=eof_action=pass:format=auto[oc{q}];[oc{q}][oa{q}]overlay=eof_action=pass:format=auto[ov{q}]')
        else:
            i = inp(['-i', o['path']])
            s0 = o.get('src_in', 0) + skip
            nfr = o['frames'] - skip
            if nfr <= 0:
                continue
            fade = f',fade=t=out:st={max(0, nfr / FPS - o["fade_out"]):.3f}:d={o["fade_out"]}:alpha=1' if o.get('fade_out') else ''
            g.append(f'[{i}:v]fps={FPS},format=yuva420p,trim=start_frame={s0}:end_frame={s0 + nfr},setpts=PTS-STARTPTS,'
                     f'lumakey=threshold=0.06:tolerance=0.10:softness=0.18{fade},setpts=PTS-STARTPTS+{max(0, at)}/{FPS}/TB[ok{q}];'
                     f'[{cur}][ok{q}]overlay=eof_action=pass:format=auto[ov{q}]')
        cur = f'ov{q}'
    nseg = seg['f1'] - seg['f0']
    ti = inp(['-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', 'pipe:0'])
    g.append(f'[{ti}:v]format=rgba[txt];[{cur}][txt]overlay=format=auto,format=yuv420p,trim=end_frame={nseg},setpts=PTS-STARTPTS[vout]')
    return ['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(g), '-map', '[vout]', '-an'] + ENC + [str(out_path)]


def render_segment(seg, O, text, out_path, f_from=None, f_to=None):
    cmd = build_cmd(seg, O, out_path)
    log = open(str(out_path) + '.log', 'w')
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=log)
    blank = bytes(W * H * 4)
    try:
        for n in range(seg['f0'], seg['f1']):
            im = text.frame(n)
            p.stdin.write(blank if im is None else im.tobytes())
        p.stdin.close()
    except BrokenPipeError:
        pass
    rc = p.wait(); log.close()
    if rc != 0:
        raise RuntimeError(f'{seg["id"]} failed: ' + open(str(out_path) + '.log').read()[-1500:])
    got = int(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                                         'stream=nb_read_packets', '-of', 'json', str(out_path)], capture_output=True, text=True).stdout)['streams'][0]['nb_read_packets'])
    want = seg['f1'] - seg['f0']
    if got != want:
        raise RuntimeError(f'{seg["id"]}: {got} frames, wanted {want}')
    return out_path


def subseg(seg, f0, f1):
    """Cut a segment to [f0, f1) for range renders: items trimmed, sources advanced."""
    items = []
    for it in seg['items']:
        a, b = it['f0'], it['f0'] + it['frames']
        if b <= f0 or a >= f1:
            continue
        it = json.loads(json.dumps(it))
        cut = max(0, f0 - a)
        if cut:
            if it['type'] == 'clip':
                it['src_in'] += cut / FPS
            elif it['type'] in ('split', 'strip5'):
                if 'a' in it:
                    it['a'] = (it['a'][0], it['a'][1] + cut / FPS); it['b'] = (it['b'][0], it['b'][1] + cut / FPS)
                else:
                    it['clips'] = [(m, s + cut / FPS) for m, s in it['clips']]
            elif it['type'] == 'gfx':
                it['src_in'] = it.get('src_in', 0) + cut
            else:
                raise ValueError(f'range start inside a {it["type"]} item; start on a shot boundary')
        it['f0'] = max(a, f0); it['frames'] = min(b, f1) - it['f0']
        items.append(it)
    return dict(seg, id=f'{seg["id"]}r', f0=f0, f1=f1, items=items)


def mix_audio(f0, f1, S, out_wav):
    """D2 edit audio [f0,f1) + short live-sound lifts (natural sound of the shot on screen), then -16 LUFS."""
    a0, d = f0 / FPS, (f1 - f0) / FPS
    lifts = [s for s in S if s.get('natural') and f0 <= s['f0'] < f1]
    inputs = ['-ss', f'{a0:.4f}', '-t', f'{d:.4f}', '-i', str(AUDIO)]
    g, mixes = [], ['[m]']
    duck = '1'
    for q, s in enumerate(lifts):
        e = media(s['media']); st = s['f0'] / FPS - a0; ln = s['frames'] / FPS
        inputs += ['-ss', f'{s["src_in"]:.3f}', '-t', f'{ln:.3f}', '-i', str(JOB / e['file'])]
        g.append(f'[{q + 1}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.25,afade=t=out:st={max(0, ln - 0.35):.3f}:d=0.35,'
                 f'volume={s["natural"]},adelay={int(st * 1000)}|{int(st * 1000)}[l{q}]')
        mixes.append(f'[l{q}]')
        duck += f'-0.45*between(t,{st:.3f},{st + ln:.3f})'
    g.insert(0, f'[0:a]aresample=48000,volume=\'{duck}\':eval=frame[m]')
    g.append(f'{"".join(mixes)}amix=inputs={len(mixes)}:normalize=0:duration=first[pre]')
    pre = str(out_wav) + '.pre.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(g), '-map', '[pre]', '-c:a', 'pcm_s16le', pre], check=True)
    meas = subprocess.run(['ffmpeg', '-v', 'info', '-i', pre, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                          capture_output=True, text=True).stderr
    m = json.loads(meas[meas.rfind('{'):meas.rfind('}') + 1])
    ln = (f'loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:measured_LRA={m["input_lra"]}:'
          f'measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pre, '-af', ln + ',aresample=48000', '-c:a', 'pcm_s16le', str(out_wav)], check=True)
    os.remove(pre)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['edl', 'render'])
    ap.add_argument('--from', dest='t0', type=float); ap.add_argument('--to', dest='t1', type=float)
    ap.add_argument('--out'); ap.add_argument('--keep', action='store_true', help='keep segment files')
    a = ap.parse_args()
    NJ.mkdir(parents=True, exist_ok=True)
    S, O = build_timeline()
    segs = segments(S)
    lyrics = build_lyrics()
    edl = dict(schema='nde-d2-edl-1', audio=str(AUDIO), cutlist=str(CUT), fps=FPS, width=W, height=H,
               total_frames=fr(OUT_DUR), total_s=OUT_DUR, segments=segs, overlays=O, lyrics=lyrics,
               team_blocks=[dict(b, f0=fr(b['start_s']), f1=fr(b['end_s']), frames=fr(b['end_s']) - fr(b['start_s'])) for b in BLOCKS])
    json.dump(edl, open(NJ / 'nde_d2_edl_v1.json', 'w'), indent=1)
    if a.cmd == 'edl':
        for sg in segs:
            print(f'== {sg["id"]} {sg["f0"] / FPS:7.2f}-{sg["f1"] / FPS:7.2f}')
            for it in sg['items']:
                what = it.get('media') or it.get('path') or it.get('team') or ''
                print(f'   {it["f0"] / FPS:7.2f} {it["frames"]:4d}f {it["type"]:9s} {what} {it.get("src_in", "")} {it.get("note", "")}')
        for b in edl['team_blocks']:
            print(f'block {b["team"]:34s} frames {b["f0"]}-{b["f1"]} = {b["frames"]} ({b["frames"] / FPS:.3f}s) beats {b["beats"]}')
        return
    f_lo = fr(a.t0) if a.t0 is not None else 0
    f_hi = fr(a.t1) if a.t1 is not None else fr(OUT_DUR)
    text = TextLayer(lyrics, S)
    tmp = NJ / 'tmp'; tmp.mkdir(exist_ok=True)
    parts = []
    for sg in segs:
        if sg['f1'] <= f_lo or sg['f0'] >= f_hi:
            continue
        sub = sg if (sg['f0'] >= f_lo and sg['f1'] <= f_hi) else subseg(sg, max(f_lo, sg['f0']), min(f_hi, sg['f1']))
        p = tmp / f'{sub["id"]}.mp4'
        print('render', sub['id'], sub['f0'], sub['f1'], flush=True)
        render_segment(sub, O, text, p)
        parts.append(p)
    lst = tmp / 'concat.txt'
    lst.write_text(''.join(f"file '{p}'\n" for p in parts))
    vid = tmp / 'video_only.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', str(vid)], check=True)
    if not a.keep:
        for p in parts:
            os.remove(p); os.remove(str(p) + '.log')
    wav = tmp / 'mix.wav'
    mix_audio(f_lo, f_hi, S, wav)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(vid), '-i', str(wav), '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', a.out], check=True)
    os.remove(vid); os.remove(wav)
    print('done', a.out)


if __name__ == '__main__':
    main()
