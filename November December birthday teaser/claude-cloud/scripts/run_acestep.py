#!/usr/bin/env python3
"""Generate the birthday song with ACE-Step 1.5 on any CUDA GPU (Colab T4 works for turbo).

Setup (Colab / GPU box):
  git clone https://github.com/ace-step/ACE-Step-1.5 && cd ACE-Step-1.5
  git checkout ca1e85fe9430179831e6bc6be790c332190a3866
  pip install -e .            # follow docs/en/INSTALL.md if this fails
  python /path/to/run_acestep.py --stage proof   # 25 s name test
  python /path/to/run_acestep.py --stage full    # full song, 4 seeds

Outputs WAVs plus a run_log.json (seed, model, params, timings) next to them.
Never upload private reference audio; this script uses text conditioning only.
"""
import argparse, json, os, sys, time, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent / "audio"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["proof", "full"], default="proof")
    ap.add_argument("--project-root", default=".")
    ap.add_argument("--checkpoints", default="./checkpoints")
    ap.add_argument("--out", default="./birthday_out")
    ap.add_argument("--lm", default="acestep-5Hz-lm-1.7B")
    ap.add_argument("--backend", default="pt", help="pt or vllm")
    a = ap.parse_args()
    s = json.load(open(HERE / "generation_settings.json"))
    stage = s[a.stage]
    lyrics = open(HERE / stage["lyrics_file"]).read()

    from acestep.handler import AceStepHandler
    from acestep.llm_inference import LLMHandler
    from acestep.inference import GenerationParams, GenerationConfig, generate_music
    dit, lm = AceStepHandler(), LLMHandler()
    dit.initialize_service(project_root=a.project_root, config_path=s["dit_model"], device="cuda")
    lm.initialize(checkpoint_dir=a.checkpoints, lm_model_path=a.lm, backend=a.backend, device="cuda")

    params = GenerationParams(
        caption=s["caption"], lyrics=lyrics, vocal_language=s["vocal_language"],
        bpm=s["bpm"], keyscale=s["keyscale"], timesignature=s["timesignature"],
        duration=stage["duration"], inference_steps=s["inference_steps"],
        thinking=s["thinking"], use_cot_caption=s["use_cot_caption"],
        use_cot_lyrics=s["use_cot_lyrics"], use_cot_language=s["use_cot_language"])
    config = GenerationConfig(batch_size=len(stage["seeds"]), use_random_seed=False,
                              seeds=stage["seeds"], audio_format=s["audio_format"])
    os.makedirs(a.out, exist_ok=True)
    t0 = time.time()
    r = generate_music(dit, lm, params, config, save_dir=a.out)
    log = {"stage": a.stage, "success": r.success, "error": getattr(r, "error", None),
           "elapsed_s": round(time.time() - t0, 1), "settings": s,
           "outputs": [{"path": x["path"], "seed": x["params"].get("seed"), "key": x.get("key")}
                       for x in (r.audios if r.success else [])]}
    json.dump(log, open(os.path.join(a.out, f"run_log_{a.stage}.json"), "w"), indent=1, default=str)
    print(json.dumps(log, indent=1, default=str))
    sys.exit(0 if r.success else 1)

if __name__ == "__main__":
    main()
