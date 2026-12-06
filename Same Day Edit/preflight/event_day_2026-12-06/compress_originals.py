#!/usr/bin/env python3
"""LOCAL MAC COPIES ONLY (Drive originals are never modified). Shrink heavy video originals in the SDE job IN PLACE (same resolution/fps/duration/HDR tags/rotation),
~20 Mbps HEVC 10-bit via VideoToolbox. Verify, then atomic replace. Never touches the manifest (single writer).
Usage: compress_originals.py [--loop SECONDS] [--dry]"""
import json, os, subprocess, sys, time
JOB = os.path.expanduser('~/SDE/job'); DONE = os.path.join(JOB, '..', '.compressed.json')
MIN_MB, MIN_MBPS, TARGET = 150, 30, "20M"
MAX_SIDE, TARGET_1080 = 1920, "16M"  # owner 14:55: 4K -> 1080p (renderer only uses aspect; master is 1080p)
LIMIT = int(os.environ.get("LIMIT", "0"))

def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True)
    return json.loads(r.stdout or '{}')

def vstream(j):
    return next((s for s in j.get('streams', []) if s.get('codec_type') == 'video'), {})

def one_pass(dry=False):
    done = json.load(open(DONE)) if os.path.exists(DONE) else {}
    man = json.load(open(os.path.join(JOB, 'manifest.json'))); media = man['media']
    # Never shrink camera-card media (it may still be uploaded to Drive from the job copy); Drive originals are never touched.
    camera = {v.get('media_id') for k, v in man.get('seen_sources', {}).items() if k.startswith('local:')}
    saved = 0; LIM = []
    for mid, m in media.items():
        if LIMIT and len(LIM) >= LIMIT: break
        if mid in camera: continue
        if m.get("kind") != "video" or m.get('status') != 'ok' or mid in done: continue
        src = os.path.join(JOB, m['file'])
        if not os.path.exists(src): continue
        mb = os.path.getsize(src) / 1e6; dur = float(m.get('duration') or 0)
        big = max(m.get('w') or 0, m.get('h') or 0) > MAX_SIDE
        if dur <= 0 or (m.get('rotation') or 0) != 0: continue
        if not big and (mb < MIN_MB or mb * 8 / dur < MIN_MBPS): continue
        if dry: print('would compress', mid, round(mb), 'MB', round(mb * 8 / dur), 'Mbps'); continue
        tmp = src + '.tmp.mp4' if src.lower().endswith('.mp4') else src + '.tmp.mov'
        vs = vstream(probe(src))
        W0, H0 = vs.get('width', 0), vs.get('height', 0)
        if max(W0, H0) > MAX_SIDE:
            k = MAX_SIDE / max(W0, H0); NW, NH = int(round(W0 * k / 2) * 2), int(round(H0 * k / 2) * 2)
        else:
            NW, NH = W0, H0
        vf = f"scale={NW}:{NH}:flags=lanczos,setparams=color_primaries={vs.get('color_primaries','bt709')}:color_trc={vs.get('color_transfer','bt709')}:colorspace={vs.get('color_space','bt709')}"
        rate = TARGET_1080 if (NW, NH) != (W0, H0) else TARGET
        cmd = ['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-noautorotate', '-i', src, '-map', '0:v:0', '-map', '0:a?', '-vf', vf,
               '-c:v', 'hevc_videotoolbox', '-b:v', rate, '-tag:v', 'hvc1', '-pix_fmt', 'p010le' if '10' in vs.get('pix_fmt', '') else 'yuv420p',
               '-color_primaries', vs.get('color_primaries', 'bt709'), '-color_trc', vs.get('color_transfer', 'bt709'),
               '-colorspace', vs.get('color_space', 'bt709'), '-c:a', 'copy', '-map_metadata', '0', '-movflags', '+faststart', tmp]
        if subprocess.run(cmd).returncode != 0 or not os.path.exists(tmp):
            print('FAIL encode', mid); done[mid] = 'fail'; continue
        o = probe(tmp); ov = vstream(o)
        ok = (abs(float(o['format']['duration']) - dur) < 0.2 and ov.get('width') == NW and ov.get('height') == NH
              and ov.get('color_transfer') == vs.get('color_transfer') and os.path.getsize(tmp) < os.path.getsize(src))
        if not ok:
            print('FAIL verify', mid); os.remove(tmp); done[mid] = 'fail'; continue
        new = os.path.getsize(tmp) / 1e6; os.replace(tmp, src); saved += mb - new
        done[mid] = round(new); LIM.append(1); print(f'{time.strftime("%T")} {mid} {mb:.0f} -> {new:.0f} MB')
        json.dump(done, open(DONE, 'w'))
    json.dump(done, open(DONE, 'w'))
    print(f'{time.strftime("%T")} pass saved {saved:.0f} MB')

if __name__ == '__main__':
    dry = '--dry' in sys.argv
    if '--loop' in sys.argv:
        iv = int(sys.argv[sys.argv.index('--loop') + 1])
        while True: one_pass(); sys.stdout.flush(); time.sleep(iv)
    else: one_pass(dry)
