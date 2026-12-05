"""HDR / mixed-format normalisation self-test (synthetic media only, no attendee footage).

  python3 tools/hdr_selftest.py <out dir> [--seconds 4]

Builds phone-like test clips from an SDR reference:
  hlg_4k60_rot.mov  HEVC Main10 3840x2160 60 fps HLG BT.2020, rotation metadata 90 (portrait phone)
  pq_4k30.mov       HEVC Main10 3840x2160 30 fps PQ BT.2020
  vfr_1080.mov      H.264 1080p variable frame rate (phone low-light style)
then normalises each through the ENGINE's own filter (render.video_filter, the same one sections use) to
1080p30 SDR BT.709 and measures PSNR against the SDR reference + timing. Writes hdr_selftest.json.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ENG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENG))
from sde.hdrlut import write_cube, sdr_to_hlg, hdr_rgb_to_sdr, pq_eotf  # noqa: E402
from sde.ingest import probe_media  # noqa: E402
from sde.render import video_filter  # noqa: E402
import numpy as np  # noqa: E402


def sh(cmd):
    t = time.monotonic()
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(r.stderr[-1500:])
    return round(time.monotonic() - t, 2), r.stderr


def sdr_to_pq(rgb, white=0.92):
    from sde.hdrlut import M709_TO_2020
    lin = np.power(np.clip(rgb, 0, 1), 2.4) / white
    nits = np.clip(lin @ M709_TO_2020.T, 0, None) * 203.0
    m1, m2, c1, c2, c3 = 0.1593017578125, 78.84375, 0.8359375, 18.8515625, 18.6875
    y = np.power(nits / 10000.0, m1)
    return np.power((c1 + c2 * y) / (1 + c3 * y), m2)


def psnr(a, b):
    _, err = sh(['ffmpeg', '-hide_banner', '-i', a, '-i', b, '-lavfi', '[0:v]format=yuv420p[x];[1:v]format=yuv420p[y];[x][y]psnr', '-f', 'null', '-'])
    for line in err.splitlines():
        if 'PSNR' in line and 'average:' in line:
            return float(line.split('average:')[1].split()[0])
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--seconds', type=float, default=4)
    a = ap.parse_args()
    o = Path(a.out)
    o.mkdir(parents=True, exist_ok=True)
    d = a.seconds
    rep = {'steps': {}}
    # SDR reference: busy, colourful, with skin-ish and highlight patches
    ref = o / 'ref_sdr_1080p30.mov'
    rep['steps']['ref'] = sh(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'testsrc2=s=1920x1080:r=30:d={d}',
                              '-c:v', 'libx264', '-crf', '10', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709',
                              '-color_primaries', 'bt709', '-color_trc', 'bt709', ref])[0]
    lut_hlg = write_cube(o / 'make_hlg.cube', sdr_to_hlg)
    lut_pq = write_cube(o / 'make_pq.cube', sdr_to_pq)
    enc10 = ['-c:v', 'hevc_videotoolbox', '-profile:v', 'main10', '-b:v', '40M', '-tag:v', 'hvc1', '-pix_fmt', 'p010le']
    tag = lambda trc: ['-color_primaries', 'bt2020', '-color_trc', trc, '-colorspace', 'bt2020nc', '-color_range', 'tv']
    to2020 = 'scale=3840:2160:flags=lanczos:in_color_matrix=bt709:out_range=pc,format=gbrp16le,lut3d=file={0}:interp=tetrahedral,scale=out_color_matrix=bt2020:out_range=tv,format=p010le,setparams=color_primaries=bt2020:color_trc={trc}:colorspace=bt2020nc:range=tv'
    hlg = o / 'hlg_4k60_rot.mov'
    hlg_flat = o / 'hlg_4k60_flat.mov'
    rep['steps']['make_hlg_4k60'] = sh(['ffmpeg', '-v', 'error', '-y', '-i', ref,
                                        '-vf', 'fps=60,' + to2020.format(lut_hlg, trc='arib-std-b67'), *enc10, *tag('arib-std-b67'), hlg_flat])[0]
    # phone-style rotation: display-matrix metadata only (pixels stay landscape), exactly what an iPhone portrait clip carries
    sh(['ffmpeg', '-v', 'error', '-y', '-display_rotation', '90', '-i', hlg_flat, '-c', 'copy', hlg])
    hlg_flat.unlink()
    # undo the display rotation for the comparison: the engine autorotates, so compare against a rotated reference
    pq = o / 'pq_4k30.mov'
    rep['steps']['make_pq_4k30'] = sh(['ffmpeg', '-v', 'error', '-y', '-i', ref, '-vf', to2020.format(lut_pq, trc='smpte2084'),
                                       *enc10, *tag('smpte2084'), pq])[0]
    vfr = o / 'vfr_1080.mov'
    rep['steps']['make_vfr'] = sh(['ffmpeg', '-v', 'error', '-y', '-i', ref, '-vf',
                                   "select='not(mod(n\\,7))+not(mod(n\\,3))',setpts=N/(24*TB)+0.0013*N*N/TB",
                                   '-fps_mode', 'vfr', '-c:v', 'libx264', '-crf', '14', vfr])[0]
    res = {}
    for f in (hlg, pq, vfr):
        e = probe_media(f)
        vf = video_filter(e)
        dst = o / f'norm_{f.stem}.mp4'
        el, _ = sh(['ffmpeg', '-v', 'error', '-y', '-hwaccel', 'videotoolbox', '-i', f, '-vf', vf, '-c:v', 'h264_videotoolbox',
                    '-b:v', '18M', '-pix_fmt', 'yuv420p', '-r', '30', '-an', dst])
        p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries',
                                       'stream=width,height,r_frame_rate,nb_read_frames,color_transfer,color_primaries,pix_fmt',
                                       '-of', 'json', dst], capture_output=True, text=True).stdout)['streams'][0]
        r = {'probe_in': {k: e.get(k) for k in ('vcodec', 'w', 'h', 'fps', 'rotation', 'orientation', 'hdr', 'color_transfer', 'pix_fmt')},
             'normalise_s': el, 'clip_s': d, 'speed_x_realtime': round(d / el, 2), 'out': p}
        if f is pq:
            r['psnr_vs_sdr_ref_db'] = psnr(dst, ref)
        if f is hlg:
            # portrait source sits on a blurred fill: compare the centre column against the rotated, fitted reference
            rr = o / 'ref_rot_fit.mp4'
            sh(['ffmpeg', '-v', 'error', '-y', '-display_rotation', '90', '-i', ref, '-vf', video_filter(probe_media(ref) | {'display_w': 1080, 'display_h': 1920}),
                '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', '-r', '30', rr])
            crop = 'crop=600:1080:660:0'
            _, err = sh(['ffmpeg', '-hide_banner', '-i', dst, '-i', rr, '-lavfi', f'[0:v]{crop},format=yuv420p[x];[1:v]{crop},format=yuv420p[y];[x][y]psnr', '-f', 'null', '-'])
            r['psnr_centre_vs_rotated_ref_db'] = next((float(l.split('average:')[1].split()[0]) for l in err.splitlines() if 'average:' in l), None)
        res[f.name] = r
    rep['clips'] = res
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', o / 'norm_pq_4k30.mp4', '-frames:v', '1', o / 'check_pq_frame.jpg'])
    sh(['ffmpeg', '-v', 'error', '-y', '-ss', '1', '-i', o / 'norm_hlg_4k60_rot.mp4', '-frames:v', '1', o / 'check_hlg_frame.jpg'])
    (o / 'hdr_selftest.json').write_text(json.dumps(rep, indent=1))
    print(json.dumps({k: {kk: v.get(kk) for kk in ('normalise_s', 'speed_x_realtime', 'psnr_vs_sdr_ref_db', 'psnr_centre_vs_rotated_ref_db')}
                      for k, v in res.items()}))


if __name__ == '__main__':
    main()
