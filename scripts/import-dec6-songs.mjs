// One-off import for the 6 December Christmas Party set (W252F).
//
// What it does, in order: (1) writes the 5 new songs to Firestore
// `w252f_songs` with explicit slug IDs and ownerUid = the admin account
// (slides@w252f.com, resolved at runtime); (2) creates the set
// "6 December Christmas Party" in `w252f_sets` with the 6 songs in order
// (Goodness of God in English uses the built-in sot-035 — nothing is added
// for it). Slides are built with the same shapes as js/songs.js buildSlides.
//
// Usage (from the repo root):
//   node scripts/import-dec6-songs.mjs --dry-run     # validate + print what
//                                                    # would be written. No keys needed.
//   node scripts/import-dec6-songs.mjs               # live: songs, then the set
//   node scripts/import-dec6-songs.mjs --songs-only  # live: songs only
//   node scripts/import-dec6-songs.mjs --set-only    # live: set only (songs must exist)
//   node scripts/import-dec6-songs.mjs --force       # live: overwrite song docs if present
//
// Live runs need FIREBASE_SERVICE_ACCOUNT in the environment (the service
// account JSON, as set in Vercel settings). It is read from the environment
// only, never written to disk, never committed, never printed.
// Keys: Am (Ang Pasko Ay Sumapit), G (Pasko Na Naman), G (Sumigaw Sa Galak),
// C (Silent Night), G (Kabutihan ng Diyos) — see docs/dec6-christmas-party/
// README.md for the sources. Kabutihan ng Diyos Verse 2 uses the
// kasakitan/kadiliman wording (two sources + matches the English original);
// Ana still has to confirm it.

import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const ADMIN_EMAIL = 'slides@w252f.com';
const SONGS_COLLECTION = 'w252f_songs';
const SETS_COLLECTION = 'w252f_sets';

