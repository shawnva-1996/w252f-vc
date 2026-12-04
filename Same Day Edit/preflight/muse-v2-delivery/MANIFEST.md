# W252F SDE — Muse V2 Delivery Manifest

**Package:** Paskong Pinoy Remix Same-Day Edit, Master Mission V2 consolidation
**Date:** 5 Dec 2026 · **Event:** Sun 6 Dec 2026, Suntec Room 606A&B
**Branch:** `planning/sde-2026-12-06` · **Target path:** `Same Day Edit/preflight/muse-v2-delivery/`

Every file below was staged for GitHub (specs + code only — no media, no private
source index, no API keys, no private file URLs). Byte counts and SHA-256 are of
the staged copies. This MANIFEST.md lists every other staged file; its own hash
is excluded by construction (a manifest cannot contain its own hash).

**Staged files (excluding this manifest): 26 · Total bytes: 396,589**

| File | Bytes | SHA-256 |
|---|---|---|
| `animations/AUDIT_NOTES.md` | 8,015 | `24c9449480dd50daa5f6c08b24e61dcd4882d882a069977f50d80538ba99ce4b` |
| `animations/DEFICIENCY_REVIEW.md` | 10,442 | `9e6d8bc027d093dcf3eac42a8954e785e29e134fddeaf9115fe3b583a160acac` |
| `animations/EDITABLE_PARAMETERS.md` | 9,540 | `a04e0e904435242e51b0aab60316e31bcaeb2576095e7abc4430b7493fb87f21` |
| `animations/PHASE2_NOTES.md` | 11,623 | `c003ae3a32490b99e2d93df9543bd1e82dc172708b420f682dd8b538678bdd30` |
| `animations/SOURCE_INVENTORY.md` | 6,724 | `a79f31f0c785e1a642300e294b31d7893a1dac2dea87afef8d560f219326979c` |
| `animations/TRANSFORMS_AND_MASKS.md` | 16,475 | `0633201bd1a30386cb76671b144e3fea7ff9edd52206ad16df711ebcb8f26ee2` |
| `animations/VERIFIED_ASSET_MANIFEST.md` | 18,821 | `00118c3708f24ad84a3b096f955bedd73ef80fea3d2afabb715742b55ed486e6` |
| `compositions/COMPOSITIONS.md` | 18,723 | `cb1c6c9138b572d29621263a30a8c303e3e52f30bbf1b05b1511450fa3ac4bd0` |
| `compositions/MODULAR_COMPOSITIONS.md` | 26,554 | `158216cf7bbb8d72e099fcc238d77aac32e3690992eb418a7653650fbf04c64f` |
| `compositions/PROOF_NOTES.md` | 11,804 | `f83994e6aba74c2cde81d96223abdbacf582334c9b77bef9d3d8ff2c013c9f5c` |
| `compositions/QC_REPORT.md` | 7,890 | `2c4f73f56e33f38900c0005b7d3ba560152d41a1e54e94cb416730fdfb831beb` |
| `delivery/INTEGRATION_GUIDE.md` | 24,644 | `51aaf7f7ad208f3fe2c22e08df357c102ebca5bddaaff92e24146b2e050b8101` |
| `delivery/LESSONS_LEARNED.md` | 11,010 | `42667b1a3106f5a547f22942c1af54fbc731eaec61449bebc25bdc14baff7d2d` |
| `delivery/QC_REPORT_CONSOLIDATED.md` | 19,773 | `72fb245bbb65a198e1ff9f353eba85b5812e07b73105233355ab74caf2231d3e` |
| `library/LIBRARY_NOTES.md` | 7,436 | `716af4797b965d3a0d79368903a62f5b6e8fbb8548cce882c6988f73c0bcbf84` |
| `library/REFERENCE_LIBRARY_INDEX.md` | 56,375 | `d521c929c6de1e5f9cadb3527d94d2ee2f165805fef45205978e6509c54b1a7b` |
| `library/calibration_filled.csv` | 55,767 | `27084d42cc627f337780940608c62fd44317a0a2cd482d16467b8f4204cf73fd` |
| `scripts/build_endcard.py` | 9,727 | `510e4111ae6e056d7b4d10d15def84aca719e8a89d5f11fa76e7cd6e85fb0d52` |
| `scripts/build_overlays.py` | 6,334 | `603b374f598bf5609a03d0758824ca39299e733f355934e16e1218f00652390b` |
| `scripts/build_plates.py` | 9,549 | `e3e0e4d23f175931c587e348e5ab49ad39cfc97397897c00b2b087264a402eb7` |
| `scripts/make_assets.py` | 20,070 | `28e0589f23cbe6c9e37ac41bdd073be8086e35692f41dce717f77817de3b876e` |
| `scripts/make_m05_m06.py` | 15,871 | `b88a269e6134b86c03fafecd45a232699eacab63dcbf6efdbee7a3b108b4fb9e` |
| `scripts/probe_transforms.py` | 2,767 | `3d34b0ab7b5cc4c7866af0f049e6b57b2b5e5db00fd89f14c1653dc094ab206c` |
| `scripts/qc.py` | 4,980 | `c9afbab537cef1636980b3d4760823ac665d27422cfec893b865eebd8d065f97` |
| `scripts/rotate_m06_cards.py` | 1,684 | `b23a7971155541732d12e5ce7bd6a4c9113f8c413cb78a06570767a6adb8af36` |
| `scripts/verify_slots.py` | 3,991 | `4b4045e0c01e7108cb89d041075d8dd775ca483bd62e85cc23567475ce77d1b0` |

