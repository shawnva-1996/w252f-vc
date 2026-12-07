# MUSE — V10 FINAL TEASER RECAST HANDOFF (Liezel, Anna, Ate Weng)
**Owner correction, 2 Dec 2026:** `Monica → Liezel`; `Liezel's old role → Anna`; `Tita Tere → Ate Weng (Rowena)`. **Perform SLOT-BASED changes, not an indiscriminate search-and-replace.**

> **V10.1 SUPERSEDING UPDATE — 2 DEC 2026:** Owner confirmed **"Anna" = typo for ATE ANA** (same actor already visible as the RIGHT member of P14 trio); authentic [Ate Ana portrait](https://drive.google.com/file/d/1EnZ08L8JhYSd_XRpfhvOg5jTPWdtnaa8/view) is verified. Owner also uploaded the new genuine [**Ate Weng / Rowena portrait**](https://drive.google.com/file/d/1qpz7FwexMXEr38Hb_eV3IHHwOma06I9t/view), independently verified in Final Teaser / Identity References. Two older legacy W2 images are named `w2_rowena_wheng.jpeg` and `w2_rowena_wheng_two.jpeg` in the Teaser 3 Drive folder. **These role identities and reference images are NOW RESOLVED.** **ADRIAN replaces CLAUDE as the MASTER EDITOR**. **MUSE uses Google Flow via its own cloud browser** to generate only missing consented Liezel, Ate Ana and Weng videos with QA + voice WAVs. Read [CURRENT V10.1 cast/workflow](V10_1_CAST_AND_EDITOR_WORKFLOW_2026-12-02.md), [Muse Google Flow handoff](MUSE_GOOGLE_FLOW_HANDOFF_V10_1.md) and [Adrian manual edit guide](ADRIAN_MANUAL_EDIT_GUIDE_V10_1.md) before using anything below. Previous assertions that Anna/Ana or Rowena/Weng references are unresolved and that Claude edits the master are **OBSOLETE / historical only**.

## 0. Required reading / source control

**Read [V10 casting override](V10_CASTING_OVERRIDE_2026-12-02.md) FIRST**, followed by [V9 Muse handoff](MUSE_HANDOFF_V9_LEIZEL_MAIN.md), [V6 visual design](MUSE_HANDOFF_V6.md), and [birthday frontier QA baseline](../video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md). The older V8/V9 handoffs are historical for slots now reassigned.

### Two different Liezel roles — no confusion
- **Liezel (Leizel in older files) is the NEW MAIN CHARACTER**, taking all *Monica* speaking/phone/reaction/dance/practice shots.
- **Anna takes the OLD LEIZEL / LIEZEL P11 phone-presenter and `Kayang kaya, tara sali na!` supporting scene.** A reference showing Liezel is NOT a reference for Anna.
- **Ate Weng is Rowena**, replacing Tita/ Mommy Tere in P13 `Tara na sa Paskong Pinoy Remix!` and closing roll call.
- Trio **Ate Joy LEFT, Renee male CENTER, Ate Ana RIGHT** unchanged. Do NOT assume Anna in P11 is identical to Ate Ana in P14; establish this mapping from authorized source.

## 1. Verified identity sources and known blockers

### READY for Liezel main
- Owner-supplied photo: [`Ate_Leizel_owner_identity_reference_2026-12-02.jpg`](https://drive.google.com/file/d/1RbSGaHX5R_ybN1SptpdNJailfVmjOYBB/view), ID `1RbSGaHX5R_ybN1SptpdNJailfVmjOYBB`. **This is the Liezel protagonist reference**, despite legacy file spelling "Leizel".
- Existing Liezel P11 [source clip D](https://drive.google.com/file/d/1HfWpG73UmyXe3OZrHXgtQxqDgWFSjRQl/view) may be used for **Liezel's** costume/phone action, NOT for Anna's face.
- V9 Muse tasks **L9-A greeting**, **L9-B discovery**, **L9-C silent phone bridge**, **L9-D dance reaction**, **L9-E `Of course, siyempre!`**, **L9-F practice** remain valid but actor credit/spelling becomes **Liezel**. Consented generic Gemini TTS / clean WAV matching the new actress, or owner-supplied real Liezel voice. No Monica voice. Short 5-second talking/physical proof first, then normal maximum two approved takes per shot. Reuse passed V6 parol/3D assets, do not generate those again.

### ON HOLD for Anna (P11 former Liezel)
- Name **Anna** is owner-confirmed role only; **no authenticated portrait, clip or voice established yet**. Group finale includes another **Ate Ana**, but the repo/Drive does not establish she is Anna. Do not borrow that person's image on an assumption.
- Need actual owner-approved Anna image/recording. Once provided, produce:
  - **A10-P11**: Anna holding the front of a phone to camera, correct poster to be inserted *later by Claude*, ~2–3s, **silent**.
  - **A10-LINE**: Anna smiling/chest-up speaks **`Kayang kaya, tara sali na!`** in approved natural Filipina voice, target 3–4s with complete lip-sync and isolated 48kHz WAV. The earlier V8 voice `Leda` is a voice-style reference, not Anna's confirmed personal voice.
- **Do NOT relabel old `P11_AteLeizel_phone_source_D_v1.mov` or `L8_leizel_t1/t2.mp4` as Anna.** Even if speech is correct, face is Liezel, not Anna.

### ON HOLD for Ate Weng / Rowena (P13 former Tere)
- The owner says Weng is Rowena in a birthday teaser video on Drive. Review verified birthday assets: [birthday root](https://drive.google.com/drive/folders/1TOi8K_7LHbyw4rhBp-8chj791yDhtdYU), [approved 13 clips](https://drive.google.com/drive/folders/1-nm2Trddu-3UheSaUkKJDkqOq5qT5evm), and [birthday manifest](https://drive.google.com/file/d/1j-z5VDjieWT2fdR9wnuF3Gr1nD-O4IGv/view). These list **Rea**, not **Rowena/Weng**. They are **not confirmed identical**, and likely another birthday project source is intended. **Stop source-identification here; request exact owner-confirmed photo or video timestamp**. Do not use `B06_Rea` based on similarity of names.
- After authentic Rowena media is located/confirmed, generate **W10-P13**: cheerful invitation from Ate Weng/Rowena, line **`Tara na sa Paskong Pinoy Remix!`**, target 3–5s plus isolated clean 48kHz WAV. Match consented image identity; avoid falsely representing Tere's voice/video as Rowena.
- Former `P13_Mommy_Tere_source_A_v1.mov` is **archival only**, not a V10 source.

## 2. Technical execution

1. **Audit current actual assets first**, including V9 output folder (it may be empty), official poster/rules, birthday photo references, and deployed V6 overlays. Use existing Gemini key infrastructure securely; never print/log keys.
2. **Generate Liezel lead proof** with owner portrait `1RbSGaHX5R_ybN1SptpdNJailfVmjOYBB` and continuous Christmas dark/navy costume. One genuine believable 9:16 talking shot and one short reaction/phone shot, no extra people, no wrong voice, no generated wording/poster. Verify image landmarks, age and natural hands; no attempt to bypass provider safety refusals.
3. Only after a director's likeness/voice proof approval, finish the other **Liezel** scenes. Do NOT run Anna or Weng without correct real reference. No mass face-swap; only optional legal consented correction in Claude for synthetic clips if necessary.
4. For each shot deliver 1080×1920 portrait high-quality (label native vs upscale), 24–30fps, MP4 with isolated 48kHz voice where speaking. At least five first-to-last frame checkpoints for face/eye quality and expression. Ensure complete Filipino words, no abrupt cut.
5. Keep the V6 owner standards: **NO running subtitles** and only a few strategic 3D hero words by Claude; authentic branded border, no blurred logos, no fake rules/text, historic dance stays real.
6. Record actual tool/model cost only; don't spend paid credits without explicit approval. At most two takes per approved new scene; on refusals/failed identity checks stop and report.

**New delivery folder** [W252F Media Team / Final Teaser / Muse V10 Recast](https://drive.google.com/drive/folders/1eTK4q06C0vc_aijwLKXV3rBRP246-u3C). Upload uniquely named `L10_Lead_Liezel_*.mp4`, `A10_Anna_*.mp4`, `W10_AteWeng_Rowena_*.mp4` with 48kHz WAVs, QC stills, file IDs, transcripts, and measured credits; **never overwrite** V8, V9 or original cast files. Keep facial photos in Drive, GitHub only links/manifests.

## 3. Immediate report back

**Deliver now if approved resources allow:** one Liezel opening/phone identity proof and a source QA table; list missing Anna image and Rowena source exactly as blocking two other role slots. **Do not promise a completed V10 character video** without valid references and director approval.

**Forward to Claude** exact verified Drive file IDs after source outputs really exist; Claude then assembles 55–60s working story with voice-matched 3D hit words and continuous existing Suno track, but does not render final until the owner says go.