export const SONGS = [
  {
    "id": "ang-pasko-ay-sumapit",
    "title": "Ang Pasko Ay Sumapit",
    "artist": "",
    "cat": "praise",
    "key": "Am",
    "langs": [
      "Tagalog"
    ],
    "aka": [],
    "sections": [
      {
        "id": "verse-1",
        "label": "Verse 1",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Ang Pasko ay sumapit",
              "Tayo ay mangagsi-awit"
            ],
            "zh": []
          },
          {
            "en": [
              "Ng magagandang himig",
              "Dahil sa ang Diyos ay pag-ibig."
            ],
            "zh": []
          },
          {
            "en": [
              "Nang si Kristo'y isilang",
              "May tatlong haring nagsidalaw"
            ],
            "zh": []
          },
          {
            "en": [
              "At ang bawa't isa ay nagsipaghandog",
              "Ng tanging alay."
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "chorus",
        "label": "Chorus",
        "type": "chorus",
        "slides": [
          {
            "en": [
              "Bagong Taon ay magbagong-buhay",
              "Nang lumigaya ang ating bayan"
            ],
            "zh": []
          },
          {
            "en": [
              "Tayo'y magsikap upang makamtan",
              "Natin ang kasaganahan."
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "verse-2",
        "label": "Verse 2",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Tayo'y mangagsi-awit",
              "Habang ang mundo'y tahimik"
            ],
            "zh": []
          },
          {
            "en": [
              "Ang araw ay sumapit",
              "Ng sanggol na dulot ng langit"
            ],
            "zh": []
          },
          {
            "en": [
              "Tayo ay magmahalan",
              "Ating sundin ang gintong aral"
            ],
            "zh": []
          },
          {
            "en": [
              "At magbuhat ngayon",
              "Kahit hindi Pasko ay magbigayan!"
            ],
            "zh": []
          }
        ]
      }
    ],
    "flow": [
      "title",
      "verse-1",
      "chorus",
      "verse-2",
      "chorus",
      "blank"
    ],
    "ref": "https://philnews.ph/2020/01/25/ang-pasko-ay-sumapit-lyrics-filipino-christmas-song/"
  },
  {
    "id": "pasko-na-naman",
    "title": "Pasko Na Naman",
    "artist": "",
    "cat": "praise",
    "key": "G",
    "langs": [
      "Tagalog"
    ],
    "aka": [],
    "sections": [
      {
        "id": "verse-1",
        "label": "Verse 1",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Pasko na naman, oh, kay tulin ng araw",
              "Paskong nagdaan, tila ba kung kailan lang"
            ],
            "zh": []
          },
          {
            "en": [
              "Ngayon ay Pasko, dapat pasalamatan",
              "Ngayon ay Pasko, tayo ay mag-awitan"
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "chorus",
        "label": "Chorus",
        "type": "chorus",
        "slides": [
          {
            "en": [
              "Pasko, Pasko, Pasko na namang muli",
              "Tanging araw nating pinakamimithi"
            ],
            "zh": []
          },
          {
            "en": [
              "Pasko, Pasko, Pasko na namang muli",
              "Ang pag-ibig naghahari"
            ],
            "zh": []
          }
        ]
      }
    ],
    "flow": [
      "title",
      "verse-1",
      "chorus",
      "verse-1",
      "chorus",
      "blank"
    ],
    "ref": "https://www.shazam.com/song/1458348852/pasko-na-naman"
  },
  {
    "id": "sumigaw-sa-galak",
    "title": "Sumigaw Sa Galak",
    "artist": "Musikatha",
    "cat": "praise",
    "key": "G",
    "langs": [
      "Tagalog"
    ],
    "aka": [],
    "sections": [
      {
        "id": "chorus",
        "label": "Chorus",
        "type": "chorus",
        "slides": [
          {
            "en": [
              "Sumigaw sa galak",
              "Ang lahat ng nilalang"
            ],
            "zh": []
          },
          {
            "en": [
              "Purihin ang Diyos",
              "Nang may kagalakan"
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "verse",
        "label": "Verse",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Wagas na papuri",
              "Sa Kanya ay ibigay"
            ],
            "zh": []
          },
          {
            "en": [
              "Purihin Siya",
              "Awitan Siya"
            ],
            "zh": []
          },
          {
            "en": [
              "Luwalhatiin Siya"
            ],
            "zh": []
          }
        ]
      }
    ],
    "flow": [
      "title",
      "chorus",
      "chorus",
      "verse",
      "chorus",
      "verse",
      "verse",
      "chorus",
      "chorus",
      "blank"
    ],
    "ref": "https://thedisciplers.com/sumigaw-sa-galak-with-chords-and-lyrics/"
  },
  {
    "id": "silent-night",
    "title": "Silent Night",
    "artist": "",
    "cat": "worship",
    "key": "C",
    "langs": [
      "English"
    ],
    "aka": [],
    "sections": [
      {
        "id": "verse-1",
        "label": "Verse 1",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Silent night, holy night,",
              "All is calm, all is bright"
            ],
            "zh": []
          },
          {
            "en": [
              "Round yon virgin mother and child!",
              "Holy Infant so tender and mild,"
            ],
            "zh": []
          },
          {
            "en": [
              "Sleep in heavenly peace,",
              "Sleep in heavenly peace."
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "verse-2",
        "label": "Verse 2",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Silent night, holy night,",
              "Darkness flies, all is light;"
            ],
            "zh": []
          },
          {
            "en": [
              "Shepherds hear the angels sing,",
              "\"Alleluia! hail the King!"
            ],
            "zh": []
          },
          {
            "en": [
              "Christ the Savior is born,",
              "Christ the Savior is born.\""
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "verse-3",
        "label": "Verse 3",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Silent night, holy night,",
              "Son of God, love's pure light"
            ],
            "zh": []
          },
          {
            "en": [
              "Radiant beams from Thy holy face,",
              "With the dawn of redeeming grace,"
            ],
            "zh": []
          },
          {
            "en": [
              "Jesus, Lord, at Thy birth,",
              "Jesus, Lord, at Thy birth."
            ],
            "zh": []
          }
        ]
      }
    ],
    "flow": [
      "title",
      "verse-1",
      "verse-2",
      "verse-3",
      "blank"
    ],
    "ref": "https://hymnary.org/text/silent_night_holy_night_all_is_calm_all?extended=false"
  },
  {
    "id": "kabutihan-ng-diyos",
    "title": "Kabutihan ng Diyos",
    "artist": "Bethel Music",
    "cat": "worship",
    "key": "G",
    "langs": [
      "Tagalog"
    ],
    "aka": [
      "Goodness of God (Tagalog)"
    ],
    "sections": [
      {
        "id": "verse-1",
        "label": "Verse 1",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Mahal kita",
              "Walang hanggan ang iyong biyaya"
            ],
            "zh": []
          },
          {
            "en": [
              "Buong buhay hawak Mo sa 'Yong kamay",
              "Mula sa aking pagmulat"
            ],
            "zh": []
          },
          {
            "en": [
              "Hanggang sa paghimbing",
              "Aawitin ko ang kabutihan ng Diyos"
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "chorus",
        "label": "Chorus",
        "type": "chorus",
        "slides": [
          {
            "en": [
              "Ika'y tapat sa habang buhay",
              "Ika'y mabuti magpakailanman"
            ],
            "zh": []
          },
          {
            "en": [
              "Hangga't ako ay nabubuhay",
              "Aawitin ko ang kabutihan ng Diyos"
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "verse-2",
        "label": "Verse 2",
        "type": "verse",
        "slides": [
          {
            "en": [
              "Ang tinig Mo",
              "Siyang gabay sa kasakitan"
            ],
            "zh": []
          },
          {
            "en": [
              "Nariyan Ka sa gitna ng kadiliman",
              "Ika'y aking kaibigan"
            ],
            "zh": []
          },
          {
            "en": [
              "O Diyos aking Ama",
              "At ako'y buhay sa kabutihan ng Diyos"
            ],
            "zh": []
          }
        ]
      },
      {
        "id": "bridge",
        "label": "Bridge",
        "type": "bridge",
        "slides": [
          {
            "en": [
              "Kailanma'y di magbabago ang kabutihan Mo",
              "Kailanma'y di magbabago ang kabutihan Mo"
            ],
            "zh": []
          },
          {
            "en": [
              "Buong buhay ko'y iaalay ko",
              "Lahat para sa 'Yo"
            ],
            "zh": []
          },
          {
            "en": [
              "Kailanma'y di magbabago ang kabutihan Mo"
            ],
            "zh": []
          }
        ]
      }
    ],
    "flow": [
      "title",
      "verse-1",
      "chorus",
      "verse-2",
      "chorus",
      "bridge",
      "chorus",
      "blank"
    ],
    "ref": "https://www.timetoworship.net/wp-content/uploads/2024/11/Goodness-Of-God-Tagalog-Version.pdf"
  }
];

export const SET = {
  name: '6 December Christmas Party',
  place: 'suntec',
  connection: 'cable',
  lang: 'both',
  bg: { type: 'gradient', id: 'forest' },
  order: [
  {
    "id": "ang-pasko-ay-sumapit",
    "cat": "praise"
  },
  {
    "id": "pasko-na-naman",
    "cat": "praise"
  },
  {
    "id": "sumigaw-sa-galak",
    "cat": "praise"
  },
  {
    "id": "sot-035",
    "cat": "worship"
  },
  {
    "id": "kabutihan-ng-diyos",
    "cat": "worship"
  },
  {
    "id": "silent-night",
    "cat": "worship"
  }
],
};

// --- buildSlides: port of js/songs.js buildSlides (same slide shapes) ---
export function buildSlides(song, flow, songIndex = 0) {
  const out = [];
  let n = 0;
  const id = () => `${songIndex}-${n++}-${Math.random().toString(36).slice(2, 6)}`;
  for (const step of flow) {
    if (step === 'title') out.push({ id: id(), song: songIndex, label: 'Song title', kind: 'title', title: song.title, artist: song.artist || '' });
    else if (step === 'blank') out.push({ id: id(), song: songIndex, label: 'Blank', kind: 'blank' });
    else {
      const sec = song.sections.find(s => s.id === step);
      if (!sec) continue;
      if (!sec.slides.some(sl => sl.en?.length || sl.zh?.length)) { out.push({ id: id(), song: songIndex, label: sec.label, kind: 'blank' }); continue; }
      for (const sl of sec.slides) out.push({ id: id(), song: songIndex, label: sec.label, kind: 'lyric', en: [...(sl.en || [])], zh: [...(sl.zh || [])] });
    }
  }
  return out;
}

function validateSongs() {
  const errors = [];
  const seen = new Set();
  for (const s of SONGS) {
    if (!/^[a-z0-9-]+$/.test(s.id)) errors.push(`${s.id}: id is not a slug`);
    if (seen.has(s.id)) errors.push(`${s.id}: duplicate id`);
    seen.add(s.id);
    for (const f of ['title', 'cat', 'key', 'sections', 'flow']) if (!s[f]?.length && s[f] !== '') errors.push(`${s.id}: missing ${f}`);
    if (!['praise', 'worship'].includes(s.cat)) errors.push(`${s.id}: bad cat ${s.cat}`);
    const ids = new Set(s.sections.map(x => x.id));
    for (const step of s.flow) if (step !== 'title' && step !== 'blank' && !ids.has(step)) errors.push(`${s.id}: flow step ${step} has no section`);
    for (const sec of s.sections) for (const sl of sec.slides) {
      if ((sl.en || []).length > 2 || (sl.zh || []).length > 2) errors.push(`${s.id}/${sec.id}: slide has more than 2 lines`);
    }
  }
  return errors;
}

const HERE = dirname(fileURLToPath(import.meta.url));
function getBuiltIn(id) {
  const lib = JSON.parse(readFileSync(join(HERE, '..', 'data', 'songs.json'), 'utf8'));
  return lib.find(s => s.id === id) || null;
}

function songDoc(s, ownerUid) {
  // Same shape the app's saveSong() writes (ref stays in the built-in file only).
  const { ref, ...rest } = s;
  return { ...rest, ownerUid, updatedAt: null /* set to serverTimestamp in live mode */ };
}

function dryRun() {
  const errors = validateSongs();
  if (errors.length) { console.error('VALIDATION FAILED'); for (const e of errors) console.error(' -', e); process.exit(1); }
  console.log(`dry run: ${SONGS.length} songs validate OK, no writes made.`);
  for (const s of SONGS) {
    const lines = s.sections.reduce((n, sec) => n + sec.slides.reduce((m, sl) => m + (sl.en || []).length, 0), 0);
    console.log(` - ${s.id}: ${s.title} [${s.cat}, key ${s.key}, ${s.langs.join('+')}] ${s.sections.length} sections, ${lines} lines, flow ${s.flow.join(' > ')}`);
  }
  const byId = Object.fromEntries(SONGS.map(s => [s.id, s]));
  const setSongs = [];
  let totalSlides = 0;
  for (const [i, entry] of SET.order.entries()) {
    const song = byId[entry.id] || getBuiltIn(entry.id);
    if (!song) { console.error(`SET ERROR: ${entry.id} not found`); process.exit(1); }
    const slides = buildSlides(song, song.flow, i);
    totalSlides += slides.length;
    setSongs.push({ id: song.id, title: song.title, artist: song.artist || '', cat: entry.cat, flow: song.flow });
    console.log(` - set[${i}] ${song.title} (${entry.cat}): ${slides.length} slides`);
  }
  console.log(`set "${SET.name}": ${setSongs.length} songs, ${totalSlides} slides, place ${SET.place}, connection ${SET.connection}, lang ${SET.lang}`);
  console.log('dry run OK — nothing was written. Run without --dry-run to go live.');
}

async function live(opts) {
  const errors = validateSongs();
  if (errors.length) { console.error('VALIDATION FAILED'); for (const e of errors) console.error(' -', e); process.exit(1); }
  const raw = process.env.FIREBASE_SERVICE_ACCOUNT;
  if (!raw) { console.error('Missing FIREBASE_SERVICE_ACCOUNT in the environment (the service account JSON from Vercel settings). Nothing was written.'); process.exit(1); }
  const { initializeApp, getApps, cert } = await import('firebase-admin/app');
  const { getAuth } = await import('firebase-admin/auth');
  const { getFirestore, FieldValue } = await import('firebase-admin/firestore');
  if (!getApps().length) initializeApp({ credential: cert(JSON.parse(raw)) });
  const adminAuth = getAuth();
  const adminDb = getFirestore();
  const admin = await adminAuth.getUserByEmail(ADMIN_EMAIL);
  console.log(`admin: ${ADMIN_EMAIL} uid ${admin.uid}`);

  const readSong = async id => {
    const snap = await adminDb.collection(SONGS_COLLECTION).doc(id).get();
    if (snap.exists) return { ...snap.data(), id: snap.id };
    return getBuiltIn(id);
  };

  if (!opts.setOnly) {
    for (const s of SONGS) {
      const ref = adminDb.collection(SONGS_COLLECTION).doc(s.id);
      const snap = await ref.get();
      if (snap.exists && !opts.force) { console.error(`ABORT: ${s.id} already exists in ${SONGS_COLLECTION} (use --force to overwrite). Nothing was written.`); process.exit(1); }
      const doc = songDoc(s, admin.uid);
      doc.updatedAt = FieldValue.serverTimestamp();
      await ref.set(doc);
      const back = await ref.get();
      const ok = back.exists && back.data().title === s.title && JSON.stringify(back.data().flow) === JSON.stringify(s.flow);
      console.log(`${ok ? 'wrote' : 'MISMATCH'} ${s.id}: ${s.title} (ownerUid ${back.data().ownerUid === admin.uid ? 'admin OK' : 'WRONG'})`);
      if (!ok) process.exit(1);
    }
  }

  if (!opts.songsOnly) {
    const setSongs = [];
    let slides = [];
    for (const [i, entry] of SET.order.entries()) {
      const song = await readSong(entry.id);
      if (!song) { console.error(`SET ABORT: ${entry.id} not in Firestore or built-ins.`); process.exit(1); }
      setSongs.push({ id: song.id, title: song.title, artist: song.artist || '', cat: entry.cat, flow: song.flow });
      slides = slides.concat(buildSlides(song, song.flow, i));
    }
    const doc = { ...SET, songs: setSongs, slides, ownerUid: admin.uid, updatedMs: Date.now(), createdAt: FieldValue.serverTimestamp() };
    delete doc.order;
    const added = await adminDb.collection(SETS_COLLECTION).add(doc);
    const back = await adminDb.collection(SETS_COLLECTION).doc(added.id).get();
    console.log(`set created: ${added.id} — "${back.data().name}", ${back.data().songs.length} songs, ${back.data().slides.length} slides, ownerUid ${back.data().ownerUid === admin.uid ? 'admin OK' : 'WRONG'}`);
    console.log(`open it at https://chc-vc.vercel.app/#/set/${added.id} (signed in as ${ADMIN_EMAIL})`);
  }
  console.log('done.');
}

const isMain = process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1];
if (isMain) {
  const args = new Set(process.argv.slice(2));
  if (args.has('--dry-run')) dryRun();
  else await live({ songsOnly: args.has('--songs-only'), setOnly: args.has('--set-only'), force: args.has('--force') });
}
