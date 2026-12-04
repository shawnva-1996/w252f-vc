#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""Probe M05/M06 slot transforms at key frames, directly from the
generator functions in make_m05_m06.py (no re-render).

Prints, per slot: centre (cx, cy), scale (M06), alpha, and the
axis-aligned bounding box of the rotated outer frame at that moment,
plus the inner-photo box (frame inset 26 px on each side) — the box a
real photo must fill (opaque, rotated by the slot angle, centred on the
slot centre).

Usage: python3 probe_transforms.py
"""
import math
import os
import sys

# make_m05_m06.py sits beside this script in the staged scripts/ folder.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_m05_m06 as m  # noqa: E402


def bbox(cx, cy, w, h, angle_deg):
    a = math.radians(angle_deg)
    ca, sa = abs(math.cos(a)), abs(math.sin(a))
    bw = w * ca + h * sa
    bh = w * sa + h * ca
    return (round(cx - bw / 2), round(cy - bh / 2),
            round(bw), round(bh))


print("=== M05 (5.0 s, 150 frames) ===")
for s in m.M05_SLOTS:
    print(f"\n{s['id']} settled centre ({s['cx']},{s['cy']}) rot {s['rot']} "
          f"enter {s['enter']} delay {s['delay']}s")
    for t in [s["delay"], s["delay"] + 0.6, 1.75, 3.5, 4.5, 4.97]:
        cx, cy = m.m05_center(s, t)
        a = m.m05_alpha(s, t)
        bx, by, bw, bh = bbox(cx, cy, s["w"], s["h"], s["rot"])
        iw, ih = s["w"] - 52, s["h"] - 52
        print(f"  t={t:4.2f}s f={int(t*30):3d} centre=({cx:7.1f},{cy:6.1f}) "
              f"alpha={a:.2f} frameAABB=({bx},{by},{bw}x{bh}) "
              f"innerPhoto=({round(cx-iw/2)},{round(cy-ih/2)},{iw}x{ih})")

print("\n=== M06 (9.0 s, 270 frames) ===")
for s in m.M06_SLOTS:
    print(f"\n{s['id']} settled centre ({s['cx']},{s['cy']}) rot {s['rot']} "
          f"depth {s['depth']} drift {s['drift']} delay {s['delay']}s")
    for t in [s["delay"], s["delay"] + 0.6, 2.0, 4.0, 5.5, 7.0, 7.5, 8.0, 8.97]:
        cx, cy, sc = m.m06_center_scale(s, t)
        a = m.m06_alpha(s, t)
        w, h = s["w"] * sc, s["h"] * sc
        bx, by, bw, bh = bbox(cx, cy, w, h, s["rot"])
        iw, ih = round(w - 52 * sc), round(h - 52 * sc)
        print(f"  t={t:4.2f}s f={int(t*30):3d} centre=({cx:7.1f},{cy:6.1f}) "
              f"scale={sc:.3f} alpha={a:.2f} frameAABB=({bx},{by},{bw}x{bh}) "
              f"innerPhoto=({round(cx-iw/2)},{round(cy-ih/2)},{iw}x{ih})")