## Staging notes (what changed vs the working copies)

- **Path sanitization:** every home-directory workspace path reference in the staged docs
  was rewritten to a relative local-workspace path (`w252f-sde/`,
  `w252f-sde-audit/`, `w252f-sde-proof/`, `w252f-sde-phase2/`), except
  references to files that live in the repo, which were rewritten to their repo
  path (`Same Day Edit/preflight/`, `Same Day Edit/SDE_ASSET_MANIFEST.md`).
  No absolute home path, no tilde-home path, no email, no phone/NRIC pattern, no
  API key/token/secret survives in any staged file (grep-verified 5 Dec).
- **Drive IDs in this package:** only the motion-asset folder ID
  (`1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A`) and its 8 MP4 + 8 PNG file IDs,
  which are already public in the repo's committed `SDE_ASSET_MANIFEST.md`;
  and the event-footage folder ID (`1IsiMbLofDYOiSCPv5ChVlF25DsPzY3kR`),
  included in `delivery/INTEGRATION_GUIDE.md` per the parent agent's explicit
  instruction (folder ID only — no file URLs, no attendee media). If the owner
  wants that ID removed from the public repo, it is one line in the guide.
- **Scripts made portable:** `build_plates.py`, `build_overlays.py`,
  `rotate_m06_cards.py`, `qc.py`, `probe_transforms.py` had hardcoded
  home-directory workspace paths; they now resolve via `SDE_ASSETS` / `SDE_OVERLAY` /
  `SDE_PROOF` environment variables with defaults relative to the script's own
  directory (see `delivery/INTEGRATION_GUIDE.md` §2.3). `verify_slots.py`
  had one home path in its docstring only — rewritten as text. All 9 staged
  scripts pass `python3 -m py_compile`.
- **Byte-identical copies:** `make_assets.py`, `make_m05_m06.py` (SHA-256 matches
  `animations/SOURCE_INVENTORY.md` exactly) and `build_endcard.py` were copied
  byte-for-byte (they already used relative paths; a text-mode copy had
  converted CRLF line endings, so binary copy was used instead).
- **Not staged:** any MP4/PNG media (plates, proof, endcard files, library
  windows, contact sheets, overlay PNGs, layers, `bokeh_base.mp4`), the
  private source index (`SOURCE_INDEX_PRIVATE.md`), `__pycache__/`, and the
  phase-2 source bundle's reference copies (`QC_NOTES_ORIGINAL.md`,
  `SDE_ASSET_MANIFEST_ORIGINAL.md` — superseded by the verified manifest).
  The delivery media upload list is in `DRIVE_UPLOAD_MANIFEST.md`, kept in the
  push folder outside the staged tree (not for GitHub).
- **Sanitization check record:** grep for Drive URLs, 25+-character
  tokens, absolute home paths, tilde-home paths, email patterns, and
  credential words across all 22 candidate files + 4 new docs, 5 Dec 2026.
  Findings: no keys,
  no emails, no phone/NRIC patterns, no private Drive URLs, no personal names
  in the CSV (0 hits for celebrant/director names; Pexels author names are
  public stock attribution). Only fix applied: the path rewrites above.

## How to verify after the push

```bash
# from a fresh clone at the pushed commit:
cd w252f-vc && git checkout planning/sde-2026-12-06
cd 'Same Day Edit/preflight/muse-v2-delivery'
python3 - <<'EOF'
import hashlib, os
for line in open('MANIFEST.md'):
    if line.startswith('| `') and 'SHA-256' not in line:
        parts = [p.strip().strip('`') for p in line.strip().strip('|').split('|')]
        rel, expect = parts[0], parts[2]
        got = hashlib.sha256(open(rel, 'rb').read()).hexdigest()
        assert got == expect, f'HASH MISMATCH: {rel}'
print('all staged hashes match MANIFEST.md')
EOF
```
