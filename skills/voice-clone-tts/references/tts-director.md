# TTS Director layer — direct the script before generating

Added 2026-12-13 at eton's request, adapting the *method* of the
`tts-director` skills (aligh98/tts-director; jamailar/beav tts-director) to
this free VoxCPM2 pipeline. **No paid model is involved**: no ElevenLabs,
no CosyVoice, no MiniMax, no API key. Their emotion tags / SSML must NOT be
copied into the spoken text — VoxCPM2 would read `[excited]` or SSML aloud.
Here, direction lives in three places only:

1. the rewritten text itself (word choice, sentence length, punctuation),
2. the `--control` style description (control mode), and
3. how the audio is segmented and joined (beat-by-beat generation +
   measured silence between beats).

A flat, mechanical read is usually 80% text, 20% settings. Direct first,
generate second. Never send raw written copy straight to the generator for
anything longer than one short neutral sentence.

## Workflow (in order, do not skip silently)

### 1. Beat map

Split the script into beats — one idea, one breath, one delivery per beat.
Label every beat in the working script (labels are notes, never spoken):

```text
床前明月光，疑是地上霜。        # SETUP 2
举头望明月。                    # DETAIL 3
低头，思故乡。                  # TURN 2
```

Roles: `HOOK` (first 3 seconds, earns attention), `SETUP`, `DETAIL`,
`PROOF`/`DEMO`, `TURN` (contrast or emotion shift), `CTA`/`CLOSE`.
Energy 1–5: 1 = near-whisper/slow, 3 = normal engaged speech,
5 = peak excitement. Adjacent beats should rarely share the same energy;
a delivery change every 8–12 seconds keeps a short video alive.

### 2. Rewrite for the ear

Keep every fact; change only how it sounds. Never invent specs, prices,
quantities or claims while rewriting — unknown numbers stay out.

- Short sentences. One beat ≈ one sentence, ideally ≤ 15 Chinese
  characters or ≤ 12 English words. Split run-ons.
- Spoken register, not written register: “这个，真的好用” beats
  “该产品具有良好的使用性能”. Contractions in English (“it's”, “don't”).
- Front-load the hook: product + pain point in the first beat, no greeting
  (“大家好，今天给大家介绍…” wastes the first 3 seconds).
- Emphasis by structure, not symbols: put the key word last or alone in
  its own short sentence (“一箱起批。就一箱。” / “One carton. Just one.”).
  Repetition once is emphasis; twice is noise.
- Spell out anything read unpredictably: numbers, dates, units, mixed
  English, abbreviations (“MOQ” → say “minimum order” or spell “M-O-Q”
  only if that is really how it should sound).
- Chinese: watch 多音字 and proper nouns; rephrase if a character is
  likely misread. English product copy: simple words a non-native buyer
  catches on first listen.

### 3. Punctuation is the prosody control

VoxCPM2 has no pause/emotion tags, so punctuation and segmentation do
that work:

| Mark | Effect to aim for |
|---|---|
| `，` / `,` | short breath, keeps flow |
| `。` / `.` | full stop, sentence lands |
| `……` / `...` | hesitation / trailing thought — at most once per script |
| `？` / `?` | rising, invites answer — good HOOK device |
| `！` / `!` | energy spike — budget: ≤1 per 15 seconds, never two in a row |
| line break / new beat | longest pause (see segmentation below) |

Do not stack punctuation (`！！`, `，。`) and do not use brackets,
asterisks, emoji, hashtags or markdown in spoken text — they get read
aloud or break prosody.

### 4. Emotion goes in `--control`, not in the text

- Control mode: write one concrete delivery description per generation,
  e.g. `沉稳男声，语速慢，句间停顿长，深夜思乡感，不要播音腔` or
  `职场行政女生，声音清晰干练，自然真实，语速适中，语气专业亲切，
  不要卖萌，不要播音腔`. Name pace, emotion, and what to avoid.
- Ultimate (clone) mode: timbre is locked to the reference clip and
  `--control` is not the lever — prosody comes from steps 2–3 and 5.
  For eton's cloned English product voice, keep sentences short and let
  punctuation carry the rhythm; do not expect emotional range the
  reference clip does not contain.
- One emotion per beat. If a beat needs two, split it.

### 5. Segment and join for real pauses

For anything where timing matters (poetry, video voiceover locked to
shots, a TURN that must land):

1. Generate beat by beat (or 2–3 short beats per call) instead of one
   long passage.
2. Join with measured silence via ffmpeg: ~0.25 s between normal beats,
   ~0.5–0.8 s before a TURN/CLOSE, ~1 s of silence before a final
   title/落款. Silence you insert is exact; punctuation pauses are not.
3. Check each beat's duration against its shot/subtitle window before
   joining; re-generate a beat that runs long rather than time-stretching
   the whole track.

For casual voice notes, one generation with good punctuation is enough.

### 6. Lint before generating (free)

```bash
python3 scripts/director_lint.py directed-script.txt
```

Checks: every line has a `# ROLE ENERGY` beat label, no leaked tags /
SSML / markdown / emoji, sentence length, exclamation budget, stacked
punctuation, digits that should be spelled out. Fix errors; warnings are
judgement calls. The linted file still contains labels — strip them
(`--strip` prints speakable text only) before passing text to
`voxcpm_say.py`.

### 7. A/B the risky line, then commit

Before a full run, generate only the riskiest beat (hook, turn, or any
line with numbers/names) and check it: misread characters, wrong stress,
unnatural pause. One short test beats re-generating the whole script.
After joining, verify: total duration, silence gaps where intended
(`ffmpeg -af silencedetect`), no clipped first/last syllable, subtitles
aligned to beats. Listen-level claims (“sounds natural”) need eton's ear —
report what was checked mechanically and let him judge the feel.

## Approval gate

Directing must not change meaning. When the underlying copy is under
eton's review (video copy-first workflow), the directed script is part of
that review: show beats + energy + control description with the copy, and
generate only after he approves. For already-approved copy, direct freely
within steps 2–3 and note any wording change in the delivery message.

## Profiles (starting points, adjust per piece)

- **Product video, eton cloned English voice** (`--mode ultimate`):
  HOOK = product + pain in ≤8 words; DETAIL beats one selling point each;
  CLOSE = “MOQ, one carton. Message us on WhatsApp.” Energy 3→4→3.
  No invented specs; custom packaging / carton MOQ only when true.
- **Chinese poetry / narration** (control mode): energy 1–2, long pauses
  (step 5 segmentation mandatory), one line per beat, silence before
  落款. Control: `沉稳男声，低沉，语速慢，句间长停顿，有感情，不要播音腔`.
- **Daily voice note, admin-girl voice** (control mode, `--voice raiden`):
  energy 3, conversational, short sentences, no announcer tone. Control
  text as in step 4.
- **Explainer / how-to**: HOOK question, numbered steps as separate beats
  (“第一步，…”), energy 3 steady, CLOSE one-line summary.
