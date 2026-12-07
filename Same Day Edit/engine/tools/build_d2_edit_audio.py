"""Build the corrected NDE D2 soundtrack: five equal 8-bar team blocks from the song's own bars (owner decisions 6-7 Dec 2026).

  python3 tools/build_d2_edit_audio.py <d2_audio.m4a> <d2_local.json> <out.wav> <cutlist.json>

All times in the source are FILE times of the screen-recording extract. Cuts snap to the measured beat grid
(music_analyze.py); each team block is exactly 32 beats. Joins get 12 ms fades (no clicks). No generated audio.
"""
import json, subprocess, sys

src, local_p, out_wav, cut_p = sys.argv[1:5]
B = json.load(open(local_p))['beats_s']


def bi(t):  # nearest beat index
    return min(range(len(B)), key=lambda k: abs(B[k] - t))


def bars_from(t, n):  # n bars from the beat nearest t
    i = bi(t); return (B[i], B[min(i + 4 * n, len(B) - 1)])


# song start: first audio after the screen-recording lead-in
sd = subprocess.run(['ffmpeg', '-v', 'info', '-i', src, '-af', 'silencedetect=n=-45dB:d=0.5', '-f', 'null', '-'],
                    capture_output=True, text=True).stderr
start = 0.0
for line in sd.splitlines():
    if 'silence_end' in line:
        start = float(line.split('silence_end:')[1].split('|')[0]); break
end_src = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True).stdout)

W = bi(135.0)                      # W252F call: first showcase downbeat
FILL = bars_from(B[W + 4 * 6], 4)  # 4-bar Budots instrumental break after the W252F lines (downbeat-aligned)
segs = [('intro..bridge (unchanged)', start, B[W])]
blocks = []


def block(team, parts):
    t0 = sum(b - a for _, a, b in segs)
    for name, a, b in parts:
        segs.append((f'{team}: {name}', a, b))
    t1 = sum(b - a for _, a, b in segs)
    blocks.append({'team': team, 'start_s': round(t0, 3), 'end_s': round(t1, 3), 'dur_s': round(t1 - t0, 3),
                   'beats': 32, 'parts': [n for n, _, _ in parts]})


def fill(nbars):  # take whole bars from the 4-bar break, repeating if needed
    out, left, k = [], nbars, 0
    while left > 0:
        take = min(4, left); a = FILL[0]; b = B[bi(a) + 4 * take]
        out.append((f'fill {take} bar(s)', a, b)); left -= take; k += 1
    return out


block('W252F · Sisiwit', [('call + lines + break (continuous)', B[W], B[W + 32])])
h = bi(155.2); block('Group Hope · Kuratsa Pantomina', [('call + colour line', B[h], B[h + 16])] + fill(4))
f = bi(163.5); block('Group Faith · Itik-Itik', [('call + colour line', B[f], B[f + 12])] + fill(5))
l = bi(169.5); block('Group Love · Dayang Dayang', [('call + colour line', B[l], B[l + 20])] + fill(3))
g = bi(202.3); block('N420F · Singkil (music only)', fill(2) + [('"Gintong pamaypay…" line', B[g], B[g + 8])] + fill(4))
rest = bi(206.8)
segs.append(('rap build, winner, final chorus, birit, outro (unchanged)', B[rest], end_src))

# render: each segment trimmed, 12 ms fades, concatenated
fl, labels = [], []
for i, (_, a, b) in enumerate(segs):
    fl.append(f"[0:a]atrim={a:.4f}:{b:.4f},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={max(0, b - a - 0.012):.4f}:d=0.012[s{i}]")
    labels.append(f'[s{i}]')
fc = ';'.join(fl) + ';' + ''.join(labels) + f'concat=n={len(segs)}:v=0:a=1[out]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-filter_complex', fc, '-map', '[out]', '-ar', '48000', out_wav], check=True)
dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out_wav],
                           capture_output=True, text=True).stdout)
json.dump({'source': src, 'song_start_in_file_s': round(start, 3), 'bpm': 116.2, 'beat_grid': 'music_analyze.py beats_s',
           'removed': ['chorus interruption ~182.0-198.0', 'garbled N420F line ~198.0-202.3', '"En! En!" ~180.5-182.0'],
           'segments': [{'name': n, 'src_from': round(a, 3), 'src_to': round(b, 3)} for n, a, b in segs],
           'team_blocks_output_time': blocks, 'output_duration_s': round(dur, 3)}, open(cut_p, 'w'), indent=1)
print('song start in file', round(start, 2), 's | output', round(dur, 2), 's')
for b in blocks: print(f"  {b['team']:<34} {b['start_s']:7.2f}-{b['end_s']:7.2f}  {b['dur_s']:.2f}s")
