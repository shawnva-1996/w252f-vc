#!/usr/bin/env python3
"""Shrink heavy video originals in the SDE job IN PLACE (same resolution/fps/duration/HDR tags/rotation),
~20 Mbps HEVC 10-bit via VideoToolbox. Verify, then atomic replace. Never touches the manifest (single writer).
Usage: compress_originals.py [--loop SECONDS] [--dry]"""
import json, os, subprocess, sys, time
JOB = os.path.expanduser('~/SDE/job'); DONE = os.path.join(JOB, '..', '.compressed.json')
MIN_MB, MIN_MBPS, TARGET = 150, 30, "20M"
LIMIT = int(os.environ.get("LIMIT", "0"))

def probe(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', p], capture_output=True, text=True)
    return json.loads(r.stdout or '{}')

def vstream(j):
    return next((s for s in j.get('streams', []) if s.get('codec_type') == 'video'), {})

def one_pass(dry=False):
    done = json.load(open(DONE)) if os.path.exists(DONE) else {}
    media = json.load(open(os.path.join(JOB, 'manifest.json')))['media']
    saved = 0; LIM = []
    for mid, m in media.items():
        if LIMIT and len(LIM) >= LIMIT: break
        if m.get("kind") != "video" or m.get('status') != 'ok' or mid in done: continue
        src = os.path.join(JOB, m['file'])
        if not os.path.exists(src): continue
        mb = os.path.getsize(src) / 1e6; dur = float(m.get('duration') or 0)
        if mb < MIN_MB or dur <= 0 or mb * 8 / dur < MIN_MBPS or (m.get('rotation') or 0) != 0: continue
        if dry: print('would compress', mid, round(mb), 'MB', round(mb * 8 / dur), 'Mbps'); continue
        tmp = src + '.tmp.mp4' if src.lower().endswith('.mp4') else src + '.tmp.mov'
        vs = vstream(probe(src))
        cmd = ['nice', '-n', '10', 'ffmpeg', '-v', 'error', '-y', '-noautorotate', '-i', src, '-map', '0:v:0', '-map', '0:a?',
               '-c:v', 'hevc_videotoolbox', '-b:v', TARGET, '-tag:v', 'hvc1', '-pix_fmt', 'p010le' if '10' in vs.get('pix_fmt', '') else 'yuv420p',
               '-color_primaries', vs.get('color_primaries', 'bt709'), '-color_trc', vs.get('color_transfer', 'bt709'),
               '-colorspace', vs.get('color_space', 'bt709'), '-c:a', 'copy', '-map_metadata', '0', '-movflags', '+faststart', tmp]
        if subprocess.run(cmd).returncode != 0 or not os.path.exists(tmp):
            print('FAIL encode', mid); done[mid] = 'fail'; continue
        o = probe(tmp); ov = vstream(o)
        ok = (abs(float(o['format']['duration']) - dur) < 0.2 and ov.get('width') == vs.get('width') and ov.get('height') == vs.get('height')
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
