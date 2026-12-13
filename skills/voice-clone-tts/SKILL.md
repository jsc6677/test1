---
name: voice-clone-tts
description: Clone a voice from a short reference clip and speak any text with it, using VoxCPM2 through the free public OpenBMB demo, with a TTS-director layer that rewrites scripts for the ear (emotion beats, punctuation pauses, emphasis) before generating so delivery sounds human, not mechanical. Use when the user wants a voice note / spoken audio in a specific person's voice, narration or product-video voiceover, or wants to swap in a new reference clip to clone a different voice.
---

# Voice Clone TTS (VoxCPM2)

> Installed 2026-12-11 from https://github.com/x-half/voice-clone-tts at commit 8cd7e7887414d11b96f55b4c83ed78fed391cf42 (53 stars, no license file in repo).
> Privacy: the script uploads the reference clip and text to the public OpenBMB demo on Hugging Face Spaces. Only clone voices with the speaker's consent, and warn eton before uploading his own voice clip.
> Preset ganyu/raiden voices are Genshin Impact game voices for personal, non-commercial use only — do not use them in Zhonghe business videos or ads.
> Run from this skill folder: `python3 scripts/voxcpm_say.py --voice ganyu --text "..." --out /path/to/output.wav`


Turn a 3–10 second reference voice clip into a voice that can say anything.

## How it works

`scripts/voxcpm_say.py` calls the public VoxCPM2 demo hosted by OpenBMB on
Hugging Face Spaces (no API key, Python 3 stdlib only; ffmpeg optional):

1. uploads the reference clip,
2. submits the text for generation (long text is auto-split into
   sentence chunks, generated piece by piece and joined),
3. downloads the audio with resume support, detects the real format
   (the demo sometimes returns MP3 bytes for a `.wav` request) and fixes
   it — converted via ffmpeg when available, otherwise saved with the
   correct extension. **Always deliver the path printed after `saved:`**,
   which may differ from `--out`.

Failures retry once automatically. If the script still exits with an error,
the free demo is likely busy or down: wait a few minutes and rerun the same
command. Do not loop more than twice.

## Usage

Preset voice packs (work out of the box):

```bash
python3 scripts/voxcpm_say.py --voice ganyu  --text "要说的话" --out /path/to/output.wav
python3 scripts/voxcpm_say.py --voice raiden --text "要说的话" --out /path/to/output.wav
```

- `ganyu` — 甘雨 (Ganyu, Genshin Impact, CN voice)
- `raiden` — 雷电将军 (Raiden Shogun, Genshin Impact, CN voice)

Reference clips are official game voice lines from the biligame Genshin wiki,
kept short for personal, non-commercial use.

Custom voice:

```bash
python3 scripts/voxcpm_say.py \
  --text "要说的话" \
  --out /path/to/output.wav \
  --ref reference/ref.wav \
  --prompt-text "参考音频里一字不差的那句话" \
  --mode ultimate
```

- `--mode ultimate` (default): high-fidelity clone. `--prompt-text` MUST be the
  exact transcript of the reference clip, character for character. The script
  refuses to run without it rather than silently producing a poor clone.
- `--mode control`: style-guided generation (`--control "语气描述"`). No prompt
  text needed, but the timbre match is noticeably weaker. Only use when the
  transcript is unknown.

## TTS Director layer (mandatory before generating)

Added 2026-12-13 at eton's request: adapt the `tts-director` method to this
free pipeline — **no paid model** (no ElevenLabs/CosyVoice/MiniMax, no API
key), and never paste their `[excited]`-style tags or SSML into spoken
text; VoxCPM2 would read them aloud. Full playbook:
[references/tts-director.md](references/tts-director.md). Summary:

1. **Beat map** — split the script into beats (one idea / one breath each),
   label every line `# ROLE ENERGY` (HOOK/SETUP/DETAIL/PROOF/TURN/CTA/CLOSE,
   energy 1–5). Delivery change every 8–12 s; hook in the first beat, no
   greeting.
2. **Rewrite for the ear** — short sentences (≤15 Chinese chars or ≤12
   English words per beat), spoken register, emphasis by word order and
   short standalone sentences, numbers/units spelled out. Keep every fact;
   never invent specs, prices or quantities while rewriting.
3. **Punctuation is prosody** — `，` breath, `。` landing, `？` hook,
   `！` budgeted (≤1 per 15 s), `……` at most once. No brackets, markdown,
   emoji or stacked punctuation in spoken text.
4. **Emotion in `--control`, not the text** — control mode gets one
   concrete delivery description (pace + emotion + what to avoid, e.g.
   不要播音腔）. Ultimate/clone mode: prosody comes from text + segmentation.
5. **Segment for real pauses** — when timing matters (poetry, voiceover
   locked to shots), generate beat by beat and join with measured ffmpeg
   silence (~0.25 s normal, 0.5–0.8 s before TURN/CLOSE, ~1 s before 落款）.
6. **Lint, then A/B the risky line** —
   `python3 scripts/director_lint.py script.txt` (free, stdlib) catches
   missing beat labels, leaked tags, long beats, exclamation overuse;
   `--strip` prints speakable text for `voxcpm_say.py`. Generate the
   riskiest beat first and check it before the full run.
7. **Approval gate** — directing must not change meaning; copy under
   eton's review includes the directed script (beats + energy + control
   description) and generates only after he approves.

## Writing text for the voice

- Punctuation is prosody: commas and full stops become pauses. Write the
  text the way it should sound read aloud; add punctuation to run-on text.
- Long passages are fine — chunking is automatic. One generation run takes
  roughly 15–60 seconds depending on length and demo queue.
- Numbers, dates and mixed English may be read unpredictably; spell them
  out the way they should be spoken when it matters.

## Swapping in a new voice

1. Put the new clip at `reference/ref.wav` (3–10 s, clean speech, no music,
   no background noise — quality of the clone is decided here).
2. Replace `reference/prompt.txt` with the clip's exact transcript
   (the shipped placeholder text is rejected by the script).
3. Run with no `--voice`/`--ref` flags. Nothing else changes.

To add a named pack instead, create `voices/<name>/ref.wav` + `prompt.txt`
and call it with `--voice <name>`.

## Notes and limits

- Depends on a free public demo: it can be slow, queued, or briefly
  unavailable. One automatic retry is built in.
- The script validates inputs up front (unknown voice pack, missing clip,
  missing transcript) and explains what to fix instead of crashing.
- Only clone voices you have the right to use (your own, or with the
  speaker's consent).
