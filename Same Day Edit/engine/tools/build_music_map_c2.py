"""Build engine/music_maps/c2_iisang_pasko.json: the song-led section map for C2 (Birit Cinematic Take 2).

  python3 tools/build_music_map_c2.py <reference audio> <local.json> <cues_refined.json> <gemini.json> <gemini_excerpts.json>

Every time is in seconds of the REFERENCE audio (the owner's local timing reference). An authorised export of the same
take is aligned to it automatically by `sde music --map` (onset cross-correlation, `align` block below).
The editorial decisions (which cue opens which section) are Claude's, recorded in DECISIONS with their evidence.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

ENG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENG / 'tools'))
import music_analyze as MA  # noqa: E402

FPS = 30


def fr(t):
    return int(round(t * FPS))


# ---- editorial decisions (frame-exact). Evidence: local onset (o), downbeat (db), Gemini lyric (g) -------------------
SEAMS = {  # section start times in the FULL version (reference seconds)
    'S01': 0.0,
    'S02': 18.9,      # S01 title M01 runs 11.9-18.9; title text lands 12.57 on "Sama-sama!" (o 12.562)
    'S03': 43.433,    # groove + refrain "Paskong Pinoy, sama-sama" (o 43.445, beat 43.456)
    'S04': 71.667,    # Budots drop "Hataw! Indak!" (o 71.680, beat 71.686) - team card 1
    'S05': 120.967,   # beat drops out; bridge "Sa bawat kandila" (o 120.976, db 120.981)
    'S06': 193.867,   # dance break after the "lahat" belt (beat 193.873)
}
END_FULL = 269.4      # last sound decays to silence at 269.37
CUT_STANDARD = (206.098, 206.098 + 392 / FPS)   # 8 bars out of the dance break: downbeat 206.098 -> downbeat 219.166
LAYOUT = {
    'S01': {'title_text_at_s': 12.567},
    'S03': {'burst_at_s': [47.392, 58.003]},        # strongest refrain accents (o 0.59 / 0.62)
    'S04': {'team_block_frames': 247,                # 5 equal blocks of 8.233 s: cards at 71.667, 79.900 (main
            'card_times_s': [71.667, 79.9, 88.133, 96.367, 104.6],  # Budots drop o 79.923), 88.133, 96.367, 104.6
            'awarding_from_s': 112.833},             # "Hindi sa dami ng regalo / kundi sa mga taong kasama" (g 113.6)
    'S05': {'worship_until_s': 149.281, 'gallery_end_s': 193.867},  # bridge -> finale "Ito ang Pasko" (o 149.281)
    'S06': {'photo_wall_from_s': 243.967,            # after the choir lift (o 241.975)
            'hero_group_photo_from_s': 249.167,      # final birit belt (db 249.173, Gemini "belting 249-259")
            'closing_title_from_s': 259.1,           # beat stops; piano/chimes/gongs resolution (o 259.135)
            'big_hit_s': 235.59},                    # biggest accent in the song (+9.8 dB)
}


def main():
    ref, local_p, cues_p, gem_p, exc_p = sys.argv[1:6]
    local = json.loads(Path(local_p).read_text())
    cr = json.loads(Path(cues_p).read_text())
    gem = json.loads(Path(gem_p).read_text())['results'].get('gemini-4-hydrogen', {})
    sha = hashlib.sha256(Path(ref).read_bytes()).hexdigest()
    # alignment fingerprint: 50 Hz onset envelope, 40-100 s (refrain + Budots: dense, unambiguous onsets)
    x = MA.load(ref)
    mag = MA.stft_mag(x)
    B, _ = MA.band_matrix()
    bands = np.log1p(10 * mag @ B.T)
    flux = np.maximum(np.diff(bands, axis=0, prepend=bands[:1]), 0).sum(1)
    t_env = np.arange(len(flux)) / MA.FPS + MA.NFFT / 2 / MA.SR
    grid = np.arange(40, 100, 0.02)
    env = np.interp(grid, t_env, flux)
    env = (env - env.mean()) / (env.std() + 1e-9)

    ids = list(SEAMS)

    def sections(seams, end):
        out = {}
        for i, s in enumerate(ids):
            a = fr(seams[s])
            b = fr(seams[ids[i + 1]]) if i + 1 < len(ids) else fr(end)
            out[s] = {'start_frame': a, 'frames': b - a}
        return out

    full = sections(SEAMS, END_FULL)
    cutf = fr(CUT_STANDARD[1]) - fr(CUT_STANDARD[0])
    std = json.loads(json.dumps(full))
    std['S06']['frames'] -= cutf
    versions = {
        'full': {'segments_s': [[0.0, END_FULL]], 'sections': full,
                 'total_frames': sum(v['frames'] for v in full.values())},
        'standard': {'segments_s': [[0.0, round(CUT_STANDARD[0], 4)], [round(CUT_STANDARD[1], 4), END_FULL]],
                     'sections': std, 'total_frames': sum(v['frames'] for v in std.values()),
                     'edit_note': 'S06 dance break shortened by 8 bars (downbeat 206.098 -> downbeat 219.165), 20 ms crossfade'},
    }
    cues = [{'name': n, 't': v['onset'], 'beat': v['beat'], 'onset_strength': v['onset_strength']}
            for n, v in cr['cues'].items()]
    m = {
        'schema': 'sde-song-map/1',
        'song': 'Iisang Pasko, Iisang Pamilya - C2 Birit Cinematic Take 2',
        'suno_id': '6ef1d0e1-b028-4fea-83d2-b6f2c68a8d36',
        'reference': {'sha256': sha, 'duration_s': round(len(x) / MA.SR, 3), 'content_end_s': 269.37,
                      'kind': 'owner local system-audio recording of the Suno playback. Timing reference ONLY: '
                              'not an authorised export; never approve this file for screening.'},
        'fps': FPS,
        'tempo': {'feel': 'four-on-the-floor Budots groove with half-time sung sections; rubato intro 0-~40 s',
                  'bpm_range': [143.5, 147.3], 'drift': 'slow drift 143.5 -> 147.3 (~200 s) -> 145.6; grid = beats_s',
                  'loudness_lufs': -13.6, 'true_peak_dbfs': -0.8},
        'beats_s': cr['beats'],
        'cues': cues,
        'structure': [  # Claude's reconciled map (Gemini-4-hydrogen x2 + local evidence; flash rejected)
            {'from': 0.0, 'to': 43.433, 'label': 'intro', 'desc': 'gong, bamboo flute, chimes, acoustic guitar; female call "Halina, halina / Sama-sama!" then sung lines, rubato'},
            {'from': 43.433, 'to': 71.667, 'label': 'refrain', 'desc': 'pop-dance groove enters; "Paskong Pinoy, sama-sama ... Pag-ibig ni Kristo, ating pag-asa" (belt "pag-asa" ~67-71)'},
            {'from': 71.667, 'to': 93.3, 'label': 'budots_drop', 'desc': '"Hataw! Indak! Sama-sama!" shout 71.7; main Budots drop 79.9 (bass +, accent +4.8 dB)'},
            {'from': 93.3, 'to': 120.967, 'label': 'rap', 'desc': 'male Tagalog rap over Budots beat, 8 lines 93.3-120.5'},
            {'from': 120.967, 'to': 149.281, 'label': 'bridge', 'desc': 'beat out, piano/pads; "Sa bawat kandila ... Salamat, Hesus ... Pasko\'y makulay" (belt "makulay" 144.5-148.5, beat stops 145-148.5 riser)'},
            {'from': 149.281, 'to': 193.867, 'label': 'birit_finale_lyrics', 'desc': 'choir + female lead "Ito ang Pasko ... iisang pamilya ... Merry Christmas (181.2, beat stops) sa ating lahat" belts "buhay" 166.2-168.3, "lahat" 187.5-192'},
            {'from': 193.867, 'to': 220.0, 'label': 'dance_break', 'desc': 'Budots dance break, choir chants "oh oh" 194.5-207, synth 207-219'},
            {'from': 220.0, 'to': 229.0, 'label': 'breakdown', 'desc': 'drums out; strings then gongs + flute (gong accent 223.28)'},
            {'from': 229.0, 'to': 249.167, 'label': 'final_build', 'desc': 'drums return 229, accent 232.1, BIGGEST HIT 235.59 (+9.8 dB), choir lift 242'},
            {'from': 249.167, 'to': 259.1, 'label': 'final_birit', 'desc': 'wordless female belt over full band - strongest birit moment'},
            {'from': 259.1, 'to': 269.4, 'label': 'resolution', 'desc': 'beat stops; piano, chimes, gongs decay naturally to silence 269.37'},
        ],
        'lyrics': gem.get('lyrics', []),
        'lyrics_source': 'gemini-4-hydrogen full listen, finale lines re-confirmed by a second targeted listen (+/-0.5 s); '
                         'gemini-3.8-flash rejected (timestamps beyond the file). Confirm by ear.',
        'sustained_high_notes': [{'start': 144.5, 'end': 148.5, 'word': 'makulay'}, {'start': 166.2, 'end': 168.3, 'word': 'buhay'},
                                 {'start': 187.5, 'end': 192.0, 'word': 'lahat'}, {'start': 249.17, 'end': 259.1, 'word': '(wordless belt)'}],
        'layout': LAYOUT,
        'versions': versions,
        'default_version': 'full',
        'align': {'env_hz': 50, 'from_s': 40.0, 'env': [round(float(v), 2) for v in env]},
    }
    out = ENG / 'music_maps' / 'c2_iisang_pasko.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(m, indent=1))
    print(json.dumps({k: (v['total_frames'], round(v['total_frames'] / FPS, 2)) for k, v in versions.items()}))


if __name__ == '__main__':
    main()
