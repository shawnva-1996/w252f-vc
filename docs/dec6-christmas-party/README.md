# 6 December Christmas Party — Praise & Worship set

Set list for the W252F Christmas Party, 6 December 2026. Praise 1: Ang Pasko Ay Sumapit + Pasko Na Naman.
Praise 2: Sumigaw Sa Galak (Emerson). Worship: Goodness of God (Ana, English AND Tagalog) + Silent Night (candle light).
Musicians: Keyboard Mischie; Guitar Willie & Viks; Cajon Rex.

## The set (6 entries, in order)

1. Ang Pasko Ay Sumapit (praise)
2. Pasko Na Naman (praise)
3. Sumigaw Sa Galak (praise)
4. Goodness of God — English (worship, built-in `sot-035`, nothing added)
5. Kabutihan ng Diyos — Goodness of God in Tagalog (worship, NEW)
6. Silent Night (worship)

Ordering note: the owner asked for BOTH English and Tagalog Goodness of God, so the set sings them back to back
(English first, then Tagalog). Flag if the team would rather split them.

## New songs added

| Song | ID | Cat | Key | Langs |
|---|---|---|---|---|
| Ang Pasko Ay Sumapit | `ang-pasko-ay-sumapit` | praise | Am | Tagalog |
| Pasko Na Naman | `pasko-na-naman` | praise | G | Tagalog |
| Sumigaw Sa Galak | `sumigaw-sa-galak` | praise | G | Tagalog |
| Silent Night | `silent-night` | worship | C | English |
| Kabutihan ng Diyos | `kabutihan-ng-diyos` | worship | G | Tagalog |

Keys were found online (sources in each song file); nothing was guessed. Where sources disagree, the file notes
the variants and the musicians confirm. Goodness of God English keeps the library's blank key (`sot-035` untouched).

## CCLI

- Ang Pasko Ay Sumapit — public domain. Silent Night — public domain. Goodness of God / Kabutihan ng Diyos — CCLI 7117726.
- Pasko Na Naman — NOT VERIFIED (no CCLI number found; EasySong lists it with an empty CCLI code field).
- Sumigaw Sa Galak — NOT VERIFIED (no CCLI number found; © 1997 Musikatha Ministries Foundation).
- Confirm coverage with the CCLI licence admin before projecting those two.

## Verse 2 wording — Kabutihan ng Diyos

Sources disagree. The import uses "Siyang gabay sa kasakitan / Nariyan Ka sa gitna ng kadiliman"
(El Shaddai Ottawa PDF + Scribd "Worship Chords and Lyrics Collection", and the wording that matches the English
original: "through the fire" → kasakitan, "darkest night" → kadiliman). The research file followed timetoworship.net
("Siyang gabay sa kadiliman / Nariyan Ka sa gitna ng kaguluhan"). **Ana must confirm which wording the team sings.**

## Transposition

Already in the app — no new code was needed. The song sheet view (`#/sheet/<id>`, "Song sheets" on the home screen)
has a Key picker that transposes all chords (and the Nashville-numbers view) plus a capo hint; the engine is
`js/chords.js` (`transposeChord`, `semitones`, `capoHint`). One gap: the picker only shows when the song has a known
key — `sot-035` (Goodness of God, English) has a blank key in the library, so its picker appears only after chords
are found for it in the app ("Find the chords online"). The five new songs all carry keys, so their pickers show.

## How this was imported

- `scripts/import-dec6-songs.mjs` — one-off Admin SDK script. `--dry-run` validates and prints everything without
  touching the database; live runs need `FIREBASE_SERVICE_ACCOUNT` in the environment (Vercel setting, never committed).
  It resolves the admin (`slides@w252f.com`) at runtime and writes songs + set with `ownerUid` = admin uid.
- `data/songs.json` — the 5 new songs appended as built-ins (the first 171 records are byte-identical to before),
  so the repo stays the full source of truth. `sot-035` was not changed.
- Sets are per-owner: only the admin and the set's owner can read them. This set is owned by the admin account, so
  whoever runs the slides on Dec 6 must be signed in as `slides@w252f.com` (or the set must be re-created under their
  account). Venue/connection/language assumed: Suntec / cable / both — correct if the party is elsewhere.

## Files

- Lyric files: one per song in this folder (English Goodness of God is a reference copy of `sot-035`).
- Import script: `scripts/import-dec6-songs.mjs`. Built-in library: `data/songs.json`.
